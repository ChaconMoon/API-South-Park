---
name: southpark-quality-check
description: >-
  Run the automated code quality pipeline for the South Park API: Ruff linting,
  formatting checks, Pytest execution, and asset verification.
---

# South Park API Quality & Verification Pipeline

Runbook for running static analysis, format verification, and unit tests.

---

## 1. Ruff Linting Check

Run the Ruff linter against `src/` and `tests/`:

```bash
poetry run ruff check
```

To automatically fix safe errors (such as unused imports or missing trailing commas):
```bash
poetry run ruff check --fix
```

---

## 2. Formatting Check

Check formatting against project standards (max line-length 90, 4-space indentation):

```bash
poetry run ruff format --check
```

To format all files:
```bash
poetry run ruff format
```

---

## 3. Pytest Execution

Run the full test suite:

```bash
poetry run pytest
```

Run specific test files:
```bash
poetry run pytest tests/test_character_database.py
```

---

## 4. Pre-commit Verification

Run pre-commit hooks manually across all files before pushing to remote/Railway:

```bash
poetry run pre-commit run --all-files
```
