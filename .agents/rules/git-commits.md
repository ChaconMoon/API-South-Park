# Git Commit Message Rules (AI-Readable History)

Permanent rules for every Git commit created in the South Park API repository so any AI agent or developer reading `git log` can determine the exact changes, verification status, and current state of the work.

---

## 1. Mandatory Structure

Every commit **MUST** be written in **English** and contain both a **Conventional Commits subject line** and a **structured descriptive body** separated by a blank line. Single-line title-only commits are strictly forbidden.

```text
<type>(<Scope>): <concise imperative summary (<= 72 chars)>

Changes:
- <concrete change 1: files/modules/tables/endpoints/assets affected and exact update>
- <concrete change 2>

Verification:
- <exact command or check run and observed result, e.g., `poetry run pytest` (134 passed)>
- <or explicitly state `Not run (docs-only change)` when no code/DB/runtime files changed>

State / Next:
- <exact current state of the branch, feature, or TDD checklist and what remains pending, or `Complete / ready for PR`>
```

---

## 2. Subject Line Conventions

- Format: `<type>(<Scope>): <imperative summary>` (no trailing period, max 72 characters).
- Allowed `<type>` values:
  - `feat`: New endpoint, model, feature, or capability.
  - `fix`: Bug fix or data/asset correction.
  - `test`: Adding, migrating, or updating tests only.
  - `refactor`: Code restructuring without behavioral change.
  - `docs`: Documentation, rules, skills, or DevBlog updates.
  - `chore`: Tooling, dependencies, branch sync, config, or housekeeping.
  - `data`: Standalone database seed (`init.sql`) or static asset (`img/`) updates.
  - `perf`: Performance optimization.
- `<Scope>` should use PascalCase matching existing repo history (e.g., `KennyDeaths`, `Characters`, `Database`, `Agents`, `TDD`, `Integration`, `Git`).

---

## 3. Body Content Requirements

1. **`Changes:` (Required)**
   - List exact files, modules, ORM/domain models, endpoints, DB tables, or asset directories modified.
   - Include concrete details when relevant (e.g., record counts, renumbered IDs, HTTP status codes, schema changes, or bug root cause).

2. **`Verification:` (Required)**
   - Report only checks actually executed against the committed state (e.g., `poetry run ruff check`, `poetry run ruff format --check`, `poetry run pytest`, live `curl` checks, DB row counts).
   - If no executable code, database, or runtime configuration changed, explicitly write `Not run (docs-only change)` alongside any static checks performed.

3. **`State / Next:` (Required)**
   - State clearly where the task or branch stands right now so another AI session can resume seamlessly from `git log`.
   - Examples: remaining Test List items, pending Railway DB sync, container rebuild status, or confirmation that the work is complete and ready for review/PR.

4. **`Refs:` (Optional)**
   - Include issue/PR numbers or brief design rationale when relevant (e.g., `Refs: #178`).

---

## 4. Forbidden Anti-Patterns

- Title-only commits (`git commit -m "..."` without a structured body).
- Vague descriptions such as `"WIP"`, `"updated files"`, `"minor fixes"`, or `"changes"`.
- Claiming tests, linters, or live checks passed without running them against the committed state.

---

## 5. Examples

### Feature / Bug & Data Fix Example

```text
fix(KennyDeaths): remove non-Kenny entries and renumber IDs 1-101

Changes:
- Removed old IDs 80 (Jesus in "Red Sleigh Down") and 86 (Chef in "The Return of Chef") from PostgreSQL `kenny_deaths` and `img/kenny_deaths/`.
- Kept ID 79 (Rob Schneider possessed by Kenny) and shifted old ID 87 (WoW character) to ID 85.
- Renumbered remaining database rows and image files consecutively to 1-101 (preserving `.jpg` on `img/kenny_deaths/86.jpg`).
- Synchronized `init.sql` from Docker PostgreSQL (`101` rows) and rebuilt the `api` container.

Verification:
- `poetry run pytest`: 134 passed, 11 deselected (offline suite).
- Verified live endpoints `/api/kenny_deaths/{79,80,85,86,101}` (HTTP 200), `/api/kenny_deaths/{86,101}/image` (HTTP 200, `image/webp`), and `/api/kenny_deaths/102` (HTTP 404).

State / Next:
- Local DB, `init.sql`, `img/kenny_deaths/`, and Docker `api` image are aligned at 101 records.
- Pending: commit branch `178-new-endpoints-kenny-deaths` changes and sync production Railway DB when ready to deploy.
```

### Rules / Documentation Example

```text
docs(Agents): enforce structured AI-readable Git commit descriptions

Changes:
- Added `.agents/rules/git-commits.md` specifying mandatory English Conventional Commits with `Changes:`, `Verification:`, and `State / Next:` body sections.
- Updated `AGENTS.md` with always-on Git commit guidelines and registered `.agents/rules/git-commits.md`.
- Updated `.agents/skills/tdd-pair-programming/SKILL.md` commit checklist to reference `.agents/rules/git-commits.md`.

Verification:
- Verified git diffs and rule file byte limits (< 24 KB).
- Not run (docs-only change; no Python or database files modified).

State / Next:
- Commit rule is active for all future AI commits in this repository; no follow-up actions pending.
```
