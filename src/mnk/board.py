"""Spielfeld für das MNK-Spiel."""

import numpy as np


class Board:
    """Speichert das Spielfeld und kennt die Regeln für Züge und Sieg."""

    def __init__(self, m, n, k):
        """Erstellt ein leeres Feld mit m Zeilen, n Spalten und Siegbedingung k."""
        if m < 1 or n < 1:
            raise ValueError("Das Feld braucht mindestens eine Zeile und eine Spalte.")
        if k < 1 or k > max(m, n):
            raise ValueError("k muss zwischen 1 und der längeren Seite liegen.")
        self.m = m
        self.n = n
        self.k = k
        self.array = np.zeros((m, n), dtype=int)

    def is_on_board(self, row, col):
        """Prüft, ob (row, col) innerhalb des Feldes liegt."""
        return 0 <= row < self.m and 0 <= col < self.n

    def is_valid_move(self, row, col):
        """Prüft, ob das Feld innerhalb liegt und noch frei ist."""
        return self.is_on_board(row, col) and self.array[row, col] == 0

    def place(self, row, col, player_number):
        """Setzt einen Stein. Ein ungültiger Zug löst einen ValueError aus."""
        if player_number != 1 and player_number != 2:
            raise ValueError("Die Spielernummer muss 1 oder 2 sein.")
        if not self.is_valid_move(row, col):
            raise ValueError("Das Feld liegt außerhalb oder ist schon besetzt.")
        self.array[row, col] = player_number

    def free_cells(self):
        """Gibt alle freien Felder als Liste von (row, col) zurück."""
        cells = []
        for row in range(self.m):
            for col in range(self.n):
                if self.array[row, col] == 0:
                    cells.append((row, col))
        return cells

    def is_full(self):
        """Gibt True zurück, wenn kein Feld mehr frei ist."""
        return len(self.free_cells()) == 0

    def copy(self):
        """Gibt ein neues Board mit einer eigenen Kopie des Arrays zurück."""
        new_board = Board(self.m, self.n, self.k)
        new_board.array = self.array.copy()
        return new_board

    def display(self):
        """Platzhalter: gibt vorerst das rohe Array aus."""
        symbole = [".", "X", "0"]
        buchstaben = "abcdefghijklmnopqrstuvwxyz"
        if self.n > len(buchstaben):
            raise ValueError("Die Anzeige erlaubt höchstens 26 Spalten.")
        breite = len(str(self.m))
        header = " " * breite
        for col in range(self.n):
            header = header + " " + buchstaben[col]
        print(header)
        for row in range(self.m):
            label = str(row + 1)
            line = " " * (breite - len(label)) + label
            for col in range(self.n):
                line = line + " " + symbole[self.array[row, col]]
            print(line)
        

    def winner(self):
        """Platzhalter: gibt vorerst nichts zurück, also None."""
