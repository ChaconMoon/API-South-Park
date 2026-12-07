"""
Module written by Carlos Chacón.

This Module define the tests to the responses in special databse.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_specials_database_correct(client):
    """Test A Correct Response in Random Special Endpoint."""
    fake_response = {
        "special": {
            "id": 1,
            "title": "Special Name",
            "realease": "1999-01-01",
            "description": "Lorem Ipsum",
            "link": "https://www.paramountplus.com/movies/video/Ga_vaU8r4h3Ax7aJnrCWG9EV8h0uugvO/",
        },
        "metadata": {"total_songs_in_datbase": 7},
    }
    with patch(
        "src.controller.tvshow.tv_show_endpoints.get_random_special"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/specials/random")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_specials_object_not_found(client):
    """Test A Not Found Response in Random Special Endpoint."""
    fake_response = {"error": "Special not found", "status": "Not Found"}
    with patch(
        "src.controller.tvshow.tv_show_endpoints.get_random_special"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/specials/random")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_specials_database_not_available(client):
    """Test A Not Available Response in Random Special Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.tvshow.tv_show_endpoints.get_random_special"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/specials/random")
        assert response.status_code == 500
        assert response.json() == fake_response
