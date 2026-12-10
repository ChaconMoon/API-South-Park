"""Integration tests for Kenny deaths FastAPI endpoints."""

import io
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from PIL import Image
from sqlalchemy.exc import OperationalError


@pytest.mark.integration
def test_get_kenny_death_by_id_returns_200_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 200 OK with serialized Kenny death and close the DB session."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = db_death
    mock_query.filter_by.return_value.first.return_value = db_death

    response = client.get("/api/kenny_deaths/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "episode": {
            "name": "Cartman Gets an Anal Probe",
            "url": "http://testserver/api/episodes/1",
        },
        "description": "Shot by aliens and trampled by cows.",
        "image": "http://testserver/api/kenny_deaths/1/image",
        "killer": {
            "name": "Visitors",
            "url": "http://testserver/api/characters/12",
        },
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_kenny_death_by_id_not_found_returns_404_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 404 Not Found and close the DB session when the ID does not exist."""
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = None
    mock_query.filter_by.return_value.first.return_value = None

    response = client.get("/api/kenny_deaths/999")

    assert response.status_code == 404
    assert response.json()["status"] == "Not Found"
    assert "error" in response.json()
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_kenny_death_by_id_db_error_returns_500_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 500 Database Not Available and close session on OperationalError."""
    mock_db_session.query.side_effect = OperationalError(
        "SELECT 1", {}, Exception("down")
    )

    response = client.get("/api/kenny_deaths/1")

    assert response.status_code == 500
    assert response.json()["status"] == "Database Not Available"
    assert "error" in response.json()
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_random_kenny_death_returns_200_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 200 OK with a random Kenny death and close the DB session."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    mock_db_session.query.return_value.order_by.return_value.first.return_value = db_death

    response = client.get("/api/kenny_deaths/random")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["image"] == "http://testserver/api/kenny_deaths/1/image"
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_random_kenny_death_not_found_returns_404_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 404 Not Found and close DB session when no Kenny deaths exist."""
    mock_db_session.query.return_value.order_by.return_value.first.return_value = None

    response = client.get("/api/kenny_deaths/random")

    assert response.status_code == 404
    assert response.json()["status"] == "Not Found"
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_kenny_deaths_list_returns_200_with_filters_and_compact(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 200 OK with filtered compact Kenny deaths list and close DB session."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.limit.return_value = mock_query
    mock_query.all.return_value = [db_death]

    response = client.get(
        "/api/kenny_deaths?limit=1&compact=true&episode_id=1&killer_id=12&search=aliens"
    )

    assert response.status_code == 200
    assert response.json() == {
        "kenny_deaths": {
            "0": {
                "description": "Shot by aliens and trampled by cows.",
                "url": "http://testserver/api/kenny_deaths/1",
            }
        }
    }
    assert mock_query.filter.call_count == 3
    mock_query.limit.assert_called_once_with(1)
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_kenny_deaths_list_empty_returns_404_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 404 Not Found and close DB session when no Kenny deaths match."""
    mock_db_session.query.return_value.order_by.return_value.all.return_value = []

    response = client.get("/api/kenny_deaths")

    assert response.status_code == 404
    assert response.json()["status"] == "Not Found"
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_kenny_death_image_returns_200_webp_for_small_size(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 200 WEBP image resized to small tier and close the DB session."""
    db_death = SimpleNamespace(id=2, image="img/kenny_deaths/2.png")
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = db_death
    mock_query.filter_by.return_value.first.return_value = db_death

    response = client.get("/api/kenny_deaths/2/image?size=small")

    assert response.status_code == 200
    assert response.headers["content-type"] == "image/webp"
    with Image.open(io.BytesIO(response.content)) as result_image:
        assert result_image.format == "WEBP"
        assert result_image.width == 640
        assert result_image.height <= 480
    mock_db_session.close.assert_called_once()


@pytest.mark.integration
def test_get_kenny_death_image_rejects_invalid_size_with_422(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 422 Unprocessable Entity for an unsupported image size value."""
    response = client.get("/api/kenny_deaths/2/image?size=huge")

    assert response.status_code == 422
    mock_db_session.query.assert_not_called()


@pytest.mark.integration
def test_get_kenny_death_image_not_found_returns_404_and_closes_session(
    client: TestClient,
    mock_db_session: MagicMock,
) -> None:
    """Return 404 and close DB session when requesting image of a missing death."""
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = None
    mock_query.filter_by.return_value.first.return_value = None

    response = client.get("/api/kenny_deaths/999/image")

    assert response.status_code == 404
    mock_db_session.close.assert_called_once()
