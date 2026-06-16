import pyperclip
import time
from cryptography.fernet import Fernet

# Generate encryption key (later we will store it securely)
key = Fernet.generate_key()
cipher = Fernet(key)

print("Secure Clipboard Protection Started...")

previous_text = ""

while True:
    current_text = pyperclip.paste()

    if current_text != previous_text:
        encrypted_text = cipher.encrypt(current_text.encode()).decode()

        pyperclip.copy(encrypted_text)
        print("Clipboard data encrypted!")

        previous_text = encrypted_text

    time.sleep(1)
