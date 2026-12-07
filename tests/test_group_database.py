"""
Module written by Carlos Chacón.

This Module define the tests to the responses in group databse.
"""

import logging
from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_group_database_correct(client):
    """Test A Correct Response in Group Endpoint."""
    fake_response = {
        "group": {
            "id": 1,
            "name": "The Boys",
            "image": "http://localhost:8000/img/groups/The_Boys.png",
            "known_members": [
                {
                    "name": 'Kenneth "Kenny" McCormick',
                    "url": "http://localhost:8000/api/characters/1",
                },
                {
                    "name": "Eric Theodore Cartman",
                    "url": "http://localhost:8000/api/characters/2",
                },
                {
                    "name": "Kyle Broflovski",
                    "url": "http://localhost:8000/api/characters/3",
                },
                {
                    "name": 'Stanley "Stan" Marsh',
                    "url": "http://localhost:8000/api/characters/4",
                },
            ],
        },
        "metadata": {"total_groups_in_database": 96},
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_group_by_id"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/groups/1")
        logging.info(response)
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_group_object_not_found(client):
    """Test A Not Found Response in Group Endpoint."""
    fake_response = {"error": "Group not found", "status": "Not Found"}
    with patch(
        "src.controller.characters.characters_endpoints.get_group_by_id"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/groups/1")
        logging.info(response)
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_group_database_not_available(client):
    """Test A Not Available Response in Group Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_group_by_id"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/groups/1")
        logging.info(response.content)
        assert response.status_code == 500
        assert response.json() == fake_response
