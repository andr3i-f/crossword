import keyboard

from types import SimpleNamespace
from typing import List


class Render:
    def __init__(self):
        self.cursor_coords = SimpleNamespace(x=0, y=0)

    def render(self, plane: List[List[str | None]]):
        for x, r in enumerate(plane):
            row: List[str] = []
            for y, c in enumerate(r):
                if c is None:
                    row.append(self.get_blocked_tile())
                elif self.cursor_coords.x == x and self.cursor_coords.y == y:
                    row.append(self.get_current_tile(c))
                else:
                    row.append(self.get_tile(c))

            print(" ".join(row))
            print()

    def get_tile(self, character: str) -> str:
        if len(character) == 0:
            return "[   ]"
        return f"[ {character} ]"

    def get_blocked_tile(self) -> str:
        return "[///]"

    def get_current_tile(self, character: str) -> str:
        if len(character) == 0:
            return "<   >"
        return f"< {character} >"

    def handle_keyboard_events(self, e) -> None:
        if e.event_type != keyboard.KEY_UP:
            return

        match (e.name):
            case "left":
                self.cursor_coords.y -= 1
            case "down":
                self.cursor_coords.x += 1
            case "right":
                self.cursor_coords.y += 1
            case "up":
                self.cursor_coords.x -= 1


def loop(r: Render, plane: List[List[str | None]]) -> None:
    pass
