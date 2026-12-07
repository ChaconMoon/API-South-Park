"""
Module written by Carlos Chacón.

This Module define the tests to the responses in chinpokomon databse.
"""

from unittest.mock import patch

import pytest


@pytest.mark.integration
def test_chinopokon_database_correct(client):
    """Test a correct Response on Chinpokomon Endpoint."""
    fake_response = {
        "id": 30,
        "name": "Velocirapstar",
        "image": "http://localhost:8000/img/chinpokomon/Velocirapstar.png",
    }
    with patch(
        "src.controller.chinpokomon.chinpokomon_endpoints.get_chinpokomon_by_id"
    ) as databse_response:
        databse_response.return_value = fake_response
        response = client.get("/api/chinpokomons/1")
        assert response.status_code == 200
        assert response.json() == fake_response


@pytest.mark.integration
def test_chinpokomon_object_not_found(client):
    """Test a not found Response on Chinpokomon Endpoint."""
    fake_response = {"error": "Chinpokomon not found", "status": "Not Found"}
    with patch(
        "src.controller.chinpokomon.chinpokomon_endpoints.get_chinpokomon_by_id"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/chinpokomons/1")
        assert response.status_code == 404
        assert response.json() == fake_response


@pytest.mark.integration
def test_chinpokomon_database_not_available(client):
    """Test a not available Response on Chinpokomon Endpoint."""
    fake_response = {
        "error": "Database not available",
        "status": "Database Not Available",
    }
    with patch(
        "src.controller.chinpokomon.chinpokomon_endpoints.get_chinpokomon_by_id"
    ) as database_response:
        database_response.return_value = fake_response
        response = client.get("/api/chinpokomons/1")
        assert response.status_code == 500
        assert response.json() == fake_response
