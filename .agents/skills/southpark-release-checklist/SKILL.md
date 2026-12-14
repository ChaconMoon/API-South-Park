---
name: southpark-release-checklist
description: >-
  Checklist for preparing a South Park API version release, DevBlog posts,
  website index links, quality checks, PR to master, and Railway DB sync.
  Use when bumping versions, writing DevBlog entries, or preparing a release PR.
---

# South Park API — Release & DevBlog Checklist

Follow these steps before opening a release PR to `master` and deploying to Railway.

## 1. Version & Changelog Metadata

1. Update version in `pyproject.toml` and record counts in `src/api.py` and
   `docs/Database_Progress.MD` if database rows changed.
2. Create `docs/changelog_posts/Version_<X>.MD` and add `Version_<X>.MD` at the
   top of `data/changelog_order.toon` (updating `posts[N]:`).
3. Update the main index version link in `templates/index.html` (`#version_text`):
   ```html
   <a href="/changelog/Version_<X>" id="version_text">Version <X><br>(<Update Name>)</a>
   ```

## 2. DevBlog Posts & Index

1. Create EN and ES posts in `website/posts/` (`<Slug>_EN.MD` and `<Slug>_ES.MD`)
   and their `1920x1080` WebP thumbnails in `website/posts/thumbnails/`.
2. Add both `<Slug>_EN.MD` and `<Slug>_ES.MD` at the top of `data/post_order.toon`
   and increment `posts[N]:`.

## 3. Database & Quality Verification

1. Verify all `init.sql` sequences (`characters_id_seq`, `family_id_seq`, etc.)
   match `MAX(id)` and confirm all image paths in `init.sql` exist on disk.
2. Run the full quality pipeline:
   ```bash
   poetry run ruff check
   poetry run ruff format --check
   poetry run pytest -q
   poetry run pytest -m e2e -q   # against local Docker containers
   ```

## 4. PR to `master` & Production Sync

1. Commit all changes following `.agents/rules/git-commits.md` (exclude `__pycache__/*.pyc`).
2. Push the release branch and open the PR targeting `master` (`gh pr create --base master`).
3. After merging to `master`, use `railway-manager` / `railway-ops` to take a
   pre-migration backup and sync new rows and sequences in Railway PostgreSQL.
