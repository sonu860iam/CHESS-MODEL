import pyautogui
import time

print("--- CHESSBOARD CALIBRATION ---")
print("Make sure your Chess.com game is fully visible on screen.\n")

print("1. Move your mouse to the TOP-LEFT corner of the chessboard (top-left edge of a8/h8).")
for i in range(7, 0, -1):
    print(f"   Capturing Top-Left in {i} seconds...")
    time.sleep(1)
x1, y1 = pyautogui.position()
print(f"-> Captured Top-Left: ({x1}, {y1})\n")

print("2. Move your mouse to the BOTTOM-RIGHT corner of the chessboard (bottom-right edge of h1/a1).")
for i in range(7, 0, -1):
    print(f"   Capturing Bottom-Right in {i} seconds...")
    time.sleep(1)
x2, y2 = pyautogui.position()
print(f"-> Captured Bottom-Right: ({x2}, {y2})\n")

# Calculate dimensions (ensuring positive values)
top_x = min(x1, x2)
top_y = min(y1, y2)
width = abs(x2 - x1)
height = abs(y2 - y1)

sq = width // 8
start_x = top_x + (sq // 2)
start_y = top_y + (sq // 2)

print("=" * 60)
print("COPY AND PASTE THESE VALUES INTO YOUR MAIN SCRIPT:")
print("=" * 60)
print(f"YOUR_NEW_X = {top_x}")
print(f"YOUR_NEW_Y = {top_y}")
print(f"YOUR_NEW_WIDTH = {width}")
print(f"YOUR_NEW_HEIGHT = {height}")
print("-" * 30)
print(f"YOUR_NEW_START_X = {start_x}")
print(f"YOUR_NEW_START_Y = {start_y}")
print(f"YOUR_NEW_SQ = {sq}")
print("=" * 60)