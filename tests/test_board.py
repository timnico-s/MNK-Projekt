"""Tests für das Spielfeld."""

from mnk import Board

SIZES = [(5, 5, 4), (8, 8, 4), (10, 10, 5), (7, 7, 4), (3, 6, 3)]


def place_raises(board, row, col, player_number):
    """Gibt True zurück, wenn place einen ValueError auslöst."""
    try:
        board.place(row, col, player_number)
        return False
    except ValueError:
        return True


def board_raises(m, n, k):
    """Gibt True zurück, wenn Board(m, n, k) einen ValueError auslöst."""
    try:
        Board(m, n, k)
        return False
    except ValueError:
        return True


def test_new_board_is_empty():
    for m, n, k in SIZES:
        board = Board(m, n, k)
        assert board.m == m
        assert board.n == n
        assert board.k == k
        assert board.array.shape == (m, n)
        assert board.array.dtype.kind == "i"
        assert (board.array == 0).all()


def test_place_sets_stones():
    board = Board(5, 5, 4)
    board.place(0, 0, 1)
    board.place(4, 3, 2)
    assert board.array[0, 0] == 1
    assert board.array[4, 3] == 2


def test_place_rejects_occupied_cell():
    board = Board(5, 5, 4)
    board.place(2, 2, 1)
    before = board.array.copy()
    assert place_raises(board, 2, 2, 2)
    assert (board.array == before).all()


def test_place_rejects_cell_outside():
    board = Board(3, 6, 3)
    before = board.array.copy()
    assert place_raises(board, 3, 0, 1)
    assert place_raises(board, 0, 6, 1)
    assert place_raises(board, -1, 0, 1)
    assert place_raises(board, 0, -1, 1)
    assert (board.array == before).all()


def test_place_rejects_wrong_player_number():
    board = Board(5, 5, 4)
    before = board.array.copy()
    assert place_raises(board, 0, 0, 0)
    assert place_raises(board, 0, 0, 3)
    assert (board.array == before).all()


def test_invalid_sizes_raise_value_error():
    assert board_raises(0, 5, 3)
    assert board_raises(5, 0, 3)
    assert board_raises(5, 5, 0)
    assert board_raises(5, 5, 6)
    assert board_raises(3, 6, 7)


def test_k_may_be_as_long_as_the_longer_side():
    assert not board_raises(5, 5, 5)
    assert not board_raises(3, 6, 6)


def test_is_valid_move():
    board = Board(3, 6, 3)
    board.place(1, 1, 1)
    assert board.is_valid_move(0, 0)
    assert board.is_valid_move(2, 5)
    assert not board.is_valid_move(1, 1)
    assert not board.is_valid_move(3, 0)
    assert not board.is_valid_move(-1, 0)


def test_copy_is_independent():
    board = Board(5, 5, 4)
    board.place(0, 0, 1)
    copy = board.copy()
    copy.place(1, 1, 2)
    assert board.array[1, 1] == 0
    assert copy.array[0, 0] == 1
    assert (copy.m, copy.n, copy.k) == (5, 5, 4)


def test_free_cells_and_is_full():
    board = Board(2, 2, 2)
    assert len(board.free_cells()) == 4
    assert not board.is_full()

    board.place(0, 0, 1)
    board.place(0, 1, 2)
    assert board.free_cells() == [(1, 0), (1, 1)]
    assert not board.is_full()

    board.place(1, 0, 1)
    board.place(1, 1, 2)
    assert board.free_cells() == []
    assert board.is_full()


def test_smallest_valid_board():
    board = Board(1, 1, 1)
    assert board.free_cells() == [(0, 0)]
    board.place(0, 0, 1)
    assert board.is_full()
