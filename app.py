from flask import Flask, render_template, request
from services.session_service import generate_session
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = None

    if request.method == "POST":
        login_url = request.form["login_url"]
        session_name = request.form["session_name"]

        path = generate_session(login_url, session_name)
        message = f"Session created: {path}"

    sessions = os.listdir("sessions") if os.path.exists("sessions") else []

    return render_template(
        "index.html",
        message=message,
        sessions=sessions
    )

if __name__ == "__main__":
    app.run(debug=True)
