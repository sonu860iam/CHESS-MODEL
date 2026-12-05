from stockfish import Stockfish
import chess
import time
import pyautogui as pp
import chess.engine
import keyboard
import tensorflow_chessbot as ttt
from datetime import datetime
import os
import sys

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
stockfish.set_skill_level(9)
stockfish.set_depth(7)

print("StockFish READYY!!!!")


def get_SS():
    image_path = os.path.abspath("input.png")
    # Region bounding box for screen capturing the chessboard
    pp.screenshot(image_path, region=(300, 150, 810, 800))

    # Pass filepath directly into sys.argv so tensorflow_chessbot reads input.png reliably
    sys.argv = ["tensorflow_chessbot.py", "--filepath", image_path]

    try:
        return ttt.mymain()  # find fen of the board
    except Exception as e:
        print(f"Error reading chess board: {e}")
        time.sleep(2)
        pp.screenshot(image_path, region=(300, 150, 810, 800))
        return ttt.mymain()


def flip():
    time.sleep(0.1)
    pp.click(1130, 234)


def get_all_the_pos():
    global fen_play, chessboard
    xx = 353
    yy = 153
    chessboard = {}
    positions = []

    # defining keys
    for n in range(1, 9):
        for alpha in "abcdefgh":
            keyy = alpha + str(n)
            chessboard[keyy] = (0, 0)

    # defining x y pos
    for i in range(8):
        xx = 353
        for j in range(8):
            positions.append((xx, yy))
            xx += 106
        yy += 106

    loc = 0
    for n in range(8, 0, -1):
        for alpha in "abcdefgh":
            keyy = alpha + str(n)
            chessboard[keyy] = positions[loc]
            loc += 1

    # Detect color using range tolerance rather than strict exact matching
    pixel_rgb = pp.pixel(361, 901)
    print(f"Detected Pixel RGB at (361, 901): {pixel_rgb}")

    if pixel_rgb[1] > 150:  # White piece side detected
        print("DOWN WHITE")
        fen_play = 'w'
        loc = 0
        for n in range(8, 0, -1):
            for alpha in "abcdefgh":
                keyy = alpha + str(n)
                chessboard[keyy] = positions[loc]
                loc += 1
    elif pixel_rgb[1] < 100:  # Black piece side detected
        print("DOWN BLACK so flipping !! ")
        flip()
        fen_play = "b"
    else:
        choice = pp.confirm(
            text="Could not auto-detect side. Playing as White?",
            buttons=['White', 'Black']
        )
        if choice == 'White':
            fen_play = 'w'
        else:
            flip()
            fen_play = 'b'

    return chessboard


def move_on_chess(move):
    global k
    k += 1
    a = move[0:2]
    b = move[2:4]

    if (a not in chessboard.keys()) or (b not in chessboard.keys()):
        pp.alert(a + " to " + b + "\n You only move")
    else:
        pp.click(chessboard[a])
        pp.sleep(0.2)
        pp.click(chessboard[b])
        print(f"MOVED :  {a} ---> {b}")


def find_best_move():
    global k
    k += 1
    stockfish.set_fen_position(my_fen)

    if k % 5 == 0:
        top_moves = stockfish.get_top_moves(3)
        if len(top_moves) >= 3:
            bm = top_moves[2]['Move']
        elif len(top_moves) > 0:
            bm = top_moves[0]['Move']
        else:
            bm = str(stockfish.get_best_move())
    else:
        bm = str(stockfish.get_best_move())

    print(f"Stockfish move: {bm}")
    return bm


def whiteorblack():
    if pp.pixel(361, 901)[2] > 128:
        return 255
    else:
        return 0


# ------------------------MAIN----------------------------

pp.alert("Proceeddd??")
location_ka_board = get_all_the_pos()

print(f"fen play == {fen_play}")

option = "OK"
while True:
    if option == "OK":
        k = 0
        if fen_play == 'b':
            colour = 36
            while not keyboard.is_pressed('q'):
                if (
                    pp.pixel(63, 463)[1] in range(colour - 10, colour + 10)
                    or pp.pixel(63, 463)[0] in range(170, 176)
                ):
                    time.sleep(0.2)
                    my_fen = str(get_SS())
                    print(f"fen play is {fen_play}")
                    my_fen = my_fen.replace('w', 'b')
                    print(f"GOT FEN! {my_fen}")
                    best_move = find_best_move()
                    move_on_chess(best_move)
                    print("---------------------------------------------------")

        elif fen_play == 'w':
            colour = 255
            my_fen = str(get_SS())
            my_fen = my_fen.replace('w', fen_play)
            print(f"GOT FEN!: {my_fen}")
            best_move = find_best_move()
            move_on_chess(best_move)
            print("---------------------------------------------------")

            while not keyboard.is_pressed('q'):
                if (
                    pp.pixel(61, 592)[1] in range(colour - 10, colour + 10)
                    or pp.pixel(61, 592)[0] in range(170, 176)
                ):
                    time.sleep(0.2)
                    my_fen = str(get_SS())
                    print(f"fen play is {fen_play}")
                    my_fen = my_fen.replace('w', 'w')
                    print(f"GOT FEN! {my_fen}")
                    best_move = find_best_move()
                    move_on_chess(best_move)
                    print("---------------------------------------------------")

        print("done babyy")

    option = pp.confirm("Wanna Play Again ??")
    if option != "OK":
        break

    location_ka_board = get_all_the_pos()
    print("------------------------NEXT-MATCH--------------------------")
    print(location_ka_board)
    colour = whiteorblack()