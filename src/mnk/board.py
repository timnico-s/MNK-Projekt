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
        print(self.array)

    def winner(self): #durchläuft alle Felder und ruft für jeden Stein count_line in die Vier richtungen auf
        """Gibt 1 oder 2 zurück, wenn jemand k Steine in Folge hat, sonst None."""
        richtungen = [(0, 1), (1, 0), (1, 1), (-1, 1)] #oben, rechts, oben-rechts, unten-rechts, damit ist alles abgedeckt
        for reihe in range(self.m):
            for spalte in range(self.n):
                spieler = self.array[reihe, spalte] #speichert den Wert des Startfelds
                if spieler != 0:                            #Wenn Stein gefunden:
                    for d_spalte, d_reihe in richtungen:    #zählt in vier Richtungen wie viele gleiche Steine liegen
                        if self.count_line(reihe, spalte, d_reihe, d_spalte) >= self.k:
                            return int(spieler)             #gibt den Spieler aus welcher genügend Steine in richtiger Reihenfolge hat
        return None

    def count_line(self, reihe, spalte, d_reihe, d_spalte):
        """Zählt gleiche Steine ab (reihe, spalte) in Richtung (d_reihe, d_spalte)."""
        spieler = self.array[reihe, spalte] #speichert den Wert des Startfelds
        count = 0
        while self.is_on_board(reihe, spalte) and self.array[reihe, spalte] == spieler: #Prüft ob wir noch auf dem Feld sind und ob es derselbe Spieler ist
            count = count + 1
            reihe = reihe + d_reihe     #für d_reihe und d_spalte werden die Richtungen aus Winner übertragen.
            spalte = spalte + d_spalte  #durch das Addieren gehen wir in jede Richtung
        return count
