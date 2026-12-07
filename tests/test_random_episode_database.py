"""
Module written by Carlos Chacón.

This Module define the tests to the responses in random episode endpoint.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_episode_database_correct(client):
    """Test A Correct Response in Random Episode Endpoint."""
    fake_response = {
        "episode": {
            "id": 200,
            "name": "200",
            "episode_numbering": {"season": 14, "episode": 5},
            "realese_date": "2010-04-14",
            "description": "The town of South Park faces a class action lawsuit as every celebrity they've ever ridiculed is out for revenge.",  # noqa: E501
            "episode_in_website": {
                "status": "CENSORED",
                "website_url": "https://www.southparkstudios.com/episodes/uxg9g7/south-park-200-season-14-ep-5",
            },
        },
        "metadata": {"total_episodes_in_database": 324},
    }
    with patch(
        "src.controller.tvshow.tv_show_endpoints.get_random_episode"
    ) as databse_response:
        databse_response.return_value = fake_response
        response = client.get("/api/episodes/random")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_episode_object_not_found(client):
    """Test A Not Found Response in Random Episode Endpoint."""
    fake_response = {"error": "Episode not found", "status": "Not Found"}
    with patch(
        "src.controller.tvshow.tv_show_endpoints.get_random_episode"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/episodes/random")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_random_episode_database_not_available(client):
    """Test A Not Available Response in Random Episode Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.tvshow.tv_show_endpoints.get_random_episode"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/episodes/random")
        assert response.status_code == 500
        assert response.json() == fake_response
