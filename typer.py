import pyautogui
import time

def type_code(code):

    print("Switch to LeetCode editor within 5 seconds...")
    time.sleep(5)

    pyautogui.write(code, interval=0.02)