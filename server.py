from flask import Flask, request, jsonify, render_template
import json, os
from datetime import datetime

app = Flask(__name__)
LOG_FILE = "events_log.json"

@app.route("/log_event", methods=["POST"])
def log_event():
    data = request.get_json(force=True)

    event_entry = {
        "system": data.get("system"),
        "event": data.get("event"),
        "hash": data.get("hash"),
        "integrity": "VALID",
        "severity": "LOW",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)

    logs.append(event_entry)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

    return jsonify({"status": "logged"}), 200

@app.route("/dashboard")
def dashboard():
    with open(LOG_FILE, "r") as f:
        logs = json.load(f)
    return render_template("dashboard.html", logs=logs)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
