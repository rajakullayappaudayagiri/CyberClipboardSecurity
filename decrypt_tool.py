from cryptography.fernet import Fernet

KEY_FILE = "clipboard.key"

# Load key
with open(KEY_FILE, "rb") as f:
    key = f.read()

cipher = Fernet(key)

print("🔓 SOC Decryption Tool Ready")
print("Paste encrypted clipboard text below\n")

while True:
    try:
        encrypted_text = input("Encrypted > ").strip()
        if not encrypted_text:
            continue

        decrypted = cipher.decrypt(encrypted_text.encode()).decode()
        print("✅ Decrypted Text:", decrypted)

    except Exception:
        print("❌ Invalid or tampered encrypted text")
