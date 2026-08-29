"""Utilities for the Tos.iopr package scaffold.

This module intentionally provides a small, stable API that can be used in
basic tests and quick scripting without requiring any additional project
setup.
"""

from __future__ import annotations

from typing import Iterable, SupportsFloat

__all__ = [
    "__version__",
    "add",
    "greet",
    "mean",
    "normalize_name",
    "parse_int",
    "main",
]

__version__ = "0.1.0"
_MISSING = object()


def greet(name: str = "world") -> str:
    """Return a friendly greeting for the supplied name."""
    cleaned = normalize_name(name)
    return f"Hello, {cleaned}!"


def add(a: SupportsFloat, b: SupportsFloat) -> float:
    """Return the sum of two numeric values."""
    return float(a) + float(b)


def normalize_name(value: str) -> str:
    """Normalize a text name by stripping whitespace and collapsing spaces."""
    if value is None:
        raise TypeError("value must not be None")
    return " ".join(str(value).strip().split())


def parse_int(value: object, *, default: object = _MISSING) -> int:
    """Parse an integer value, optionally returning a default on failure."""
    try:
        return int(value)
    except (TypeError, ValueError):
        if default is not _MISSING:
            return int(default)
        raise


def mean(values: Iterable[SupportsFloat]) -> float:
    """Return the arithmetic mean for the given collection of numeric values."""
    sequence = list(values)
    if not sequence:
        raise ValueError("values must not be empty")
    return sum(float(value) for value in sequence) / len(sequence)


def main() -> None:
    """Simple CLI entry point for the package."""
    print(greet())


if __name__ == "__main__":
    main()
