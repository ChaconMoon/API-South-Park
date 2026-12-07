"""
Module written by Carlos Chacón.

This Module define the tests to the responses in character databse.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_character_database_correct(client):
    """Test A Correct Response in Character Endpoint."""
    fake_response = {
        "characters_with_alterego": [
            {
                "name": 'Kenneth "Kenny" McCormick',
                "url": "http://localhost:8000/api/characters/1",
            }
        ]
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_all_characters_with_alterego"
    ) as databse_response:
        databse_response.return_value = fake_response
        response = client.get("api/characterswithalterego")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_character_object_not_found(client):
    """Test A Not Found Response in Character Endpoint."""
    fake_response = {
        "error": "Query error. No Alteregos in database",
        "status": "Not Found",
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_all_characters_with_alterego"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/characterswithalterego")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_character_database_not_available(client):
    """Test A Not Available Response in Character Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_all_characters_with_alterego"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/characterswithalterego")
        assert response.status_code == 500
        assert response.json() == fake_response
