---
name: southpark-wiki-curation
description: >-
  Scrape and curate South Park Wiki (southpark.wiki.gg) character, family, and
  image data into init.sql and the local Docker PostgreSQL database. Use when
  adding characters by letter, updating episodes/characters from the wiki, or
  creating family records.
---

# South Park Wiki Curation & Scraping

Standard operating procedure for extracting character, family, and image data
from `southpark.wiki.gg` and synchronizing `init.sql` and local Docker PostgreSQL.

## 1. Filtering Rules (Who Gets Added)

- **Exclude Groups:** Never insert `{{Group}}` pages (organizations, teams, crews)
  into `public.characters`.
- **Require TV Episode Debut:** `public.characters.debut_episode` is `NOT NULL`
  with a foreign key to `public.episodes(id)`. Skip characters that only appeared
  in movies or Paramount+ specials and note them in the release summary.
- **Check Existing Records:** Cross-reference `init.sql` before assigning new IDs
  to avoid duplicates.

## 2. Field Mapping & Data Conventions

- **Disambiguation:** When multiple characters share the same name, append the
  disambiguating episode in parentheses, e.g. `Leslie ("Prehistoric Ice Man")`.
- **`famous_guest`:** Set to `true` (`t`) for:
  - Real-life celebrities, historical figures, and guest appearances.
  - Famous pop-culture fictional characters (e.g., `Lois Griffin`, `Lucy van Pelt`,
    `Luke Skywalker`, `Kylo Ren`).
- **`age`:** If a character has both an in-show age (e.g., `2 in South Park`) and
  a real-world `{{age|...}}` template, prefer the in-show age (e.g., `Laughing Baby` = `2`).
- **Image Filenames:** Store under `img/characters/show/` using ASCII filenames
  with underscores. Transliterate accented characters to their unaccented ASCII
  equivalents (e.g., `á` -> `a` in `Luiz_Inacio_Lula_da_Silva.png`) instead of
  omitting characters.

## 3. Families & Pending Relatives

- Check if a character's family already exists in `public.families` before
  creating a new one.
- If a character has known relatives (spouse, parents, siblings) who are not yet
  in `init.sql` because they belong to a future alphabetical update:
  1. Create the family in `public.families` (e.g., `The Cotners`, `The Paxtons`)
     with image path `img/families/<Family_Name>.png`.
  2. Link the current character's `family_id` to it.
  3. Add a reminder note in `docs/changelog_posts/Version_<X>.MD` and comment on
     the corresponding GitHub letter issue (e.g., `#28` for `M`) so the pending
     relative is linked when added.

## 4. Sync & Verification

1. Update `characters_id_seq` (and `families_id_seq` if applicable) in `init.sql`.
2. Apply changes to the running Docker PostgreSQL container (`api-south-park-db-1`).
3. Update record counts in `src/api.py`, `docs/Database_Progress.MD`, and
   `docs/changelog_posts/Version_<X>.MD`.
4. Verify live endpoints (`/api/characters/<id>`, `/api/families/<id>`),
   `poetry run ruff check`, and `poetry run pytest -q`.
