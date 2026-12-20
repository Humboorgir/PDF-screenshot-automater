import os
from threading import Event

import pyautogui
from pynput import keyboard

os.makedirs("screenshots", exist_ok=True)

counter = 1
start_event = Event()

print("Press Ctrl+S to start. Press Ctrl+C to stop.")

try:
    with keyboard.GlobalHotKeys({"<ctrl>+s": start_event.set}):
        start_event.wait()

    print("Starting...")

    while True:
        # Take screenshot first
        screenshot = pyautogui.screenshot()
        screenshot.save(f"screenshots/page_{counter}.png")

        print(f"Captured page {counter}")

        counter += 1

        # Press the left arrow immediately after screenshot
        pyautogui.press("left")

        # Wait 300ms before next screenshot
        pyautogui.sleep(0.3)

except KeyboardInterrupt:
    print("Stopped.")