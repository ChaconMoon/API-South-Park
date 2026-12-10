# South Park API — Antigravity Workspace Guidelines

This repository contains the **South Park API**, a RESTful API built with **FastAPI**, **SQLAlchemy 2.0**, and **PostgreSQL** that serves comprehensive data regarding characters, alter egos, episodes, Paramount+ specials, music albums, songs, videogames, and Chinpokomon from the South Park universe.

The project is deployed on **Railway** in production, uses **Docker** for local development, and manages dependencies with **Poetry**.

---

## 1. Architectural Layers & Separation of Concerns

Every component in this project belongs to a distinct architectural layer:

```
FastAPI Request
      │
      ▼
Endpoints Layer (src/controller/<domain>/*_endpoints.py)
      │
      ▼
Controller / Business Logic (src/controller/<domain>/*_controller.py)
      │
      ▼
Database Session & Connection (src/controller/database_connection.py)
      │
      ▼
SQLAlchemy ORM Models (src/model/ORM/*_db.py)
      │
      ▼
Domain / API Response Models (src/model/*.py)
      │
      ▼
FastAPI JSON Response
```

- **Endpoints (`src/controller/*_endpoints.py`)**: Handle HTTP routing, status codes, OpenAPI documentation tags, query parameters, and delegate execution to controllers. Do not write raw SQL or complex business queries directly inside endpoints.
- **Controllers (`src/controller/*_controller.py`)**: Execute queries using database sessions (`get_database_session()`), apply business rules, filter data, and convert ORM models to API domain models. Always close or manage sessions cleanly.
- **ORM Models (`src/model/ORM/*_db.py`)**: Inherit from `Base` (`src/controller/database_base.py`). Define tables, columns, indexes, and relationships.
- **API Models (`src/model/*.py`)**: Define serialization models (often inheriting from `ApiObject`). Provide JSON serialization and typed attributes.
- **Static Assets & Web Views**: Static images are stored in `img/` and served at `/img`. DevBlog posts are stored in `website/posts/` in Markdown (both English `*_EN.MD` and Spanish `*_ES.MD`).

---

## 2. Coding & Quality Standards (Ruff & Python 3.13)

The project enforces strict code style configured in `pyproject.toml` with target version **Python 3.13**:

- **Line Length**: Max **90 characters** (`line-length = 90`). Never write lines exceeding 90 characters.
- **Docstrings (D rules)**: Every public module, class, and function must have a clear docstring.
  - Multi-line docstrings must have the summary line followed by a blank line (D212 is ignored, D203 is ignored).
  - Include parameter types and return descriptions when applicable.
- **No Print Statements (T20 rule)**: Never use `print()` in production code. Return values, raise exceptions, or use structured logging.
- **Import Ordering (I rule)**: Use standard library imports first, third-party imports second, and local `src` imports third. Always group cleanly.
- **Security (S rule)**: Avoid unsafe queries, hardcoded secrets, or unvalidated file inputs.
- **FastAPI Conventions (FAST rule)**: Use appropriate dependency injection, HTTP status codes, and response schemas.

Run linter checks before committing:
```bash
poetry run ruff check
poetry run ruff format --check
```

---

## 3. Database & Railway Deployment Conventions

The application runs in two primary environments:

### Local Development (Docker)
- PostgreSQL runs via `docker-compose.yml` (`db:5432`).
- Default credentials: User `southpark`, Password `tegridyfarms`, DB `southpark_api`.
- Seeding and initial schema are defined in `init.sql`.

### Production (Railway Cloud)
- Deployed on **Railway** container infrastructure.
- Uses Railway managed PostgreSQL accessed via the `SOUTHPARK_DATABASE_URL` environment variable.
- Connection strings must specify SSL mode (`sslmode=require`) in cloud environments.
- **Safety First**: Never run destructive SQL (`DROP TABLE`, `TRUNCATE`, unverified `ALTER`) on Railway without taking an automated backup first using the `database-backup-manager` agent or `database-backup-sync` skill.

---

## 4. Error Handling & Standard Responses

All REST endpoints must adhere to standard JSON error patterns:
- When an entity is not found:
  ```json
  {
    "error": "Character with ID 999 not found.",
    "status": "Not Found"
  }
  ```
- Use `JSONResponse(status_code=404, content=...)` or the central `custom_404_handler` in `src/controller/handlers/not_found_handler.py`.
- Custom 404 image route is mounted for web pages.

---

## 5. Testing & Verification

- Tests reside in `tests/` and run offline by default via `poetry run pytest` (`addopts = "-m 'not e2e' --strict-markers -ra"` in `pyproject.toml`).
- Pytest uses three strict markers:
  - `unit`: fast isolated tests in `tests/unit/` (helpers, domain models, controllers).
  - `integration`: FastAPI endpoint + controller tests using `client` and `mock_db_session` from `tests/conftest.py`.
  - `e2e`: live server/database verification under `tests/database_tests/` (auto-marked by `tests/database_tests/conftest.py` and run explicitly with `poetry run pytest -m e2e`).
- Use standard `assert` statements in tests (`S101` is exempted for `tests/**/*.py` in `pyproject.toml`) and prefer mocking the DB session boundary (`mock_db_session`) over patching entire controller functions.
- Follow `.agents/rules/tdd-workflow.md` during TDD and Pair Programming sessions.

---

## 6. Git Commit Standards (AI-Readable History)

Every commit created in this repository must follow `.agents/rules/git-commits.md`:
- Write commit messages in **English** using Conventional Commits (`<type>(<Scope>): <imperative summary>`).
- **Never create title-only commits.** Always include a structured body separated by a blank line with three required sections:
  - `Changes:` — exact files, components, data/schema updates, or behavioral changes in the commit.
  - `Verification:` — exact checks/tests executed and their observed results (or explicit `Not run` reason for docs-only commits).
  - `State / Next:` — current state of the feature/branch/process and any pending follow-ups so another AI reading `git log` knows exactly where work stands.
- Keep descriptions factual and precise; never report unexecuted checks as passed.

---

## 7. Antigravity Agents & Skills Available

When pair programming in this repo, use the specialized agents, rules, and skills:
- **Agents**:
  - `railway-manager`: Manage Railway deployments, logs, env vars, and cloud DB updates.
  - `database-backup-manager`: Manage local Docker DB, update `init.sql`, and generate timestamped backups.
  - `api-engineer`: Build FastAPI routers, controllers, and domain models.
  - `qa-tester`: Support TDD/Pair Programming, write Pytest suites, mock DB sessions, and enforce Ruff linting rules.
- **Skills**:
  - `tdd-pair-programming`: Run Red-Green-Refactor TDD and Pair Programming sessions (Ping-Pong, Driver/Navigator, AI-TDD Guided).
  - `railway-ops`: Step-by-step procedures and scripts for Railway operations.
  - `database-backup-sync`: Automated backup and restore runbooks.
  - `southpark-endpoint-scaffold`: Test-First scaffolding guide for new South Park entities.
  - `southpark-quality-check`: Complete Ruff lint + Pytest test verification pipeline.
- **Rules**:
  - `.agents/rules/tdd-workflow.md`: Test-First discipline, turn respect, markers, assertions, and DB mocking boundaries.
  - `.agents/rules/git-commits.md`: Mandatory English Conventional Commits with structured `Changes:`, `Verification:`, and `State / Next:` descriptions for AI-readable repository history.
