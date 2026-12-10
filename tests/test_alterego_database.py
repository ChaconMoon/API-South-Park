"""
Module written by Carlos Chacón.

This Module define the tests to the responses in alter ego databse.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_alterego_database_correct(client):
    """Test A Correct Response in Alter Ego Endpoint."""
    fake_response = {
        "alterego": {
            "id": 1,
            "original_character": 'Kenneth "Kenny" McCormick',
            "name": "Mysterion",
            "images": [
                "http://localhost:8000/img/alteregos/phone_destroyer/Mysterion_PhoneDestroyer.png",
                "http://localhost:8000/img/alteregos/show/Mysterion.png",
            ],
        },
        "metadata": {"total_alteregos_of_this_character_in_database": 5},
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_alter_ego_by_character_and_id"
    ) as databse_response:
        databse_response.return_value = fake_response
        response = client.get("/api/characters/1/alteregos/1")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_alterego_object_not_found(client):
    """Test A Not Found Response in Alter Ego Endpoint."""
    fake_response = {"error": "Alter Ego not found", "status": "Not Found"}
    with patch(
        "src.controller.characters.characters_endpoints.get_alter_ego_by_character_and_id"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/characters/1/alteregos/1")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_alterego_database_not_available(client):
    """Test A Not Available Response in Alter Ego Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_alter_ego_by_character_and_id"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/characters/1/alteregos/1")
        assert response.status_code == 500
        assert response.json() == fake_response


@pytest.mark.integration
def test_all_alteregos_database_correct(client):
    """Test a correct response in complete Response in Alter Ego Endpoint."""
    fake_response = {
        "0": {
            "name": "Astronaut Butters",
            "url": "http://localhost:8000/character/42/alteregos/1",
        },
        "1": {
            "name": "Deckhand Butters",
            "url": "http://localhost:8000/character/42/alteregos/2",
        },
        "2": {
            "name": "Choirboy Butters",
            "url": "http://localhost:8000/character/42/alteregos/3",
        },
        "3": {
            "name": "Paladin Butters",
            "url": "http://localhost:8000/character/42/alteregos/4",
        },
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_all_alteregos_of_a_character"
    ) as databse_response:
        databse_response.return_value = fake_response
        response = client.get("/api/characters/42/alteregos")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_all_alteregos_object_not_found(client):
    """Test a not found response in complete Response in Alter Ego Endpoint."""
    fake_response = {"error": "Alter Egos not found", "status": "Not Found"}
    with patch(
        "src.controller.characters.characters_endpoints.get_all_alteregos_of_a_character"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/characters/42/alteregos")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_all_alteregos_database_not_available(client):
    """Test a not available response in complete Response in Alter Ego Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_all_alteregos_of_a_character"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/characters/42/alteregos")
        assert response.status_code == 500
        assert response.json() == fake_response
