"""Tests für die Gewinnprüfung."""

from mnk import Board

HORIZONTAL = [(2, 0), (2, 1), (2, 2), (2, 3)]
VERTICAL = [(0, 3), (1, 3), (2, 3), (3, 3)]
DIAGONAL_DOWN = [(0, 0), (1, 1), (2, 2), (3, 3)]
DIAGONAL_UP = [(4, 0), (3, 1), (2, 2), (1, 3)]


def board_with(m, n, k, cells, player_number):
    """Erstellt ein Board und setzt auf alle cells einen Stein von player_number."""
    board = Board(m, n, k)
    for row, col in cells:
        board.place(row, col, player_number)
    return board


def test_empty_board_has_no_winner():
    assert Board(5, 5, 4).winner() is None


def test_win_in_all_four_directions_for_both_players():
    for cells in [HORIZONTAL, VERTICAL, DIAGONAL_DOWN, DIAGONAL_UP]:
        for player_number in [1, 2]:
            board = board_with(5, 5, 4, cells, player_number)
            assert board.winner() == player_number


def test_one_stone_less_than_k_is_no_win():
    for cells in [HORIZONTAL, VERTICAL, DIAGONAL_DOWN, DIAGONAL_UP]:
        board = board_with(5, 5, 4, cells[:3], 1)
        assert board.winner() is None


def test_gap_is_no_win():
    board = board_with(5, 5, 4, [(2, 0), (2, 1), (2, 3), (2, 4)], 1)
    assert board.winner() is None


def test_stone_of_the_other_player_breaks_the_line():
    board = board_with(5, 5, 4, [(2, 0), (2, 1), (2, 3), (2, 4)], 1)
    board.place(2, 2, 2)
    assert board.winner() is None


def test_more_than_k_stones_is_a_win():
    board = board_with(5, 5, 4, [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4)], 2)
    assert board.winner() == 2


def test_win_at_edge_and_corner():
    last_row = board_with(5, 5, 4, [(4, 1), (4, 2), (4, 3), (4, 4)], 1)
    assert last_row.winner() == 1
    last_col = board_with(5, 5, 4, [(1, 4), (2, 4), (3, 4), (4, 4)], 2)
    assert last_col.winner() == 2


def test_both_diagonals_on_level_2():
    down = board_with(8, 8, 4, [(4, 4), (5, 5), (6, 6), (7, 7)], 1)
    assert down.winner() == 1
    up = board_with(8, 8, 4, [(3, 4), (2, 5), (1, 6), (0, 7)], 2)
    assert up.winner() == 2


def test_both_diagonals_on_level_3():
    down = board_with(10, 10, 5, [(5, 5), (6, 6), (7, 7), (8, 8), (9, 9)], 2)
    assert down.winner() == 2
    up = board_with(10, 10, 5, [(9, 0), (8, 1), (7, 2), (6, 3), (5, 4)], 1)
    assert up.winner() == 1


def test_four_stones_are_not_enough_on_level_3():
    board = board_with(10, 10, 5, [(5, 5), (6, 6), (7, 7), (8, 8)], 1)
    assert board.winner() is None


def test_board_that_is_not_square():
    wide = board_with(3, 6, 4, [(1, 2), (1, 3), (1, 4), (1, 5)], 1)
    assert wide.winner() == 1
    full_column = board_with(3, 6, 4, [(0, 0), (1, 0), (2, 0)], 2)
    assert full_column.winner() is None


def test_winner_does_not_change_the_board():
    board = board_with(5, 5, 4, HORIZONTAL, 1)
    before = board.array.copy()
    board.winner()
    assert (board.array == before).sum() == 25


def test_winner_returns_a_plain_python_number():
    result = board_with(5, 5, 4, HORIZONTAL, 2).winner()
    assert result == 2
    assert isinstance(result, int)
