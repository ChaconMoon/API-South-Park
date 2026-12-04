"""Unit tests for PostgreSQL array parsing utilities in ``data_controller``."""

import pytest

from src.controller.data_controller import parse_array_to_list


@pytest.mark.unit
def test_parse_array_to_list_regular_array() -> None:
    """Convert a standard PostgreSQL array string into a list of strings."""
    assert parse_array_to_list("{item1,item2}") == ["item1", "item2"]


@pytest.mark.unit
def test_parse_array_to_list_url_array() -> None:
    """Prepend ``base_url`` to every element when ``is_url=True``."""
    result = parse_array_to_list(
        "{/img/a.png,/img/b.png}",
        is_url=True,
        base_url="http://localhost:8000/",
    )
    assert result == [
        "http://localhost:8000/img/a.png",
        "http://localhost:8000/img/b.png",
    ]


@pytest.mark.unit
def test_parse_array_to_list_empty_array() -> None:
    """Return an empty list for an empty PostgreSQL array literal."""
    assert parse_array_to_list("{}") == []


@pytest.mark.unit
@pytest.mark.parametrize("raw_value", ["", None])
def test_parse_array_to_list_empty_or_none(raw_value: str | None) -> None:
    """Return ``None`` when input is empty or ``None``."""
    assert parse_array_to_list(raw_value) is None
