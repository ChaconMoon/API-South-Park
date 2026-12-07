# Code Quality & Testing Rules

Strict coding conventions matching `pyproject.toml`'s Ruff configuration and Pytest standards.

---

## 1. Ruff Linting Rules

The project configures Ruff with target `py313` and strict rules:

| Rule Code | Category | Key Guidelines |
| :--- | :--- | :--- |
| **D** | Docstrings | Every public module, class, method, and function must have a docstring. Summary in first line or followed by blank line. |
| **E / W** | Pycodestyle | Standard PEP 8 errors and warnings. Max line length: **90 characters**. |
| **F** | Pyflakes | No unused imports, undefined variables, or duplicated keys. |
| **I** | Isort | Strict import ordering: stdlib -> third-party -> first-party (`src.*`). |
| **S** | Security | Bandit vulnerability scan. No hardcoded credentials, unsafe eval/exec, or unsafe subprocess calls. |
| **B** | Bugbear | Prevent common Python logic bugs (e.g. mutable default arguments). |
| **C90** | Complexity | Keep cyclomatic complexity low. Break large functions into focused helpers. |
| **PERF** | Performance | Idiomatic loops and comprehensions. |
| **T20** | Print | **NEVER use `print()`**. Use return values, exceptions, or logging. |
| **ICN** | Import Naming | Standard import conventions. |
| **UP032** | Upgrades | Use f-strings instead of `%` or `.format()`. |
| **FAST** | FastAPI | Correct FastAPI patterns and status codes. |

Run before any commit:
```bash
poetry run ruff check
poetry run ruff format --check
```

---

## 2. Pytest Standards

- Test files reside in `tests/` and are named `test_*.py`.
- **Database Isolation**: Unit tests that do not run against a live database container MUST mock `get_database_session()` using `unittest.mock.patch` to avoid `ArgumentError: Could not parse SQLAlchemy URL`.
- **Image Tests**: `tests/database_tests/` verifies that database image paths correspond to actual files on disk under `img/`. Keep images optimized and in `.png` or `.jpeg` format.
