
from flask import (
    Flask, render_template, request, jsonify,
    redirect, url_for, session, send_from_directory
)
from pathlib import Path
from werkzeug.utils import secure_filename
from functools import wraps
from datetime import datetime
import sqlite3
import os
import uuid
import hmac

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = Path(os.environ.get("DATA_DIR", str(BASE_DIR)))
UPLOAD_DIR = DATA_DIR / "uploads"
DB_PATH = DATA_DIR / "replies.db"

DATA_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SESSION_SECRET",
    "change-this-local-development-secret"
)

app.config["MAX_CONTENT_LENGTH"] = 12 * 1024 * 1024

USERNAME = os.environ.get("APP_USERNAME", "Nandhan")
PASSWORD = os.environ.get("APP_PASSWORD", "Unakudhan")


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS replies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        valid_user = hmac.compare_digest(username, USERNAME)
        valid_password = hmac.compare_digest(password, PASSWORD)

        if valid_user and valid_password:
            session.clear()
            session["logged_in"] = True
            return redirect(url_for("home"))

        error = "Incorrect username or password. Please try again."

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/")
@login_required
def home():
    photos = sorted(
        [
            filename for filename in os.listdir(UPLOAD_DIR)
            if allowed_file(filename)
        ],
        reverse=True
    )

    return render_template("index.html", photos=photos)


@app.route("/api/reply", methods=["POST"])
@login_required
def save_reply():
    data = request.get_json(silent=True) or {}

    name = (data.get("name") or "Shenbaga Devi").strip()[:80]
    message = (data.get("message") or "").strip()[:2000]

    if not message:
        return jsonify(
            ok=False,
            error="Please write a little message first."
        ), 400

    with db() as conn:
        cur = conn.execute(
            """
            INSERT INTO replies(name, message, created_at)
            VALUES (?, ?, ?)
            """,
            (
                name,
                message,
                datetime.now().isoformat(timespec="seconds")
            )
        )

    return jsonify(
        ok=True,
        id=cur.lastrowid,
        message="Your reply has been saved."
    )


@app.route("/upload-photo", methods=["POST"])
@login_required
def upload_photo():
    photo = request.files.get("photo")

    if not photo or not photo.filename:
        return jsonify(
            ok=False,
            error="Please select a photograph."
        ), 400

    if not allowed_file(photo.filename):
        return jsonify(
            ok=False,
            error="Use JPG, PNG, WEBP or GIF."
        ), 400

    safe_name = secure_filename(photo.filename)

    if "." not in safe_name:
        return jsonify(ok=False, error="Invalid filename."), 400

    ext = safe_name.rsplit(".", 1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"

    photo.save(UPLOAD_DIR / filename)

    return jsonify(
        ok=True,
        url=url_for("uploaded_file", filename=filename)
    )


@app.route("/uploads/<path:filename>")
@login_required
def uploaded_file(filename):
    return send_from_directory(UPLOAD_DIR, filename)


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.errorhandler(413)
def file_too_large(error):
    return jsonify(
        ok=False,
        error="The file is too large. Maximum size is 12 MB."
    ), 413


init_db()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
