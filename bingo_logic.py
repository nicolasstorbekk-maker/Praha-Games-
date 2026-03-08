# bingo_logic.py
# Pure helper functions — no Streamlit imports here

import random
from events import EVENTS


def new_board() -> list[str]:
    """Return a shuffled list of 25 events for the board."""
    board = EVENTS.copy()
    random.shuffle(board)
    return board


def check_bingo(marked: list[bool]) -> bool:
    """Return True if 20 or more tasks are marked."""
    return sum(marked) >= 20


def count_marked(marked: list[bool]) -> int:
    """Return number of marked cells."""
    return sum(marked)


