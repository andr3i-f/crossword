from __future__ import annotations
from typing import List

# what is a crossword puzzle game?

# 2d plane
# some blocks in the 2d plane are "off"
# words across and down
# hints for each across / down


class Game:
    def __init__(self):
        self.filename: str | None = None
        self.key: List[List[str | None]] | None = None
        self.plane: List[List[str | None]] | None = None
        self.hints: dict[str : dict[int:str]] | None = None

    def save(self) -> bool:
        pass

    @staticmethod
    def generate_new_game() -> Game:
        pass

    @staticmethod
    def load_game(filename: str) -> Game:
        pass

    @staticmethod
    def get_local_games() -> List[Game]:
        pass
