
import pyautogui
import pyperclip
import time

from gemini import generate_reply


pyautogui.click(2065, 1741)
time.sleep(1)


pyautogui.moveTo(905, 574, duration=0.3)
pyautogui.dragTo(1923, 1542, duration=1)
time.sleep(0.5)


pyautogui.hotkey("ctrl", "c")
time.sleep(0.5)


chat_history = pyperclip.paste()

if not chat_history.strip():
    raise ValueError("No chat history was copied.")

print("Copied chat history:")
print(chat_history)


response = generate_reply(chat_history)

if not response or not response.strip():
    raise ValueError("Gemini returned an empty response.")

print("\nAryan's reply:")
print(response)

pyperclip.copy(response)
time.sleep(0.3)


pyautogui.click(1298, 1632)
time.sleep(0.5)


pyautogui.hotkey("ctrl", "v")
time.sleep(0.5)


pyautogui.press("enter")

print("\nReply pasted and sent.")
