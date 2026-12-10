# API Architecture & Endpoint Standards

Standards for developing, structuring, and maintaining FastAPI endpoints and controllers in the South Park API.

---

## 1. Directory & Routing Architecture

Endpoints are grouped modularly under `src/controller/<domain>/`:
- `characters/`: Character, alter ego, family, group endpoints.
- `chinpokomon/`: Chinpokomon endpoints.
- `games/`: Video game endpoints.
- `music/`: Album and song endpoints.
- `tvshow/`: Episode and special endpoints.
- `others/`: Fortnite, easter egg, and miscellaneous endpoints.
- `structure/`: Health checks, blog, and website views.

### File Separation
- **`*_endpoints.py`**: Declares the `APIRouter()`, endpoint paths, HTTP verbs, status codes, summary/description, and tags. Calls controller functions to get data and handles HTTP response wrapping.
- **`*_controller.py`**: Pure Python / SQLAlchemy business logic. Receives query parameters, executes queries using `get_database_session()`, handles data transformation, and returns domain model objects or lists.

---

## 2. Router Registration in `src/api.py`

When adding a new router:
1. Define the router in `src/controller/<domain>/<name>_endpoints.py`.
2. Import the router module in `src/api.py`.
3. Add any new category tags to `api_tags` in `src/api.py`.
4. Register the router with `app.include_router(...)`.

---

## 3. Response Conventions

- **Success**: Return typed Pydantic / ApiObject models or lists of models.
- **Not Found (404)**: Return uniform JSON:
  ```python
  from fastapi.responses import JSONResponse

  return JSONResponse(
      status_code=404,
      content={"error": f"{Entity} with ID {id} not found.", "status": "Not Found"},
  )
  ```
- **Path Parameters**: Use typed integers for IDs (e.g. `character_id: int`) or validated string slugs.
- **OpenAPI Documentation**: Include docstrings and descriptive tags on all endpoint functions so `/api/docs` and `/api/redoc` render clear documentation.
