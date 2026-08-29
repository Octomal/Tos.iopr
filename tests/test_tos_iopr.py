import pytest

from tos_iopr import add, greet, mean, normalize_name, parse_int


def test_greet_uses_default_name():
    assert greet() == "Hello, world!"


def test_greet_normalizes_name():
    assert greet("  jane   doe  ") == "Hello, jane doe!"


def test_add_handles_numeric_like_values():
    assert add(2, 3) == 5.0
    assert add("2", "3") == 5.0


def test_mean_works_for_sequence():
    assert mean([1, 2, 3, 4]) == 2.5


def test_parse_int_returns_default_for_invalid_values():
    assert parse_int("abc", default=7) == 7
    assert parse_int("abc", default=0) == 0


def test_parse_int_raises_without_default():
    with pytest.raises(ValueError):
        parse_int("abc")


def test_normalize_name_rejects_none():
    with pytest.raises(TypeError):
        normalize_name(None)
