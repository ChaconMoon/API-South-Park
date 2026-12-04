"""
Pytest configuration for end-to-end database and asset tests.

Automatically marks all tests under ``tests/database_tests/`` with ``@pytest.mark.e2e``
so the default TDD test run stays fast and completely offline.
"""

import pytest


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Apply the ``e2e`` marker to every test collected under ``database_tests``."""
    e2e_marker = pytest.mark.e2e
    for item in items:
        if "database_tests" in item.path.parts:
            item.add_marker(e2e_marker)
