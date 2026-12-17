from mnk.human_player import parse_move


def test_parse_move_legal():
    assert parse_move("3b") == (2,1)
    assert parse_move("3B") == (2,1)
    assert parse_move(" 3b ") == (2,1)
    assert parse_move("10j") == (9,9)
    assert parse_move("1a") == (0,0)

def test_parse_move_illegal():
    for text in ["", "0" , "1", "3xb", "b", "vier", "-1b", "3!" ]:
        assert parse_move() == None


