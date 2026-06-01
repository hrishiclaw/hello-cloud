"""
hello-cloud — your first deployable web app.

This is the SAME idea as run_dashboard.py in your visa dashboard:
a small web server that answers requests. The difference is this one is
built to run on a rented cloud computer, not just your Mac.
"""
import os
import socket
from datetime import datetime
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    # Which machine is actually answering? On your Mac this shows your
    # laptop's name. After we deploy, it'll show the cloud server's name —
    # that's how you'll SEE that your code moved to a different computer.
    machine = socket.gethostname()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # An env var lets us label the environment WITHOUT changing code.
    # Locally it's "your Mac"; in the cloud we'll set it to "the cloud".
    where = os.environ.get("RUNNING_WHERE", "your Mac (local)")

    return f"""
    <html>
      <head><title>Hello Cloud</title></head>
      <body style="font-family:-apple-system,Segoe UI,sans-serif;
                   background:#0f1722;color:#e8eef7;text-align:center;
                   padding-top:80px">
        <h1>👋 Hello from {where}</h1>
        <p style="color:#8aa0bd">This page is served by a Python web server.</p>
        <p>Machine answering: <b>{machine}</b></p>
        <p>Time on that machine: <b>{now}</b></p>
      </body>
    </html>
    """


@app.route("/health")
def health():
    # Cloud platforms ping a URL like this to check the app is alive.
    return {"status": "ok"}


if __name__ == "__main__":
    # KEY DIFFERENCE from your visa dashboard:
    #  - host="0.0.0.0" means "accept visitors from anywhere", not just this
    #    computer (your dashboard used 127.0.0.1 = this computer only).
    #  - the port comes from an env var the cloud platform sets. Locally we
    #    fall back to 8000.
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
