from stockfish import Stockfish
import chess
import time
import pyautogui as pp
import chess.engine
import keyboard
import tensorflow_chessbot as ttt
from PIL import Image
import os
import sys
import random

# System / Global initializations
pp.FAILSAFE = True
fen_play = ""
chessboard = {}
my_fen = ""
k = 0

# Stockfish path configuration
stockfish_path = r"D:\stockfish-windows-x86-64-avx2\stockfish\stockfish-windows-x86-64-avx2.exe"

stockfish = Stockfish(path=stockfish_path)
stockfish.reset_engine_parameters()
stockfish.set_skill_level(12)
stockfish.set_depth(8)

print("StockFish READYY!!!!")


def get_SS():
    image_path = os.path.abspath("input.png")
    region_box = (385, 189, 785, 785)
    
    pp.screenshot(image_path, region=region_box)

    if fen_play == 'b':
        im = Image.open(image_path)
        im = im.rotate(180)
        im.save(image_path)

    sys.argv = ["tensorflow_chessbot.py", "--filepath", image_path]

    try:
        return ttt.mymain()
    except Exception as e:
        print(f"Board recognition pause... retrying scan: {e}")
        time.sleep(1.5)
        pp.screenshot(image_path, region=region_box)
        if fen_play == 'b':
            im = Image.open(image_path)
            im = im.rotate(180)
            im.save(image_path)
        try:
            return ttt.mymain()
        except Exception:
            return None


def get_all_the_pos():
    global fen_play, chessboard
    chessboard = {}
    positions = []

    start_x = 434
    start_y = 238
    square_size = 98

    # Generate 8x8 grid coordinates (top-to-bottom, left-to-right)
    yy = start_y
    for i in range(8):
        xx = start_x
        for j in range(8):
            positions.append((xx, yy))
            xx += square_size
        yy += square_size

    # Side selection dialog
    choice = pp.confirm(text="Which side are you playing?", buttons=['White', 'Black'])
    if choice == 'Black':
        fen_play = 'b'
        print("Playing as BLACK (Black pieces at bottom)")
        # Black perspective grid: Top-left is h1, Bottom-right is a8
        loc = 0
        for n in range(1, 9):
            for alpha in "hgfedcba":
                keyy = alpha + str(n)
                chessboard[keyy] = positions[loc]
                loc += 1
    else:
        fen_play = 'w'
        print("Playing as WHITE (White pieces at bottom)")
        # White perspective grid: Top-left is a8, Bottom-right is h1
        loc = 0
        for n in range(8, 0, -1):
            for alpha in "abcdefgh":
                keyy = alpha + str(n)
                chessboard[keyy] = positions[loc]
                loc += 1

    return chessboard


def move_on_chess(move):
    a = move[0:2]
    b = move[2:4]

    if (a not in chessboard.keys()) or (b not in chessboard.keys()):
        pp.alert(a + " to " + b + "\n Invalid move coordinates")
    else:
        pp.click(chessboard[a])
        pp.sleep(0.2)
        pp.click(chessboard[b])
        print(f"MOVED : {a} ---> {b}")


def find_best_move():
    global k
    k += 1

    try:
        stockfish.set_fen_position(my_fen)
    except Exception as e:
        print(f"Invalid FEN detected ({e}). Skipping move generation.")
        return None

    if k % 10 == 0:
        five_top_moves = stockfish.get_top_moves(3)
        if len(five_top_moves) > 1:
            bm = five_top_moves[1]['Move']
        else:
            bm = str(stockfish.get_best_move())
    else:
        bm = str(stockfish.get_best_move())

    print(f"Stockfish Move: {bm}")
    return bm


# ------------------------MAIN----------------------------
# ------------------------MAIN----------------------------

pp.alert("Proceeddd??")
location_ka_board = get_all_the_pos()
print(f"fen play == {fen_play}")

while True:
    k = 0
    while not keyboard.is_pressed('q'):
        time.sleep(1)
        
        ss_result = get_SS()
        if ss_result is None:
            print("Skipping iteration due to failed board scan...")
            continue
            
        raw_fen = str(ss_result)
        
        # Replace active color turn in FEN output
        parts = raw_fen.split(' ')
        if len(parts) > 1:
            parts[1] = fen_play
            my_fen = " ".join(parts)
        else:
            my_fen = raw_fen

        print(f"GOT FEN!: {my_fen}")
        best_move = find_best_move()
        
        # --- HERE IS THE UPDATED SNIPPET ---
        if best_move:
            # Generate a random thinking delay (between 0.0 and 0.5 seconds)
            think_delay = random.uniform(0.0, 0.5)
            print(f"Simulating human thought: waiting {think_delay:.2f} seconds...")
            time.sleep(think_delay)

            move_on_chess(best_move)
            time.sleep(1.5)  # Wait for UI animation to settle
            print("---------------------------------------------------")
        
        time.sleep(2)

    option = pp.confirm("Wanna Play Again ??")
    if option != "OK":
        break

    location_ka_board = get_all_the_pos()