"""Integration tests for character endpoints wired to ``characters_controller``."""

from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError


@pytest.mark.integration
def test_get_character_by_id_not_found_returns_404_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 404 Not Found and close DB session when character ID does not exist."""
    mock_db_session.query.return_value.filter.return_value.first.return_value = None

    response = client.get("/api/characters/999")

    assert response.status_code == 404
    assert response.json()["status"] == "Not Found"
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_random_character_not_found_returns_404_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 404 Not Found and close DB session when no random character matches."""
    mock_db_session.query.return_value.order_by.return_value.first.return_value = None

    response = client.get("/api/characters/random")

    assert response.status_code == 404
    assert response.json()["status"] == "Not Found"
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_random_character_db_error_returns_500_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 500 Database Not Available and close session on OperationalError."""
    mock_db_session.query.side_effect = OperationalError(
        "SELECT 1", {}, Exception("down")
    )

    response = client.get("/api/characters/random")

    assert response.status_code == 500
    assert response.json()["status"] == "Database Not Available"
    mock_db_session.close.assert_called_once()
