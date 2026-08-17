
from crossword.game import Game
from crossword.render import Render


def debug_print(render: Render, game: Game):
    print(f"coords: {render.cursor_coords}")
    print()