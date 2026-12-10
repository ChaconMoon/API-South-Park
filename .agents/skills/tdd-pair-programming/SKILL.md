---
name: tdd-pair-programming
description: >-
  Run Test Driven Development (TDD) and Pair Programming sessions in the South Park API:
  session kickoff, Test List design, strict Red-Green-Refactor micro-cycles,
  offline DB mocking boundaries, and atomic commits.
---

# TDD & Pair Programming Workflow — South Park API

Structured runbook for building features, fixing bugs, and migrating tests using **TDD (Red → Green → Refactor)** in **Pair Programming** between the developer and Antigravity.

---

## 1. Session Kickoff

Before writing any test or production code:

1. **Choose the Pair Programming mode** (can be switched at any time):
   - **Ping-Pong TDD** *(Recommended)*: One partner writes a single failing test (**RED**); the other writes the minimal implementation to pass it (**GREEN**) and refactors together before alternating turns.
   - **Driver / Navigator**: One partner writes code (**Driver**) while the other guides architecture, edge cases, contract checks, and Ruff compliance (**Navigator**).
   - **AI-TDD Guided**: Agree on the Test List together, then the agent executes each micro-cycle **RED → GREEN → REFACTOR** one step at a time, pausing for user confirmation.

2. **Agree on a Test List**:
   List the behaviors to test from simplest to most complex before starting:
   - Happy path (e.g., `200 OK` with expected JSON shape).
   - Optional parameters / flags (e.g., `metadata=true`, `limit`, `search`).
   - Edge cases (empty results, boundary values, malformed input).
   - Error contracts (`404 Not Found`, `500 Database Not Available`).
   - Resource cleanup (`session.close()` called even on error).

---

## 2. Micro-Cycle Rules (RED → GREEN → REFACTOR)

1. **RED — Write one failing test**:
   - Mark unit tests with `@pytest.mark.unit` and endpoint+controller tests with `@pytest.mark.integration`.
   - Run only the targeted test:
     ```bash
     poetry run pytest tests/unit/test_<module>.py -k <test_name>
     ```
   - Confirm it fails **for the expected assertion or missing behavior** (not due to syntax or import errors).
2. **GREEN — Minimal implementation**:
   - Write the simplest production code that makes the failing test pass without breaking existing tests.
   - Re-run the targeted test and verify it passes.
3. **REFACTOR — Clean and verify**:
   - Remove duplication, tighten naming/types, and ensure docstrings follow Ruff `D` rules and `line-length = 90`.
   - Run quality checks and the fast offline suite:
     ```bash
     poetry run ruff check
     poetry run ruff format --check
     poetry run pytest
     ```
4. Repeat with the next item on the Test List.

---

## 3. South Park API TDD Patterns

- **Reuse shared fixtures in `tests/conftest.py`**:
  - `client`: shared `TestClient(app)`.
  - `mock_db_session`: patches `src.controller.database_connection.get_database_session` and yields an isolated `MagicMock` session.
  - `make_episode_db`, `make_character_db`: lightweight factories for ORM-like objects.
- **Mock at the DB boundary, not the controller**:
  When testing endpoints, prefer `client` + `mock_db_session` over patching controller functions. Testing endpoint + controller together catches contract mismatches (such as unexpected `"status"` strings turning `404` into `200`).
- **Use idiomatic `assert` statements**:
  `tests/**/*.py` is exempt from Ruff rule `S101` in `pyproject.toml`. Assert `response.status_code`, exact JSON fields, and `mock_db_session.close.assert_called_once()`.
- **Keep imports 100% offline**:
  Never trigger database reflection or connections at import time (use declarative definitions such as `src/model/ORM/characters_group_table.py`).

---

## 4. Quick Commands Reference

```bash
# Fast offline TDD loop (automatically excludes @pytest.mark.e2e)
poetry run pytest

# Isolated unit tests only
poetry run pytest -m unit

# Endpoint + controller integration tests (with mocked DB session)
poetry run pytest -m integration

# Live end-to-end tests in tests/database_tests/ (requires running API + DB)
poetry run pytest -m e2e

# Linting and formatting
poetry run ruff check
poetry run ruff format --check
```

---

## 5. Session Checklist & Commit Discipline

- [ ] Mode chosen and Test List agreed upon.
- [ ] Every behavior started with a verified **RED** test.
- [ ] Minimal **GREEN** implementation verified.
- [ ] **REFACTOR** passed `ruff check`, `ruff format --check`, and `poetry run pytest`.
- [ ] Small, atomic commits after each completed block following `.agents/rules/git-commits.md` (English Conventional Commits subject + structured `Changes:`, `Verification:`, and `State / Next:` body reflecting completed and remaining Test List items).
