import keyboard
import argparse
import subprocess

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
    parser.add_argument(
        "--debug", action="store_true", help="useful for debugging while developing"
    )

    return parser.parse_args()


def loop(_debug: bool = False):
    r = Render()
    plane = [
        ["a", "b", "c", None],
        [None, "", "", None],
        ["", "", "", ""],
        [None, None, "", ""],
    ]

    print("yo")

    while True:
        subprocess.run("clear")

        if _debug:
            debug_print(r, None)

        r.render(plane)

        event = keyboard.read_event()
        r.handle_keyboard_events(event)


if __name__ == "__main__":
    main()
