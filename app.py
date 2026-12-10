from flask import Flask, render_template, request, jsonify, send_from_directory
from pathlib import Path
from werkzeug.utils import secure_filename
import sqlite3, os, uuid
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
DB_PATH = BASE_DIR / "replies.db"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 12 * 1024 * 1024
app.config["UPLOAD_FOLDER"] = str(UPLOAD_DIR)

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS replies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )""")

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/reply", methods=["POST"])
def save_reply():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "Shenbaga Devi").strip()[:80]
    message = (data.get("message") or "").strip()[:2000]
    if not message:
        return jsonify(ok=False, error="Please write a little message first."), 400
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO replies(name, message, created_at) VALUES (?, ?, ?)",
            (name, message, datetime.now().isoformat(timespec="seconds"))
        )
        reply_id = cur.lastrowid
    return jsonify(ok=True, id=reply_id, message="Your reply has been saved on this device/server.")

@app.route("/api/replies")
def list_replies():
    # This endpoint is intended for the sender's local review; do not expose it on a public deployment.
    with db() as conn:
        rows = conn.execute("SELECT id, name, message, created_at FROM replies ORDER BY id DESC LIMIT 50").fetchall()
    return jsonify([dict(row) for row in rows])

@app.route("/upload-photo", methods=["POST"])
def upload_photo():
    photo = request.files.get("photo")
    if not photo or not photo.filename or not allowed_file(photo.filename):
        return jsonify(ok=False, error="Choose a JPG, PNG, WEBP or GIF image."), 400
    ext = secure_filename(photo.filename).rsplit(".", 1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"
    photo.save(UPLOAD_DIR / filename)
    return jsonify(ok=True, url=f"/uploads/{filename}")

@app.route("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_DIR, filename)

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    UPLOAD_DIR.mkdir(exist_ok=True)
    init_db()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
