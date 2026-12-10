"""Unit tests for the ``KennyDeath`` domain model."""

from types import SimpleNamespace

import pytest

from src.model.kenny_death import KennyDeath


@pytest.mark.unit
def test_kenny_death_to_json_with_killer() -> None:
    """Serialize a KennyDeath record with episode, image, description, and killer."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )

    kenny_death = KennyDeath(db_death, base_url="http://localhost:8000/")

    assert kenny_death.toJSON() == {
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


@pytest.mark.unit
def test_kenny_death_with_metadata() -> None:
    """Wrap KennyDeath payload with metadata when metadata=True."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    kenny_death = KennyDeath(db_death, base_url="http://localhost:8000/")

    assert kenny_death.toJSON(metadata=True, total_results=105) == {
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


@pytest.mark.unit
def test_kenny_death_without_killer() -> None:
    """Wrap KennyDeath payload with metadata when no killer."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=None,
    )
    kenny_death = KennyDeath(db_death, base_url="http://localhost:8000/")

    assert kenny_death.toJSON(metadata=False) == {
        "id": 1,
        "episode": {
            "name": "Cartman Gets an Anal Probe",
            "url": "http://localhost:8000/api/episodes/1",
        },
        "description": "Shot by aliens and trampled by cows.",
        "image": "http://localhost:8000/api/kenny_deaths/1/image",
        "killer": None,
    }


@pytest.mark.unit
def test_kenny_death_compact() -> None:
    """Wrap KennyDeath Compacted Response."""
    db_death = SimpleNamespace(
        id=1,
        episode=1,
        episode_ref=SimpleNamespace(id=1, name="Cartman Gets an Anal Probe"),
        description="Shot by aliens and trampled by cows.",
        image="/img/kenny_deaths/1.jpg",
        killer=12,
        killer_ref=SimpleNamespace(id=12, name="Visitors"),
    )
    kenny_death = KennyDeath(db_death, base_url="http://localhost:8000/")

    assert kenny_death.toJSON(compact=True) == {
        "description": "Shot by aliens and trampled by cows.",
        "url": "http://localhost:8000/api/kenny_deaths/1",
    }
