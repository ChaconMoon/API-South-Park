![Header](/blog/images/The_Kenny_Deaths_Update_EN.webp){.header_image}
# The Kenny Deaths Update {.blog_entry_title}

Phew... It has been a long time. Back here again, I feel like I'm out of excuses: my personal life hasn't left me much room to keep up with the API, and between studying and job hunting I haven't had time for the project—even though I consider this API part of my job search. So I've pushed myself to pick it back up, this time with a few small changes in how I develop it.
{.blog_intro}

## Changes in Development {.blog_title}

The biggest noticeable change going forward is that scraping show data will now be AI-assisted. I admit I was very reluctant to do this—I've always been proud of doing all the scraping manually—but after more than 1,000 characters and 300 episodes, it gets exhausting, so I'll lean on AI tools to finish the database. This already started in this update, where Kenny's deaths were scraped with AI and then manually reviewed. For the episodes and characters in this release, I still updated them manually since there were only a few records to add, though for massive scraping tasks I will use AI assistance while always respecting the original sources.

I trust this change will make updating the API much more enjoyable and help me finish it as soon as possible.

AI will also be used to improve the state of the API and its implementation—for example, helping with testing and production deployment—and I'll probably give the API website a makeover, if not rebuild it from scratch. That does not mean this project is *vibe-coded*, far from it, but at the end of the day this API exists to help me land a job and this is what the job market is asking for right now, so it's time to adapt. Don't worry though: it will keep receiving all the care and attention it deserves.

Now, on to the changes in this update.

## New Endpoint: Kenny Deaths {.blog_title}

This endpoint is something I had been planning for a while, and seeing how Kenny's death became relevant to the show's plot again in Season 29, I wanted to include it now.

Added the `kenny_deaths` table with **101 verified Kenny deaths** across the series, including the episode where each death happens, its description, the killer (when applicable), and an optimized WebP image. The new endpoints are:

- **Full list** (with optional `limit`, `compact`, `episode_id`, `killer_id`, and `search` filters): [/api/kenny_deaths](/api/kenny_deaths)
- **Single death by ID** (supports `metadata=true` to include total record count): [/api/kenny_deaths/1](/api/kenny_deaths/1)
- **Random Kenny death**: [/api/kenny_deaths/random](/api/kenny_deaths/random)
- **Death image** (served as WebP, supporting `size=small|medium|large`): [/api/kenny_deaths/1/image](/api/kenny_deaths/1/image)

## Database Updates {.blog_title}

### New Episodes (Season 29) {.blog_subtitle}

Added the 5 remaining Season 29 episodes along with their thumbnails:

- [BILLIONAIRE WEENIETOWN](/api/episodes/333) (S29E02)
- [You Like That On Your Face](/api/episodes/334) (S29E03)
- [Guinea Pig On A Stick](/api/episodes/335) (S29E04)
- [We Be Clubbin](/api/episodes/336) (S29E05)
- [City Endings](/api/episodes/337) (S29E06)

### New Characters {.blog_subtitle}

Added the 6 new characters who debuted in these episodes up through the letter K:

- [4 News Reporter](/api/characters/1050)
- [Bullshit Cowboy](/api/characters/1051)
- [Chase Chadwick](/api/characters/1052)
- [Destiny](/api/characters/1053)
- [Dr Sandra Lee](/api/characters/1054)
- [Jasper](/api/characters/1055)

## Internal API & Workflow Improvements {.blog_title}

- Organized and tagged all tests (`unit`, `integration`, and `e2e`) to follow a TDD and Pair Programming workflow, making it easy to review and verify every AI-assisted change to the API.
- Added a GitHub Action (`.github/workflows/sync-railway-database.yml`) that dry-run validates `init.sql` on PostgreSQL 18, stores a pre-update backup artifact, and automatically syncs the production database on Railway when merging to `master`, preventing drift between the repository and production.
- Enabled hot-reload in the development Docker container and added a GIMP 3 script (`scripts/generate_blog_thumbnail.py`) to automatically generate DevBlog headers and social media thumbnails.

## The Future of Development {.blog_title}

As mentioned at the beginning, part of the development will now be AI-assisted and I'll keep working on the project in my free time whenever I can, though it will still be a long process. I'm not completely sure yet where I want to take this new direction; ideally I'd like to finish the character database as soon as possible so I can focus on QoL improvements and maybe build side projects powered by this API and whatever else comes to mind.

Beyond continuing with the character database, I'm not totally sure what will come in the next update—I'm sure I'll figure something out. I do have a few clear things I'd like to touch up and improve, and I'll work through them step by step.

See you in the next update, whenever it comes out.
