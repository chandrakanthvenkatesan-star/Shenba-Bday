
import os
import hmac
import sqlite3
from pathlib import Path
from functools import wraps
from datetime import datetime

from werkzeug.utils import secure_filename

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    jsonify,
    send_from_directory,
    flash
)

# --------------------------------------------------
# APP CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = Path(
    os.environ.get("DATA_DIR", str(BASE_DIR / "data"))
)

UPLOAD_DIR = DATA_DIR / "uploads"
DB_PATH = DATA_DIR / "birthday.db"
AUDIO_DIR = BASE_DIR / "static" / "audio"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_AUDIO = {".mp3", ".wav", ".ogg", ".m4a"}
ALLOWED_PHOTOS = {".jpg", ".jpeg", ".png", ".webp"}

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SESSION_SECRET",
    "replace-this-with-a-long-random-secret"
)

USERNAME = os.environ.get("APP_USERNAME", "Nandhan")
PASSWORD = os.environ.get("APP_PASSWORD", "Unakudhan")


# --------------------------------------------------
# BIRTHDAY BALLOON MESSAGES
# --------------------------------------------------

BALLOON_MESSAGES = [
    {
        "id": 1,
        "message": "உன் சிரிப்பு என் உலகத்தின் அழகான மகிழ்ச்சி! ❤️"
    },
    {
        "id": 2,
        "message": "You make ordinary moments feel extraordinary. 💕"
    },
    {
        "id": 3,
        "message": "உன் கனவுகள் அனைத்தும் நனவாகட்டும்! 🌸"
    },
    {
        "id": 4,
        "message": "You deserve all the happiness in this world. 🥰"
    },
    {
        "id": 5,
        "message": "Every memory with you is precious to me. 💗"
    },
    {
        "id": 6,
        "message": (
            "Happy Birthday, Shenbaga Devi! "
            "With love, Chandrakanth. ❤️"
        )
    }
]


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    with get_db() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS replies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


initialize_database()


# --------------------------------------------------
# LOGIN PROTECTION
# --------------------------------------------------

def login_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if not session.get("logged_in"):
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper


@app.route("/login", methods=["GET", "POST"])
def login():

    error = ""

    if request.method == "POST":

        entered_username = request.form.get("username", "")
        entered_password = request.form.get("password", "")

        username_ok = hmac.compare_digest(
            entered_username,
            USERNAME
        )

        password_ok = hmac.compare_digest(
            entered_password,
            PASSWORD
        )

        if username_ok and password_ok:

            session.clear()
            session["logged_in"] = True

            return redirect(url_for("home"))

        error = "Incorrect username or password. Please try again."

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# --------------------------------------------------
# MAIN BIRTHDAY PAGE
# --------------------------------------------------

@app.route("/")
@login_required
def home():

    photo_files = []

    for file in sorted(UPLOAD_DIR.iterdir()):

        if file.is_file() and file.suffix.lower() in ALLOWED_PHOTOS:

            photo_files.append(
                url_for(
                    "uploaded_photo",
                    filename=file.name
                )
            )

    return render_template(
        "index.html",
        photos=photo_files
    )


# --------------------------------------------------
# MUSIC: AUTOMATIC FILE DETECTION
# --------------------------------------------------

@app.route("/api/music")
@login_required
def music_list():

    songs = []

    for file in sorted(AUDIO_DIR.iterdir()):

        if file.is_file() and file.suffix.lower() in ALLOWED_AUDIO:

            songs.append({
                "name": file.stem.replace(
                    "-", " "
                ).replace(
                    "_", " "
                ).title(),

                "url": url_for(
                    "play_music",
                    filename=file.name
                )
            })

    return jsonify(songs)


@app.route("/music/<path:filename>")
@login_required
def play_music(filename):

    safe_name = secure_filename(filename)

    if safe_name != filename:
        return "Invalid filename", 400

    if Path(filename).suffix.lower() not in ALLOWED_AUDIO:
        return "Unsupported audio format", 400

    return send_from_directory(
        AUDIO_DIR,
        filename
    )


# --------------------------------------------------
# BALLOON SURPRISE API
# --------------------------------------------------

@app.route("/api/balloons")
@login_required
def balloon_messages():

    return jsonify({
        "success": True,
        "total": len(BALLOON_MESSAGES),
        "messages": BALLOON_MESSAGES
    })


# --------------------------------------------------
# PHOTO UPLOAD AND DISPLAY
# --------------------------------------------------

@app.route("/upload-photo", methods=["POST"])
@login_required
def upload_photo():

    photo = request.files.get("photo")

    if not photo or not photo.filename:

        flash("Please choose a photo first.")

        return redirect(url_for("home"))

    extension = Path(photo.filename).suffix.lower()

    if extension not in ALLOWED_PHOTOS:

        flash(
            "Please upload JPG, JPEG, PNG or WEBP photos."
        )

        return redirect(url_for("home"))

    filename = secure_filename(photo.filename)

    if not filename:

        flash("Invalid photo filename.")

        return redirect(url_for("home"))

    destination = UPLOAD_DIR / filename

    if destination.exists():

        timestamp = datetime.now().strftime(
            "%Y%m%d%H%M%S"
        )

        destination = UPLOAD_DIR / (
            f"{destination.stem}-{timestamp}{extension}"
        )

    photo.save(destination)

    flash("Your photo has been added to the gallery!")

    return redirect(url_for("home"))


@app.route("/uploads/<path:filename>")
@login_required
def uploaded_photo(filename):

    safe_name = secure_filename(filename)

    if safe_name != filename:
        return "Invalid filename", 400

    if Path(filename).suffix.lower() not in ALLOWED_PHOTOS:
        return "Unsupported image format", 400

    return send_from_directory(
        UPLOAD_DIR,
        filename
    )


# --------------------------------------------------
# SAVE BIRTHDAY REPLIES
# --------------------------------------------------

@app.route("/api/reply", methods=["POST"])
@login_required
def save_reply():

    data = request.get_json(silent=True) or {}

    message = str(
        data.get("message", "")
    ).strip()

    if not message:

        return jsonify({
            "success": False,
            "message": "Please write a reply first."
        }), 400

    if len(message) > 5000:

        return jsonify({
            "success": False,
            "message": "Your reply is too long."
        }), 400

    with get_db() as connection:

        connection.execute(
            """
            INSERT INTO replies (message, created_at)
            VALUES (?, ?)
            """,
            (
                message,
                datetime.now().isoformat(
                    timespec="seconds"
                )
            )
        )

    return jsonify({
        "success": True,
        "message": "Your reply has been saved ❤️"
    })


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.route("/health")
def health():

    return jsonify({
        "status": "ok",
        "application": "Shenbaga Birthday Website",
        "balloon_feature": True,
        "total_balloons": len(BALLOON_MESSAGES)
    })


# --------------------------------------------------
# RUN LOCALLY
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
