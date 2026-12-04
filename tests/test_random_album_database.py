"""
Module written by Carlos Chacón.

This Module define the tests to the responses in album databse.
"""

import logging
from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_random_album_database_correct(client):
    """Test A Correct Response in Random Album Endpoint."""
    fake_response = {
        "album": {
            "id": 1,
            "name": "Album Name",
            "release_date": "1998-12-08",
            "album_cover": "http://localhost/image.jpg",
            "songs": {"1": {"name": "song name", "url": "http://localhost/song/1"}},
        },
        "metadata": {"total_albums_in_database": 6},
    }
    with patch(
        "src.controller.music.music_endpoints.get_random_album"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/albums/random")
        logging.info(response)
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_album_object_not_found(client):
    """Test A Not Found Response in Random Album Endpoint."""
    fake_response = {"error": "Album not found", "status": "Not Found"}
    with patch(
        "src.controller.music.music_endpoints.get_random_album"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/albums/random")
        logging.info(response)
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_album_database_not_available(client):
    """Test A Not Available Response in Random Album Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.music.music_endpoints.get_random_album"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/albums/random")
        logging.info(response.content)
        assert response.status_code == 500
        assert response.json() == fake_response
