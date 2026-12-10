"""
Module written by Carlos Chacón.

This Module define the tests to the responses in family databse.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_family_database_correct(client):
    """Test A Correct Response in Random Family Endpoint."""
    fake_response = {
        "family": {
            "id": 1,
            "name": "The Family",
            "images": ["http://localhost"],
            "members": {
                "0": {
                    "name": "Person",
                    "url": "http://localhost",
                }
            },
        },
        "metadata": {"total_families_in_database": 54},
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_random_family"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/families/random")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_family_object_not_found(client):
    """Test A Not Found Response in Random Family Endpoint."""
    fake_response = {"error": "Family not found", "status": "Not Found"}
    with patch(
        "src.controller.characters.characters_endpoints.get_random_family"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/families/random")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_family_database_not_available(client):
    """Test A Not Available Response in Random Family Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.characters.characters_endpoints.get_random_family"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("api/families/random")
        assert response.status_code == 500
        assert response.json() == fake_response
