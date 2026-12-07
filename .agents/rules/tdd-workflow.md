# TDD & Pair Programming Workflow Rules

Permanent rules for Test Driven Development and Pair Programming sessions in the South Park API repository.

---

## 1. Test-First Discipline

- When working in TDD mode, **never write or modify production code before observing a failing test (RED)** for the target behavior.
- Confirm every RED test fails for the expected reason (assertion or missing behavior), not because of a syntax or import error.
- Keep each cycle small: one test, minimal production code to reach **GREEN**, then **REFACTOR** with `poetry run ruff check`, `poetry run ruff format --check`, and `poetry run pytest`.

---

## 2. Pair Programming Turn Discipline

- Respect the active Pair Programming mode (`Ping-Pong TDD`, `Driver / Navigator`, or `AI-TDD Guided`) defined in `.agents/skills/tdd-pair-programming/SKILL.md`.
- In **Ping-Pong TDD**, stop immediately after completing your half of the turn (either writing the RED test or making the user's RED test GREEN) so the user takes the next turn.
- In **Driver / Navigator**, do not take over the Driver's edits when acting as Navigator unless explicitly asked.

---

## 3. Test Classification & Markers

All tests use strict markers declared in `pyproject.toml`:

| Marker | Scope | Network / Live DB |
| :--- | :--- | :--- |
| `@pytest.mark.unit` | Pure functions, domain models (`src/model/`), helpers, isolated controllers. | No |
| `@pytest.mark.integration` | FastAPI endpoint + controller + model using `client` and `mock_db_session`. | No |
| `@pytest.mark.e2e` | Live asset/DB verification under `tests/database_tests/` (auto-applied by `tests/database_tests/conftest.py`). | Yes |

- The default command `poetry run pytest` runs `-m 'not e2e'` offline.

---

## 4. Assertions & Mocking Boundaries

- **Idiomatic Assertions**: Always use standard `assert` statements in new and migrated tests (`S101` is permitted in `tests/**/*.py` via `pyproject.toml`). Never raise `RequestException` as a substitute for `assert`.
- **DB Boundary Mocking**: Prefer the shared `mock_db_session` fixture from `tests/conftest.py` over patching entire controller functions when testing endpoints.
- **Contract Verification**: Assert both HTTP `status_code` and the JSON response body, and verify database session cleanup (`mock_db_session.close.assert_called_once()`) on success and error paths.
