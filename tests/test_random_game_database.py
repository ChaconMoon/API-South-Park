"""
Module Writter by Carlos Chacón.

This module define the test for the random game endpoint.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_random_game_database_correct(client):
    """Test a correct response in Random Game Endpont."""
    fake_response = {
        "id": 28,
        "name": "South Park Pinball (Re-realese)",
        "developer": "Zen Studios",
        "platforms": ["PC", "PS4", "XOne", "PS5", "XSeries", "Switch"],
        "release_date": "2023-10-12",
        "images": ["http://localhost:8000/img/games/South_Park_pinball_Videogames.avif"],
    }
    with patch(
        "src.controller.games.games_endpoint.get_random_game"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/games/random")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_game_database_not_found(client):
    """Test a not found response in Random Game Endpont."""
    fake_response = {"error": "Game not found", "status": "Not Found"}
    with patch(
        "src.controller.games.games_endpoint.get_random_game"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/games/random")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_game_database_not_available(client):
    """Test a not available response in Random Game Endpont."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.games.games_endpoint.get_random_game"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/games/random")
        assert response.status_code == 500
        assert response.json() == fake_response
