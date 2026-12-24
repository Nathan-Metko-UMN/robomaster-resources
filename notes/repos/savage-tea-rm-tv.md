# RM.tv: self-hosted web app for RoboMaster match statistics and robot ratings, season 2026

<!-- source: https://github.com/Savage-Tea/RM.tv -->
<!-- section: strategy/data -->
<!-- about: Self-hosted website for 2026 RoboMaster match results, Swiss and knockout brackets, team pages and robot ratings, built with React, Rust and PostgreSQL. -->

Website modeled on HLTV.org that shows RoboMaster events, brackets, match results, teams and robot rating tables. It is not robot code. The listed pages are marked as implemented, but loading bugs and checks of data from 2025 and earlier are still open. The authoring team is not stated.

[Repository](https://github.com/Savage-Tea/RM.tv) · TypeScript · 2026 · license: AGPL-3.0 · last change 2026-05-26

## What you need

- Rust toolchain with cargo (back end uses axum 0.7 and SQLx)
- PostgreSQL on localhost:5432 with a database named rmtv
- Node.js with npm (version not stated)
- Front end: React 19, TypeScript, Vite, TanStack Router, TanStack Query, Tailwind CSS
- Python for the import script (version not stated; see requirements.txt)
- Network access to rm-static.djicdn.com, the DJI server that supplies the data

## Build and run

1. Start PostgreSQL on `localhost:5432` with a database named `rmtv`.
2. Check `.env.example` for the settings to provide. The README does not explain them.
3. Start the back end: `cd backend`, then `cargo run`. The API is served at `http://localhost:3000`.
4. Start the front end in a second terminal: `cd frontend`, then `npm run dev`. The site is served at `http://localhost:5173`.
5. Load match data with `scripts/import_rm_data.py`, which imports from the DJI server. The README gives no command or arguments for it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Savage-Tea/RM.tv/blob/main/README.md) | Feature list, data sources, local start commands and project tree (Chinese) |
| `backend/src/routes/` | API routes |
| `backend/src/services/` | Match, stage, team and rating logic; look here for how ratings are handled |
| `backend/src/datasource/` | Data source configuration |
| `backend/migrations/` | Database migrations |
| `frontend/src/routes/` | Page components |
| `frontend/src/components/events/` | Swiss bracket, stage match and standings table components |
| `frontend/src/lib/` | API client and bracket layout code, including swiss-bracket.ts |
| `scripts/import_rm_data.py` | Import script for match data from the DJI server |
| [`.env.example`](https://github.com/Savage-Tea/RM.tv/blob/main/.env.example) | Example environment settings |
| [`docker-compose.yml`](https://github.com/Savage-Tea/RM.tv/blob/main/docker-compose.yml) | Docker Compose file; docker-compose.prod.yml sits beside it |
| [`docs/`](https://github.com/Savage-Tea/RM.tv/tree/main/docs) | Documentation folder; contents not described in the README |

## Good to know

- Event pages draw a 5-round Swiss bracket and a single-elimination bracket from the round of 16 to the final, plus standings for stages that are not Swiss.
- Match pages show per-game results with kills, deaths, damage, healing and base damage. The match list filters by season, stage type, status and keyword.
- Ratings cover hero, infantry, sentry, engineer, drone, dart and radar station. The README does not give the rating formula or its source.
- The 2026 data source covers three Chinese regionals: South (May 13 to 17), East (May 21 to 25) and North (May 29 to June 2). No North American events are mentioned.
- The last repository change was 2026-05-26, before the North regional began, so check whether those results import correctly.
- Open items in the README: verify data for 2025 and earlier, possibly obtain data from past seasons, and fix loading bugs.
- Setup instructions are incomplete: database creation, migrations, environment variables, dependency installation, data import and Docker deployment are not explained.
- An admin area at `/admin` can create, edit and delete matches, teams and events. The README does not mention login or access control, so check this before exposing the site.
- License is AGPL-3.0: if you modify it and let users access it over a network, you must offer them the modified source code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
