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
        "character": {
            "id": 42,
            "name": 'Leopold "Butters" Stotch',
            "friend_group": 0,
            "family": 34,
            "birthday": "September 11th",
            "age": 9,
            "religion": ["Roman Catholic", "Blaintology (Temporarily)"],
            "images": ["http://localhost:8000/img/characters/show/Butters_Stotch.png"],
            "first_apperance": {
                "name": "Clubhouses",
                "url": "http://localhost:8000/episode/25",
            },
            "alter_egos": {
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
            },
            "famous_guest": False,
        },
        "metadata": {"total_characters_in_database": 277},
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_today_birthday_character"
    ) as databse_response:
        databse_response.return_value = fake_response
        response = client.get("api/todaybirthdays")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_character_object_not_found(client):
    """Test A Not Found Response in Character Endpoint."""
    fake_response = {"message": "No one has their birthday today", "status": "Not Found"}
    with patch(
        "src.controller.characters.characters_endpoints.get_today_birthday_character"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/todaybirthdays")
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
        "src.controller.characters.characters_endpoints.get_today_birthday_character"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/todaybirthdays")
        assert response.status_code == 500
        assert response.json() == fake_response
