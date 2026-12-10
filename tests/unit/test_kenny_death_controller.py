"""Unit tests for ``kenny_deaths_controller``."""

import asyncio
import io
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
from fastapi.responses import StreamingResponse
from PIL import Image
from sqlalchemy.exc import OperationalError
from sqlalchemy.sql.functions import Function

from src.controller.others.kenny_deaths_controller import (
    get_kenny_death_by_id,
    get_kenny_death_image_by_id,
    get_kenny_deaths_list,
    get_random_kenny_death,
)


@pytest.mark.unit
def test_get_kenny_death_by_id_returns_death_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return serialized Kenny death by ID and close the database session."""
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

    result = get_kenny_death_by_id(id=1, base_url="http://localhost:8000/")

    assert result == {
        "id": 1,
        "episode": {
            "name": "Cartman Gets an Anal Probe",
            "url": "http://localhost:8000/api/episodes/1",
        },
        "description": "Shot by aliens and trampled by cows.",
        "image": "http://localhost:8000/api/kenny_deaths/1/image",
        "killer": {
            "name": "Visitors",
            "url": "http://localhost:8000/api/characters/12",
        },
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_death_by_id_db_error_returns_database_not_available(
    mock_db_session: MagicMock,
) -> None:
    """Return Database Not Available and close session on OperationalError."""
    mock_db_session.query.side_effect = OperationalError(
        "SELECT 1", {}, Exception("down")
    )

    result = get_kenny_death_by_id(id=1, base_url="http://localhost:8000/")

    assert result["status"] == "Database Not Available"
    assert "error" in result
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_death_by_id_with_metadata_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return wrapped Kenny death payload with metadata and close the DB session."""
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
    mock_query.count.return_value = 105

    result = get_kenny_death_by_id(id=1, base_url="http://localhost:8000/", metadata=True)

    assert result == {
        "kenny_death": {
            "id": 1,
            "episode": {
                "name": "Cartman Gets an Anal Probe",
                "url": "http://localhost:8000/api/episodes/1",
            },
            "description": "Shot by aliens and trampled by cows.",
            "image": "http://localhost:8000/api/kenny_deaths/1/image",
            "killer": {
                "name": "Visitors",
                "url": "http://localhost:8000/api/characters/12",
            },
        },
        "metadata": {
            "total_kenny_deaths_in_database": 105,
        },
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_death_by_id_not_found_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return Not Found and close the DB session when the ID does not exist."""
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = None
    mock_query.filter_by.return_value.first.return_value = None

    result = get_kenny_death_by_id(id=999, base_url="http://localhost:8000/")

    assert result["status"] == "Not Found"
    assert "error" in result
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_death_by_id_session_creation_error() -> None:
    """Return Database Not Available cleanly if get_database_session itself fails."""
    with patch(
        "src.controller.database_connection.get_database_session",
        side_effect=OperationalError("CONNECT", {}, Exception("unreachable")),
    ):
        result = get_kenny_death_by_id(id=1, base_url="http://localhost:8000/")

    assert result["status"] == "Database Not Available"
    assert "error" in result


@pytest.mark.unit
def test_get_random_kenny_death_returns_death_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return a random serialized Kenny death and close the database session."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    (
        mock_db_session.query.return_value.order_by.return_value.first.return_value
    ) = db_death

    result = get_random_kenny_death(base_url="http://localhost:8000/")

    assert result == {
        "id": 1,
        "episode": {
            "name": "Cartman Gets an Anal Probe",
            "url": "http://localhost:8000/api/episodes/1",
        },
        "description": "Shot by aliens and trampled by cows.",
        "image": "http://localhost:8000/api/kenny_deaths/1/image",
        "killer": {
            "name": "Visitors",
            "url": "http://localhost:8000/api/characters/12",
        },
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_random_kenny_death_with_metadata_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return wrapped random Kenny death with metadata and close the DB session."""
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
    mock_query.order_by.return_value.first.return_value = db_death
    mock_query.count.return_value = 105

    result = get_random_kenny_death(base_url="http://localhost:8000/", metadata=True)

    assert result == {
        "kenny_death": {
            "id": 1,
            "episode": {
                "name": "Cartman Gets an Anal Probe",
                "url": "http://localhost:8000/api/episodes/1",
            },
            "description": "Shot by aliens and trampled by cows.",
            "image": "http://localhost:8000/api/kenny_deaths/1/image",
            "killer": {
                "name": "Visitors",
                "url": "http://localhost:8000/api/characters/12",
            },
        },
        "metadata": {
            "total_kenny_deaths_in_database": 105,
        },
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_random_kenny_death_not_found_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return Not Found and close the DB session when no Kenny deaths exist."""
    mock_db_session.query.return_value.order_by.return_value.first.return_value = None

    result = get_random_kenny_death(base_url="http://localhost:8000/")

    assert result["status"] == "Not Found"
    assert "error" in result
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_random_kenny_death_db_error_returns_database_not_available(
    mock_db_session: MagicMock,
) -> None:
    """Return Database Not Available and close session on OperationalError."""
    mock_db_session.query.side_effect = OperationalError(
        "SELECT 1", {}, Exception("down")
    )

    result = get_random_kenny_death(base_url="http://localhost:8000/")

    assert result["status"] == "Database Not Available"
    assert "error" in result
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_random_kenny_death_orders_by_sql_random_function(
    mock_db_session: MagicMock,
) -> None:
    """Order random query using SQLAlchemy func.random() expression."""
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

    get_random_kenny_death(base_url="http://localhost:8000/")

    order_arg = mock_db_session.query.return_value.order_by.call_args.args[0]
    assert isinstance(order_arg, Function)
    assert str(order_arg) == "random()"


@pytest.mark.unit
def test_get_kenny_deaths_list_returns_indexed_deaths_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return indexed Kenny deaths ordered by ID and close the DB session."""
    db_death_1 = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    db_death_2 = SimpleNamespace(
        id=2,
        episode=2,
        episode_ref=SimpleNamespace(id=2, name="Weight Gain 4000"),
        description="Shot into the air and impaled on a flagpole.",
        image="/img/kenny_deaths/2.png",
        killer=None,
    )
    mock_db_session.query.return_value.order_by.return_value.all.return_value = [
        db_death_1,
        db_death_2,
    ]

    result = get_kenny_deaths_list(base_url="http://localhost:8000/")

    assert result == {
        "kenny_deaths": {
            0: {
                "id": 1,
                "episode": {
                    "name": "Cartman Gets an Anal Probe",
                    "url": "http://localhost:8000/api/episodes/1",
                },
                "description": "Shot by aliens and trampled by cows.",
                "image": "http://localhost:8000/api/kenny_deaths/1/image",
                "killer": {
                    "name": "Visitors",
                    "url": "http://localhost:8000/api/characters/12",
                },
            },
            1: {
                "id": 2,
                "episode": {
                    "name": "Weight Gain 4000",
                    "url": "http://localhost:8000/api/episodes/2",
                },
                "description": "Shot into the air and impaled on a flagpole.",
                "image": "http://localhost:8000/api/kenny_deaths/2/image",
                "killer": None,
            },
        }
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_deaths_list_compact_mode(mock_db_session: MagicMock) -> None:
    """Return compact Kenny deaths dictionary when compact=True."""
    db_death_1 = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    mock_db_session.query.return_value.order_by.return_value.all.return_value = [
        db_death_1,
    ]

    result = get_kenny_deaths_list(base_url="http://localhost:8000/", compact=True)

    assert result == {
        "kenny_deaths": {
            0: {
                "description": "Shot by aliens and trampled by cows.",
                "url": "http://localhost:8000/api/kenny_deaths/1",
            }
        }
    }
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_deaths_list_applies_limit(mock_db_session: MagicMock) -> None:
    """Apply SQLAlchemy limit when limit > 0 and close the DB session."""
    db_death_1 = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    mock_query = mock_db_session.query.return_value
    mock_query.order_by.return_value = mock_query
    mock_query.limit.return_value = mock_query
    mock_query.all.return_value = [db_death_1]

    result = get_kenny_deaths_list(base_url="http://localhost:8000/", limit=1)

    mock_query.limit.assert_called_once_with(1)
    assert len(result["kenny_deaths"]) == 1
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_deaths_list_filters_by_episode_killer_and_search(
    mock_db_session: MagicMock,
) -> None:
    """Apply episode_id, killer_id, and search filters to the query."""
    db_death_1 = SimpleNamespace(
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
    mock_query.all.return_value = [db_death_1]

    result = get_kenny_deaths_list(
        base_url="http://localhost:8000/",
        episode_id=1,
        killer_id=12,
        search="aliens",
    )

    assert mock_query.filter.call_count == 3
    compiled_filters = [
        str(call.args[0].compile(compile_kwargs={"literal_binds": True}))
        for call in mock_query.filter.call_args_list
    ]
    assert "kenny_deaths.episode = 1" in compiled_filters[0]
    assert "kenny_deaths.killer = 12" in compiled_filters[1]
    assert "kenny_deaths.description" in compiled_filters[2]
    assert "%aliens%" in compiled_filters[2]
    assert result["kenny_deaths"][0]["id"] == 1
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_deaths_list_empty_returns_not_found_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return Not Found and close the DB session when no Kenny deaths match."""
    mock_db_session.query.return_value.order_by.return_value.all.return_value = []

    result = get_kenny_deaths_list(base_url="http://localhost:8000/")

    assert result["status"] == "Not Found"
    assert "error" in result
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_deaths_list_db_error_returns_database_not_available(
    mock_db_session: MagicMock,
) -> None:
    """Return Database Not Available and close session on OperationalError."""
    mock_db_session.query.side_effect = OperationalError(
        "SELECT 1", {}, Exception("down")
    )

    result = get_kenny_deaths_list(base_url="http://localhost:8000/")

    assert result["status"] == "Database Not Available"
    assert "error" in result
    mock_db_session.close.assert_called_once()


async def _read_streaming_body(response: StreamingResponse) -> bytes:
    """Collect all bytes from a FastAPI StreamingResponse body iterator."""
    return b"".join([chunk async for chunk in response.body_iterator])


@pytest.mark.unit
@pytest.mark.parametrize(
    ("size", "max_width", "max_height"),
    [
        ("original", 1666, 936),
        ("large", 1280, 720),
        ("medium", 960, 540),
        ("small", 640, 480),
    ],
)
def test_get_kenny_death_image_by_id_returns_resized_webp_and_closes_session(
    mock_db_session: MagicMock,
    size: str,
    max_width: int,
    max_height: int,
) -> None:
    """Return a WEBP image resized to the requested tier and close the DB session."""
    db_death = SimpleNamespace(id=2, image="img/kenny_deaths/2.png")
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = db_death
    mock_query.filter_by.return_value.first.return_value = db_death

    response = get_kenny_death_image_by_id(death_id=2, size=size)

    assert response.status_code == 200
    assert response.media_type == "image/webp"
    image_bytes = asyncio.run(_read_streaming_body(response))
    with Image.open(io.BytesIO(image_bytes)) as result_image:
        assert result_image.format == "WEBP"
        assert result_image.width <= max_width
        assert result_image.height <= max_height
        assert result_image.width == max_width or result_image.height == max_height
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_death_image_by_id_not_found_returns_404_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return 404 and close the DB session when the Kenny death ID does not exist."""
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = None
    mock_query.filter_by.return_value.first.return_value = None

    response = get_kenny_death_image_by_id(death_id=999, size="original")

    assert response.status_code == 404
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_death_image_by_id_missing_file_returns_404_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return 404 and close the DB session when the image file is missing on disk."""
    db_death = SimpleNamespace(id=999, image="img/kenny_deaths/does_not_exist.png")
    mock_query = mock_db_session.query.return_value
    mock_query.filter.return_value.first.return_value = db_death
    mock_query.filter_by.return_value.first.return_value = db_death

    response = get_kenny_death_image_by_id(death_id=999, size="original")

    assert response.status_code == 404
    mock_db_session.close.assert_called_once()


@pytest.mark.unit
def test_get_kenny_death_image_by_id_db_error_returns_500_and_closes_session(
    mock_db_session: MagicMock,
) -> None:
    """Return 500 and close the DB session when querying raises OperationalError."""
    mock_db_session.query.side_effect = OperationalError(
        "SELECT 1", {}, Exception("down")
    )

    response = get_kenny_death_image_by_id(death_id=2, size="original")

    assert response.status_code == 500
    mock_db_session.close.assert_called_once()
