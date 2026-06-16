import pyperclip
import time

print("Clipboard monitoring started...")

previous_text = ""

while True:
    current_text = pyperclip.paste()
    if current_text != previous_text:
        print("Clipboard changed:", current_text)
        previous_text = current_text
    time.sleep(1)
