"""Unit tests for birthday date formatting and lookup in ``date_controller``."""

from datetime import datetime
from typing import Callable
from unittest.mock import MagicMock, patch

import pytest
from sqlalchemy.exc import OperationalError

from src.controller.date_controller import (
    get_today_birthday,
    get_today_birthday_character,
)


@pytest.mark.unit
def test_get_today_birthday_formats_first_day_of_month() -> None:
    """Format the 1st of a month without leading zero and with 'st' suffix."""
    with patch("src.controller.date_controller.datetime") as mock_datetime:
        mock_datetime.now.return_value = datetime(2026, 4, 1)

        assert get_today_birthday() == "April 1st"


@pytest.mark.unit
@pytest.mark.parametrize(
    ("target_date", "expected"),
    [
        (datetime(2026, 4, 2), "April 2nd"),
        (datetime(2026, 11, 3), "November 3rd"),
        (datetime(2026, 4, 4), "April 4th"),
        (datetime(2026, 5, 11), "May 11th"),
        (datetime(2026, 5, 12), "May 12th"),
        (datetime(2026, 5, 13), "May 13th"),
        (datetime(2026, 7, 21), "July 21st"),
        (datetime(2026, 7, 22), "July 22nd"),
        (datetime(2026, 7, 23), "July 23rd"),
        (datetime(2026, 10, 31), "October 31st"),
    ],
)
def test_get_today_birthday_formats_ordinal_suffixes(
    target_date: datetime, expected: str
) -> None:
    """Format single-digit, teen, and twenty/thirty ordinal suffixes correctly."""
    with patch("src.controller.date_controller.datetime") as mock_datetime:
        mock_datetime.now.return_value = target_date

        assert get_today_birthday() == expected


@pytest.mark.unit
def test_get_today_birthday_character_returns_matches_and_closes_session(
    mock_db_session: MagicMock,
    make_character_db: Callable,
) -> None:
    """Return matching birthday characters and close the database session."""
    stan = make_character_db(id=4, name="Stan Marsh", birthday="October 19th")
    mock_db_session.query.return_value.filter.return_value.all.return_value = [stan]

    with patch(
        "src.controller.date_controller.get_today_birthday",
        return_value="October 19th",
    ):
        result = get_today_birthday_character(base_url="http://localhost:8000/")

    assert result == {
        "characters": [
            {
                "name": "Stan Marsh",
                "url": "http://localhost:8000/api/characters/4",
            }
        ]
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_today_birthday_character_not_found_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return Not Found message and close the session when nobody has a birthday."""
    mock_db_session.query.return_value.filter.return_value.all.return_value = []

    with patch(
        "src.controller.date_controller.get_today_birthday",
        return_value="February 29th",
    ):
        result = get_today_birthday_character(base_url="http://localhost:8000/")

    assert result == {
        "message": "No one has their birthday today",
        "status": "Not Found",
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_today_birthday_character_db_error_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return Database Not Available and close session on query OperationalError."""
    mock_db_session.query.side_effect = OperationalError(
        "SELECT 1", {}, Exception("down")
    )

    result = get_today_birthday_character(base_url="http://localhost:8000/")

    assert result["status"] == "Database Not Available"
    assert "error" in result
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_today_birthday_character_session_creation_error() -> None:
    """Return Database Not Available cleanly if get_database_session itself fails."""
    with patch(
        "src.controller.database_connection.get_database_session",
        side_effect=OperationalError("CONNECT", {}, Exception("unreachable")),
    ):
        result = get_today_birthday_character(base_url="http://localhost:8000/")

    assert result["status"] == "Database Not Available"
    assert "error" in result
