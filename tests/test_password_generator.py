import string

import pytest

import password_generator
from password_generator import generate_password, read_length


def test_default_length_and_all_types_present():
    for _ in range(200):
        password = generate_password()
        assert len(password) == 12
        assert any(c in string.ascii_uppercase for c in password)
        assert any(c in string.ascii_lowercase for c in password)
        assert any(c in string.digits for c in password)
        assert any(c in string.punctuation for c in password)


def test_minimum_length_still_has_every_type():
    for _ in range(200):
        password = generate_password(4)
        assert {
            any(c in string.ascii_uppercase for c in password),
            any(c in string.ascii_lowercase for c in password),
            any(c in string.digits for c in password),
            any(c in string.punctuation for c in password),
        } == {True}


def test_only_selected_types_are_used():
    password = generate_password(50, use_upper=False, use_symbols=False)
    assert set(password) <= set(string.ascii_lowercase + string.digits)


def test_guaranteed_characters_are_not_always_first():
    # Digits only make up 10 of 94 characters; without the shuffle the
    # guaranteed digit would always sit at position 2.
    positions = set()
    for _ in range(200):
        password = generate_password(4)
        positions.add(next(i for i, c in enumerate(password) if c in string.digits))
    assert len(positions) > 1


def test_no_types_selected():
    with pytest.raises(ValueError):
        generate_password(12, False, False, False, False)


@pytest.mark.parametrize("length", [-5, 0, 3])
def test_too_short_is_rejected(length):
    with pytest.raises(ValueError):
        generate_password(length)


@pytest.mark.parametrize(
    "text, expected",
    [("16", 16), (" 8 ", 8), ("4", 4), ("1024", 1024), ("3", None),
     ("0", None), ("-10", None), ("1025", None), ("abc", None), ("", None)],
)
def test_read_length(text, expected):
    assert read_length(text) == expected


def test_main_falls_back_to_default(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt="": "0")
    password_generator.main()
    out = capsys.readouterr().out
    assert "using default length 12" in out
    password = out.strip().splitlines()[-1].removeprefix("Generated password: ")
    assert len(password) == 12


@pytest.mark.parametrize("stop", [EOFError, KeyboardInterrupt])
def test_cancelling_the_prompt_ends_without_a_password(monkeypatch, capsys, stop):
    def cancelled_input(prompt=""):
        raise stop

    monkeypatch.setattr("builtins.input", cancelled_input)
    password_generator.main()
    assert capsys.readouterr().out == "\nCancelled.\n"
