# Update 0.10 (The L Update) {.blog_entry_title}

Changes in Version 0.10
{.blog_intro}

## New Characters {.blog_title}

Added **55** new characters (IDs `1056` to `1110`: 54 starting with **L** plus [Airport Girl ("Mysterion Rises") (/api/characters/1110)](/api/characters/1110)) and **6** new families ([The Meyers (/api/families/93)](/api/families/93), [The Cotners (/api/families/94)](/api/families/94), [The Triscottis (/api/families/95)](/api/families/95), [The Griffins (/api/families/96)](/api/families/96), [The Paxtons (/api/families/97)](/api/families/97), and [Skywalker-Solo Family (/api/families/98)](/api/families/98)), along with their character images:

- Characters from [Lady Gaga (/api/characters/1056)](/api/characters/1056) to [Luke Skywalker (/api/characters/1109)](/api/characters/1109), plus [Airport Girl ("Mysterion Rises") (/api/characters/1110)](/api/characters/1110).
- **Note:** [Laughing Baby (/api/characters/1065)](/api/characters/1065) is set to age `2` (matching their in-show appearance rather than their real-life age).
- **Note:** [The Cotners (/api/families/94)](/api/families/94) currently includes [Linda Cotner (/api/characters/1089)](/api/characters/1089); **Mark Cotner** will be linked to this family in the upcoming **M Update**.
- **Note:** [The Triscottis (/api/families/95)](/api/families/95) currently includes [Linda Triscotti (/api/characters/1090)](/api/characters/1090); **Mr. and Mrs. Triscotti** will be linked to this family in the upcoming **M Update**.
- **Note:** [The Paxtons (/api/families/97)](/api/families/97) currently includes [Lola Paxton (/api/characters/1100)](/api/characters/1100); **Mrs. Paxton** will be linked to this family in the upcoming **M Update**.
- **Note:** [Skywalker-Solo Family (/api/families/98)](/api/families/98) currently uses `img/families/No_Family_Placeholder.png` as a temporary placeholder image because **Kylo Ren** and **Luke Skywalker** do not appear together in the show.

## Bug Fixes {.blog_title}

- Fixed an issue in the index website's Episodes iframe where episode images could be cut off in production before images finished loading (`ResizeObserver` + `16/9` aspect ratio reservation in CSS).

## Technical & Maintenance {.blog_title}

- Resolved all Ruff lint errors across controllers and models.
- Synchronized API version metadata (`0.10.0`) and database record counts in `pyproject.toml`, `src/api.py`, and `docs/Database_Progress.MD`.
