import pyperclip
import time
import re
import requests
import hashlib
from cryptography.fernet import Fernet

# -------------------------------
# Configuration
# -------------------------------
SERVER_URL = "http://127.0.0.1:5000/log_event"  # Flask server endpoint
SYSTEM_NAME = "Client-PC"

# Encryption setup
key = Fernet.generate_key()
cipher = Fernet(key)

print("🚀 Sensitive Data Clipboard Protection Running...")

# -------------------------------
# Function to detect sensitive data
# -------------------------------
def is_sensitive(text):
    patterns = [
        r"\b\d{16}\b",       # Credit card
        r"password",
        r"secret",
        r"token",
        r"admin",
        r"\b[A-Za-z0-9]{32}\b"  # API key
    ]
    return any(re.search(p, text, re.IGNORECASE) for p in patterns)

# -------------------------------
# Function to send event to server
# -------------------------------
def send_event_to_server(clipboard_content, event_type="encryption"):
    try:
        # Hash the content for privacy
        content_hash = hashlib.sha256(clipboard_content.encode()).hexdigest()
        data = {
            "system": SYSTEM_NAME,
            "event_type": event_type,
            "content_hash": content_hash
        }
        response = requests.post(SERVER_URL, json=data, timeout=2)
        if response.status_code == 200:
            print(f"✅ Event sent to server ({event_type})")
        else:
            print("❌ Failed to send event:", response.text)
    except Exception as e:
        print("❌ Error sending event:", e)

# -------------------------------
# Clipboard monitoring
# -------------------------------
last_data = ""

try:
    while True:
        data = pyperclip.paste()

        # Only act if clipboard has changed and it's not already encrypted
        if data != last_data:
            if is_sensitive(data):
                # Encrypt clipboard data
                encrypted = cipher.encrypt(data.encode()).decode()
                pyperclip.copy(encrypted)
                last_data = encrypted
                print("🔒 Sensitive data encrypted!")

                # Send event to server
                send_event_to_server(data, event_type="encryption")

            else:
                print("ℹ️ Normal data detected (no encryption)")
                last_data = data

        # Wait before checking clipboard again
        time.sleep(1)

except KeyboardInterrupt:
    print("\n🛑 Exiting clipboard monitor...")
except Exception as e:
    print("❌ Error:", e)
