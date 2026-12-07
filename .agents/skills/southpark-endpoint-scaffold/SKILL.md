---
name: southpark-endpoint-scaffold
description: >-
  Test-first (TDD) standard operating procedure to add or extend a South Park API
  resource: Test List, SQL schema, declarative ORM model, domain model,
  controller, endpoint router, and integration tests.
---

# South Park API Endpoint Scaffold Guide (TDD / Test-First)

This skill provides step-by-step Test-First instructions for adding or extending resources in the South Park API following repository architecture, TDD workflow rules, and Ruff quality standards.

---

## Step 1: Define REST Contract & Test List

Before creating files or writing production code:
1. Agree on route paths, query parameters, `200 OK` JSON shape, `404 Not Found` error contract, and `500 Database Not Available` handling.
2. Write down the **Test List** covering:
   - Domain model mapping and `toJSON()` (standard, `metadata=True`, `compacted=True`).
   - Controller queries (found, not found, optional filters/limits, `OperationalError`, `session.close()`).
   - FastAPI endpoint responses (`200`, `404`, `500`, query param validation).

---

## Step 2: Database Schema & Declarative ORM Model

1. Check `init.sql` to verify if the table already exists. If creating a new table or adding columns, update `init.sql` with proper types, primary keys, and foreign keys.
2. Create the ORM model in `src/model/ORM/<entity>_db.py`:
   - Inherit from `Base` (`from src.controller.database_base import Base`).
   - Specify `__tablename__ = "<table_name>"` and declarative `Column(...)` / `relationship(...)` definitions.
   - **Never** use `autoload_with` or open database connections at import time (follow `src/model/ORM/characters_group_table.py` for association tables).
   - Export the model in `src/model/ORM/__init__.py`.

---

## Step 3: Domain API Model (TDD `@pytest.mark.unit`)

1. **RED**: Create `tests/unit/test_<entity>_model.py` marked with `@pytest.mark.unit` using factories or `SimpleNamespace` inputs to test `src/model/<entity>.py` initialization and `toJSON()`. Run `poetry run pytest tests/unit/test_<entity>_model.py` and confirm it fails.
2. **GREEN**: Implement `src/model/<entity>.py` inheriting from `ApiObject` (and `BaseModel` if applicable) with typed attributes and docstrings fulfilling Ruff `D` rules.
3. **REFACTOR**: Clean up and verify tests pass.

---

## Step 4: Controller Logic (TDD with `mock_db_session`)

1. **RED**: Add `@pytest.mark.unit` tests in `tests/unit/test_<entity>_controller.py` using `mock_db_session` from `tests/conftest.py` for found, not found, DB `OperationalError`, and `mock_db_session.close.assert_called_once()`.
2. **GREEN**: Implement `src/controller/<domain>/<entity>_controller.py`:
   - Call `database_connection.get_database_session()`.
   - Wrap queries in `try / except / finally` so `session.close()` always runs.
   - Return standardized `"status": "Not Found"` / `"status": "Database Not Available"` dicts on error.
3. **REFACTOR**: Keep functions focused and verify tests stay green.

---

## Step 5: FastAPI Endpoints & Router Registration (TDD `@pytest.mark.integration`)

1. **RED**: Add `@pytest.mark.integration` tests in `tests/test_<entity>_database.py` using `client` and `mock_db_session` from `tests/conftest.py` (prefer mocking the DB boundary over patching the controller) and `assert` statements for `status_code` and JSON payload.
2. **GREEN**:
   - Create `src/controller/<domain>/<entity>_endpoints.py` with `router = APIRouter()`, routes, OpenAPI docstrings/tags, and standard `404` / `500` handling.
   - Import and include the router in `src/api.py` (adding any new tag to `api_tags`).
3. **REFACTOR**: Verify endpoint + controller integration tests pass cleanly.

---

## Step 6: Final Quality Verification

Run the full quality pipeline before committing:

```bash
poetry run ruff check
poetry run ruff format --check
poetry run pytest
```
