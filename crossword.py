import argparse

from typing import Tuple


def main():
    continue_game, list_games, new_game = parse_arguments()


def parse_arguments() -> Tuple[bool, bool, bool]:
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--continue", action="store_true", help="continues previously game"
    )
    parser.add_argument("--list", action="store_true", help="lists locally saved games")
    parser.add_argument("--new", action="store_true", help="starts new game")

    return parser.parse_args()


if __name__ == "__main__":
    main()
