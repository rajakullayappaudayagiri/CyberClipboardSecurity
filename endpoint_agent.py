import pyperclip
import time
import re
import requests
import hashlib
import socket
import os
import math
from cryptography.fernet import Fernet
from datetime import datetime

SERVER_URL = "http://127.0.0.1:5000/log_event"
KEY_FILE = "clipboard.key"
SYSTEM_NAME = socket.gethostname()

# ------------------------
# KEY MANAGEMENT
# ------------------------
if not os.path.exists(KEY_FILE):
    with open(KEY_FILE, "wb") as f:
        f.write(Fernet.generate_key())

with open(KEY_FILE, "rb") as f:
    key = f.read()

cipher = Fernet(key)

# ------------------------
# ENTROPY CALCULATION
# ------------------------
def calculate_entropy(text):
    if not text:
        return 0
    freq = {}
    for c in text:
        freq[c] = freq.get(c, 0) + 1
    entropy = 0
    length = len(text)
    for count in freq.values():
        p = count / length
        entropy -= p * math.log2(p)
    return entropy

# ------------------------
# DYNAMIC SENSITIVITY DETECTION
# ------------------------
def detect_severity(text):
    entropy = calculate_entropy(text)
    digits = sum(c.isdigit() for c in text)
    specials = sum(not c.isalnum() for c in text)

    if re.search(r"\b\d{16}\b", text) or re.search(r"\b\d{12}\b", text):
        return "HIGH"

    if entropy > 4.0 and len(text) > 12:
        return "HIGH"

    if digits >= 8 or specials >= 3:
        return "MEDIUM"

    return "LOW"

# ------------------------
# LOGGING
# ------------------------
def generate_hash(system, event, severity, timestamp):
    raw = f"{system}|{event}|{severity}|{timestamp}"
    return hashlib.sha256(raw.encode()).hexdigest()

def send_log(system, event, severity):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    payload = {
        "system": system,
        "event": event,
        "severity": severity,
        "timestamp": timestamp,
        "hash": generate_hash(system, event, severity, timestamp)
    }
    try:
        requests.post(SERVER_URL, json=payload, timeout=2)
    except:
        print("⚠️ Server not reachable")

# ------------------------
# MAIN LOOP
# ------------------------
last_clipboard = ""
print("🛡️ Level-2 Dynamic Clipboard Protection Running on", SYSTEM_NAME)

while True:
    try:
        current = pyperclip.paste()

        if not current or current == last_clipboard:
            time.sleep(0.5)
            continue

        severity = detect_severity(current)

        if severity != "LOW":
            encrypted = cipher.encrypt(current.encode()).decode()
            pyperclip.copy(encrypted)
            last_clipboard = encrypted
            print(f"🔐 AUTO-ENCRYPTED | Severity: {severity}")
            send_log(SYSTEM_NAME, "AUTO_ENCRYPT", severity)
        else:
            last_clipboard = current

        time.sleep(0.5)

    except KeyboardInterrupt:
        print("\n❌ Clipboard protection stopped")
        break
