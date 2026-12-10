"""
Module written by Carlos Chacón.

This Module define the tests to the responses in alter ego databse.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_random_alterego_database_correct(client):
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
        "src.controller.characters.characters_endpoints.get_random_alterego"
    ) as databse_response:
        databse_response.return_value = fake_response
        response = client.get("/api/alteregos/random")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_alterego_object_not_found(client):
    """Test A Not Found Response in Alter Ego Endpoint."""
    fake_response = {"error": "Alter Ego not found", "status": "Not Found"}
    with patch(
        "src.controller.characters.characters_endpoints.get_random_alterego"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/alteregos/random")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_alterego_database_not_available(client):
    """Test A Not Available Response in Alter Ego Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_random_alterego"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/alteregos/random")
        assert response.status_code == 500
        assert response.json() == fake_response
