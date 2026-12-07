"""Tests für den Paket-Einstiegspunkt."""

from mnk.__main__ import main


def test_main_prints_start_message(capsys):
    main()

    assert capsys.readouterr().out == "MNK-Teamprojekt: Startklar.\n"
