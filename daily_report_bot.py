
import pyautogui
import time

print("Starting Daily Report Automation Bot...")

print("Please switch to Chrome within 10 seconds...")

# Wait for Chrome to become active
time.sleep(10)

# Open the address bar
pyautogui.hotkey("ctrl", "l")

# Enter Chennai weather search
pyautogui.write(
    "https://www.google.com/search?q=Chennai+weather",
    interval=0.05
)

# Press Enter
pyautogui.press("enter")

# Wait for the website to load
time.sleep(8)

print("Chennai weather page opened successfully!")
