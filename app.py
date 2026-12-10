
from flask import Flask, render_template, request, redirect, url_for, session
from functools import wraps
import os
import hmac

app = Flask(__name__)

# Configure these in Render Environment Variables
app.secret_key = os.environ.get("SESSION_SECRET", "change-this-secret")

USERNAME = os.environ.get("APP_USERNAME", "Nandhan")
PASSWORD = os.environ.get("APP_PASSWORD", "Unakudhan")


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
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if (
            hmac.compare_digest(username, USERNAME)
            and hmac.compare_digest(password, PASSWORD)
        ):
            session.clear()
            session["logged_in"] = True
            return redirect(url_for("home"))

        error = "Incorrect username or password!"

    return render_template("login.html", error=error)


@app.route("/")
@login_required
def home():
    return render_template("index.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
