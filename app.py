"""ClubHub: the website of our engineering club (DevOps training lab)."""
import logging
import os

from flask import Flask, jsonify, render_template

APP_VERSION = "1.1"

# The port comes from the PORT environment variable. If it is not set, we use 8000.
PORT = int(os.environ.get("PORT", "8000"))

EVENTS = [
    {"date": "Tuesday · 18:00", "title": "Linux Terminal Workshop", "place": "Lab B12", "tag": "Workshop"},
    {"date": "Thursday · 18:00", "title": "Git & GitHub Clinic", "place": "Lab B12", "tag": "Workshop"},
    {"date": "Saturday · 09:00", "title": "Club Hackathon", "place": "Main hall", "tag": "Hackathon"},
    {"date": "Wednesday · 18:30", "title": "DevOps Meetup: Deploy Your First App", "place": "Amphi A", "tag": "Meetup"},
]

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("clubhub")

app = Flask(__name__)


@app.route("/")
def home():
    log.info("Home page requested")
    return render_template("index.html", events=EVENTS, version=APP_VERSION)


@app.route("/health")
def health():
    # A tiny page that tells us the application is alive, and which version is running.
    return jsonify(status="ok", version=APP_VERSION)


if __name__ == "__main__":
    log.info("Starting ClubHub v%s on port %s", APP_VERSION, PORT)
    # host="0.0.0.0" means: accept connections from other machines, not only from this one.
    # Flask's built-in server is perfect for learning, but it is NOT made for real production traffic.
    app.run(host="0.0.0.0", port=PORT)
