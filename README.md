# 🛡️ Cyber Clipboard Security

A client-server clipboard Data Loss Prevention (DLP) system that automatically detects, encrypts, and logs sensitive data copied to the clipboard — with a central SOC-style monitoring dashboard.

## Overview

Most clipboard managers just store copy history. This project takes it further: it actively **monitors clipboard activity in real time**, decides how sensitive the content is, **encrypts it on the spot using Fernet (AES-128) and SHA-256 hashing**, and reports the event to a central server for visibility — similar to how enterprise DLP / endpoint security agents work.

## How It Works

1. **Endpoint Agent** (`endpoint_agent.py`) runs on a client machine and watches the clipboard for changes.
2. **Sensitivity Detection** — every new clipboard entry is analyzed using:
   - Shannon entropy calculation (detects random/high-entropy strings like API keys, tokens)
   - Pattern matching (credit card numbers, passwords, secrets, tokens)
   - Digit/special-character density
   - Each entry is classified as `LOW`, `MEDIUM`, or `HIGH` severity.
3. **Auto-Encryption** — if severity is not `LOW`, the clipboard content is encrypted using a Fernet key before it's left sitting in plaintext on the clipboard.
4. **Tamper-Evident Logging** — every encryption event is hashed with SHA-256 and sent to a central Flask server, creating an auditable trail.
5. **SOC Dashboard** (`soc_server.py`) — a central Flask server receives events and renders a live dashboard showing total events, severity breakdown, and per-event hash records.
6. **Decryption Tool** (`decrypt_tool.py`) — a separate authorized tool to decrypt and recover the original clipboard content when needed (e.g., for the legitimate user, or SOC investigation).

## Project Structure

| File | Purpose |
|---|---|
| `clipboard_monitor.py` | Basic clipboard change watcher (early prototype) |
| `secure_clipboard.py` | Adds Fernet encryption to every clipboard copy |
| `sensitive_secure_clipboard.py` | Adds pattern-based sensitive data detection before encrypting |
| `endpoint_agent.py` | Final endpoint agent — entropy-based severity scoring + auto-encryption + server reporting |
| `notepad_server.py` | Early version of the logging server (plain text log file) |
| `server.py` | Flask server with JSON-based event logging and dashboard route |
| `soc_server.py` | Full SOC dashboard — severity breakdown, styled HTML table of all events |
| `decrypt_tool.py` | CLI tool to decrypt clipboard content using the stored Fernet key |

## Tech Stack

- **Language:** Python 3
- **Libraries:** `pyperclip`, `cryptography` (Fernet), `flask`, `requests`, `hashlib`, `re`
- **Architecture:** Client (endpoint agent) → REST API → Server (Flask) → Dashboard

## Security Notes

- Encryption keys (`*.key`) and event logs are **excluded from this repo** via `.gitignore` — they are generated locally at runtime and should never be committed or shared, since they can decrypt captured clipboard data.
- This project was built as a learning exercise in applied cryptography, endpoint monitoring, and SOC-style log aggregation — not a production security product.

## Running It Locally

```bash
pip install pyperclip cryptography flask requests

# Terminal 1 — start the central server/dashboard
python soc_server.py

# Terminal 2 — start the endpoint agent
python endpoint_agent.py

# Visit the dashboard
# http://127.0.0.1:5000/dashboard

# To decrypt a captured value later
python decrypt_tool.py
```

## Author

**Udayagiri Rajakullayappa**
B.E. CSE, Akshaya College of Engineering and Technology
[GitHub](https://github.com/rajakullayappaudayagiri) | [LinkedIn](https://www.linkedin.com/in/rajakullayappa-udayagiri-0806a434b/)
