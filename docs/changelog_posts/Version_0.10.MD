# Update 0.10 (The L Update) {.blog_entry_title}

Changes in Version 0.10
{.blog_intro}

## New Characters {.blog_title}

Added **54** new characters starting with **L** (IDs `1056` to `1109`), along with their character images:

- Characters from [Lady Gaga (/api/characters/1056)](/api/characters/1056) to [Luke Skywalker (/api/characters/1109)](/api/characters/1109).
- **Note:** [Laughing Baby (/api/characters/1065)](/api/characters/1065) is set to age `2` (matching their in-show appearance rather than their real-life age).

## Bug Fixes {.blog_title}

- Fixed an issue in the index website's Episodes iframe where episode images could be cut off in production before images finished loading (`ResizeObserver` + `16/9` aspect ratio reservation in CSS).

## Technical & Maintenance {.blog_title}

- Resolved all Ruff lint errors across controllers and models.
- Synchronized API version metadata (`0.10.0`) and database record counts in `pyproject.toml`, `src/api.py`, and `docs/Database_Progress.MD`.
