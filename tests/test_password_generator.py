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


def run_with_options(monkeypatch, capsys, *options):
    """Run the program with command-line options and return the password. It must not ask anything."""
    def unexpected_input(prompt=""):
        raise AssertionError("the program asked for input")

    monkeypatch.setattr("builtins.input", unexpected_input)
    password_generator.main(options)
    return capsys.readouterr().out.strip().removeprefix("Generated password: ")


def test_length_option(monkeypatch, capsys):
    assert len(run_with_options(monkeypatch, capsys, "--length", "20")) == 20


@pytest.mark.parametrize(
    "option, left_out",
    [("--no-upper", string.ascii_uppercase), ("--no-lower", string.ascii_lowercase),
     ("--no-digits", string.digits), ("--no-symbols", string.punctuation)],
)
def test_options_leave_out_only_their_character_type(monkeypatch, capsys, option, left_out):
    password = run_with_options(monkeypatch, capsys, "--length", "500", option)
    for pool in (string.ascii_uppercase, string.ascii_lowercase, string.digits, string.punctuation):
        assert any(c in pool for c in password) == (pool != left_out)


def test_program_still_asks_for_the_length_without_the_option(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt="": "30")
    password_generator.main(["--no-symbols"])
    password = capsys.readouterr().out.strip().removeprefix("Generated password: ")
    assert len(password) == 30
    assert password.isalnum()


@pytest.mark.parametrize(
    "options",
    [["--length", "3"], ["--length", "1025"], ["--length", "abc"],
     ["--length", "12", "--no-upper", "--no-lower", "--no-digits", "--no-symbols"]],
)
def test_wrong_options_give_an_error_and_no_password(capsys, options):
    with pytest.raises(SystemExit) as stopped:
        password_generator.main(options)
    assert stopped.value.code == 2
    assert "Generated password" not in capsys.readouterr().out
