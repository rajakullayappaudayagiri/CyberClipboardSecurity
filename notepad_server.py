from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

LOG_FILE = "clipboard_logs.txt"

@app.route("/log", methods=["POST"])
def log_event():
    data = request.json

    log_entry = (
        f"Time: {datetime.now()} | "
        f"System: {data.get('system')} | "
        f"Status: {data.get('status')}\n"
    )

    with open(LOG_FILE, "a") as file:
        file.write(log_entry)

    return jsonify({"message": "Log received"}), 200


if __name__ == "__main__":
    print("Central Monitoring Server Running...")
    app.run(host="127.0.0.1", port=5000)
