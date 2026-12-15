"""MNK-Teamprojekt."""

from mnk.board import Board

__version__ = "0.1.0"

__all__ = ["Board"]

from .player import Player, RandomPlayer

__all__ = ["Board", "Player", "RandomPlayer"]
