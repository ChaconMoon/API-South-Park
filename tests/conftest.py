"""
Shared Pytest fixtures for South Park API unit and integration tests.

Provides a shared FastAPI TestClient, an isolated database session mock, and
lightweight factories for ORM-like objects so tests stay fast and offline.
"""

from types import SimpleNamespace
from typing import Any, Callable, Iterator
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from src.main import app


@pytest.fixture
def client() -> TestClient:
    """Return a FastAPI TestClient bound to the South Park API app."""
    return TestClient(app)


@pytest.fixture
def mock_db_session() -> Iterator[MagicMock]:
    """Patch ``get_database_session`` and yield an isolated MagicMock session."""
    session = MagicMock()
    with patch(
        "src.controller.database_connection.get_database_session",
        return_value=session,
    ):
        yield session


@pytest.fixture
def make_episode_db() -> Callable[..., SimpleNamespace]:
    """Return a factory that builds a minimal ORM-like Episode object."""

    def _factory(**overrides: Any) -> SimpleNamespace:
        defaults: dict[str, Any] = {
            "id": 1,
            "name": "Cartman Gets an Anal Probe",
            "season": 1,
            "episode": 1,
        }
        defaults.update(overrides)
        return SimpleNamespace(**defaults)

    return _factory


@pytest.fixture
def make_character_db(
    make_episode_db: Callable[..., SimpleNamespace],
) -> Callable[..., SimpleNamespace]:
    """Return a factory that builds a minimal ORM-like Character object."""

    def _factory(**overrides: Any) -> SimpleNamespace:
        defaults: dict[str, Any] = {
            "id": 1,
            "name": "Stan Marsh",
            "family_id": None,
            "family": None,
            "birthday": "October 19th",
            "age": 10,
            "religion": ["Roman Catholic"],
            "debut_episode": 1,
            "debut": make_episode_db(),
            "images": ["/img/characters/show/Stan_Marsh.png"],
            "alteregos": [],
            "groups": [],
            "famous_guest": False,
        }
        defaults.update(overrides)
        return SimpleNamespace(**defaults)

    return _factory
