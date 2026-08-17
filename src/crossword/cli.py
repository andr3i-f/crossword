import argparse
import os
import select
import subprocess
import sys
import termios
import tty
from contextlib import contextmanager

from crossword.render import Render
from crossword.utils import debug_print

def main():
    args = parse_arguments()
    loop(_debug=args.debug)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--continue-game", action="store_true", help="continues previously game"
    )
    parser.add_argument(
        "--list-games", action="store_true", help="lists locally saved games"
    )
    parser.add_argument("--new-game", action="store_true", help="starts new game")
    parser.add_argument("--debug", action="store_true", help="useful for debugging while developing")

    return parser.parse_args()


@contextmanager
def terminal_key_mode():
    file_descriptor = sys.stdin.fileno()
    original_settings = termios.tcgetattr(file_descriptor)

    try:
        tty.setcbreak(file_descriptor)
        yield
    finally:
        termios.tcsetattr(file_descriptor, termios.TCSADRAIN, original_settings)


def loop(_debug: bool = False):
    r = Render()
    plane = [["a", "b", "c", None], [None, "", "", None], ["", "", "", ""], [None, None, "", ""]]

    with terminal_key_mode():
        while True:
            subprocess.run("clear", shell=True)

            if _debug:
                debug_print(r, None)

            r.render(plane)

            event = read_key()
            handle_keyboard_events(event, r)


def read_key() -> str:
    file_descriptor = sys.stdin.fileno()
    first_byte = os.read(file_descriptor, 1)

    if first_byte != b"\x1b":
        return first_byte.decode(errors="ignore")

    if not select.select([file_descriptor], [], [], 0.02)[0]:
        return "esc"

    second_byte = os.read(file_descriptor, 1)
    if second_byte not in {b"[", b"O"}:
        return "esc"

    if not select.select([file_descriptor], [], [], 0.02)[0]:
        return "esc"

    third_byte = os.read(file_descriptor, 1)
    match third_byte:
        case b"A":
            return "up"
        case b"B":
            return "down"
        case b"C":
            return "right"
        case b"D":
            return "left"
        case _:
            return "esc"


def handle_keyboard_events(event: str, render):
    if len(event) == 0:
        return

    match event:
        case "right":
            render.cursor_coords.y += 1
        case "left":
            render.cursor_coords.y -= 1
        case "up":
            render.cursor_coords.x -= 1
        case "down":
            render.cursor_coords.x += 1
        case "esc":
            sys.exit(0)
        case "_":
            return

if __name__ == "__main__":
    main()
