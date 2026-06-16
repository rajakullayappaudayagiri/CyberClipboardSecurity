from flask import Flask, request, jsonify, render_template_string
import json
import os

app = Flask(__name__)
LOG_FILE = "events_log.json"

# ------------------------
# UTILS
# ------------------------
def load_logs():
    if not os.path.exists(LOG_FILE):
        return []
    try:
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_logs(logs):
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

# ------------------------
# API ENDPOINT
# ------------------------
@app.route("/log_event", methods=["POST"])
def log_event():
    data = request.json

    required = ["system", "event", "severity", "timestamp", "hash"]
    if not all(k in data for k in required):
        return jsonify({"error": "Invalid data"}), 400

    logs = load_logs()
    logs.append(data)
    save_logs(logs)

    return jsonify({"status": "logged"}), 200

# ------------------------
# DASHBOARD
# ------------------------
@app.route("/dashboard")
def dashboard():
    logs = load_logs()

    total = len(logs)
    high = sum(1 for l in logs if l.get("severity") == "HIGH")
    medium = sum(1 for l in logs if l.get("severity") == "MEDIUM")
    low = sum(1 for l in logs if l.get("severity") == "LOW")

    html = """
    <html>
    <head>
        <title>Central Clipboard Security Dashboard</title>
        <style>
            body { font-family: Arial; background:#f4f4f4; }
            table { width: 100%; border-collapse: collapse; background:#fff; }
            th, td { padding: 10px; border: 1px solid #ccc; text-align: center; }
            th { background: #222; color: white; }
            .HIGH { color: red; font-weight: bold; }
            .MEDIUM { color: orange; font-weight: bold; }
            .LOW { color: green; }
        </style>
    </head>
    <body>
        <h2 align="center">Central Clipboard Security Dashboard</h2>

        <p align="center">
            <b>Total Events:</b> {{ total }} |
            <b>High:</b> {{ high }} |
            <b>Medium:</b> {{ medium }} |
            <b>Low:</b> {{ low }}
        </p>

        <table>
            <tr>
                <th>System</th>
                <th>Event</th>
                <th>Severity</th>
                <th>Hash</th>
                <th>Timestamp</th>
            </tr>

            {% for log in logs %}
            <tr>
                <td>{{ log.system }}</td>
                <td>{{ log.event }}</td>
                <td class="{{ log.severity }}">{{ log.severity }}</td>
                <td style="font-size:12px;">{{ log.hash }}</td>
                <td>{{ log.timestamp }}</td>
            </tr>
            {% endfor %}
        </table>
    </body>
    </html>
    """

    return render_template_string(
        html,
        logs=logs,
        total=total,
        high=high,
        medium=medium,
        low=low
    )

# ------------------------
# START SERVER
# ------------------------
if __name__ == "__main__":
    print("🚀 Central Monitoring Server Starting...")
    app.run(host="127.0.0.1", port=5000, debug=True)
