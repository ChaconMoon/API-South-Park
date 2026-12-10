# Update 0.9 (The Kenny Deaths Update) {.blog_entry_title}

Changes in Version 0.9
{.blog_intro}

## New Endpoints: Kenny Deaths {.blog_title}

Added a new set of endpoints covering **101** verified Kenny deaths across the TV show, including episode references, killers, descriptions, and images:

- List all Kenny deaths (supports `limit`, `compact`, `episode_id`, `killer_id`, and `search` filters): [/api/kenny_deaths](/api/kenny_deaths)
- Get a single Kenny death by ID: [/api/kenny_deaths/1](/api/kenny_deaths/1)
- Get a random Kenny death: [/api/kenny_deaths/random](/api/kenny_deaths/random)
- Get a Kenny death image (supports `size=small|medium|large`, served as WebP): [/api/kenny_deaths/1/image](/api/kenny_deaths/1/image)

## New Episodes (Season 29) {.blog_title}

Added 5 new Season 29 episodes with 1920x1080 thumbnails:

- [BILLIONAIRE WEENIETOWN (/api/episodes/333)](/api/episodes/333)
- [You Like That On Your Face (/api/episodes/334)](/api/episodes/334)
- [Guinea Pig On A Stick (/api/episodes/335)](/api/episodes/335)
- [We Be Clubbin (/api/episodes/336)](/api/episodes/336)
- [City Endings (/api/episodes/337)](/api/episodes/337)

## New Characters {.blog_title}

Added 6 new characters introduced in Season 29:

- [4 News Reporter (/api/characters/1050)](/api/characters/1050)
- [Bullshit Cowboy (/api/characters/1051)](/api/characters/1051)
- [Chase Chadwick (/api/characters/1052)](/api/characters/1052)
- [Destiny (/api/characters/1053)](/api/characters/1053)
- [Dr Sandra Lee (/api/characters/1054)](/api/characters/1054)
- [Jasper (/api/characters/1055)](/api/characters/1055)

## Infrastructure & Developer Experience {.blog_title}

- Added a GitHub Actions workflow (`.github/workflows/sync-railway-database.yml`) that validates `init.sql` on PostgreSQL 18, stores a pre-update backup artifact, and automatically synchronizes the Railway PostgreSQL database on pushes to `master`.
- Configured Docker development hot-reload in `docker-compose.yml`.
- Added offline TDD test infrastructure (`unit`, `integration`, and `e2e` markers) and AI-readable Git commit guidelines.
