import argparse


def main():
    args = parse_arguments()


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--continue-game", action="store_true", help="continues previously game"
    )
    parser.add_argument(
        "--list-games", action="store_true", help="lists locally saved games"
    )
    parser.add_argument("--new-game", action="store_true", help="starts new game")

    return parser.parse_args()


if __name__ == "__main__":
    main()
