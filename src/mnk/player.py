import random


class Player:
    "Klasse für Spieler (Mensch, Computer)"

    def __init__(self, name, player_number):  # speichert Name, Spielernummer (1 oder 2)
        if player_number != 1 or player_number != 2:
            raise ValueError("Die Spielernummern 1 oder 2 sind nur erlaubt!")
            self.name = name
            self.player_number = player_number

    def choose_move(
        self, board
    ):  # Zug soll hier ausgewählt werden, und wird als Tupel zurückgegeben
        raise NotImplementedError(
            "choose_move wird in den Unterklassen umgesetzt."
        )  # Hier wird nur festegelegt dass ein Spieler einen Zug haben soll, nicht wie er funktioniert


class RandomPlayer(Player):  # Wählt zufällig freies Feld
    def choose_move(self, board):
        cells = board.free_cells()  # Freie Felder

        if len(cells) == 0:
            raise ValueError("Auf dem Spielfeld ist kein Feld mehr frei!")
        return random.choice(cells)
