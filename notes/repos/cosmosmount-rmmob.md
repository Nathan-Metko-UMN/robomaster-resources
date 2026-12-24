# RMMob: web viewer for RMUC 2026 regional match data (timeline, heat maps, momentum)

<!-- source: https://github.com/CosmosMount/RMMob -->
<!-- section: strategy/data -->
<!-- about: Next.js web app that replays RMUC 2026 regional matches with field maps, heat maps, a momentum chart, robot rankings and school comparison. -->

Dark-theme web app that replays RMUC 2026 regional matches on a field map with HP bars, heat maps, a momentum chart, rankings and 2 to 4 school comparison. It is an analysis tool, not robot code. Published by GitHub user CosmosMount; team not stated. One match is bundled as a static demo.

[Repository](https://github.com/CosmosMount/RMMob) · TypeScript · 2026 · license: not stated · last change 2026-07-26

## What you need

- Node.js 22 or newer (uses the built-in `node:sqlite`)
- npm
- RMUC 2026 regional dataset as a SQLite file
- Next.js (App Router) with TypeScript
- Optional: Python, Docker and PostgreSQL for the offline import only

## Build and run

1. Place the dataset at `rmuc_2026_region_dataset/rmuc_2026_region_dataset.sqlite` in the repository root, or set the `SQLITE_PATH` environment variable to its location.
2. Start the app: `cd apps/web`, `npm install`, `npm run dev`, then open `http://localhost:3000`. The same Next.js process serves `/api/*`.
3. Open `http://localhost:3000/demo` for the prebuilt single match, which needs no backend.
4. Optional, bake a different demo match: in `apps/web` run `npm run export:demo`; options include `--game-id=...` and `--snapshot-step=2`.
5. Optional, build and preview the static site: in `apps/web` run `npm run build:pages` (output in `apps/web/out`), then `npx serve out`.
6. Optional, publish the demo: set the GitHub Pages source to GitHub Actions, then push `main` or run the `Deploy GitHub Pages demo` workflow. The page is served under `/demo/`.
7. Optional PostgreSQL import: `docker compose up -d`, then in `pipelines/ingest` run `python ingest.py --sqlite <file> --database-url postgresql://rmmob:rmmob@localhost:5432/rmmob`. The website does not read this database.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CosmosMount/RMMob/blob/main/README.md) | Setup, page list, data sources and the formula behind each metric (Chinese) |
| `apps/web/` | Next.js front end and the `/api` routes |
| `apps/web/src/server/` | Server logic in TypeScript, ported from the older Python API |
| `apps/web/src/server/momentum.ts` | Momentum score calculation |
| `apps/web/src/lib/heatmap.ts` | Heat map rendering |
| `apps/web/src/app/demo/` | Static single-match demo page |
| `apps/web/public/demo-data/` | Prebuilt data for the demo match |
| `apps/web/public/field/rmuc_2026_field_top_view.jpeg` | Top view of the RMUC 2026 field, white border removed |
| `services/api/data/robot_data_2026.json` | Official season statistics used by Rankings and Compare |
| `services/api/` | Old Python API, kept for reference and not needed at runtime |
| `pipelines/ingest/` | Optional SQLite to PostgreSQL import script |

## Good to know

- The regional dataset folder is not in the top-level file list and the README gives no download link. Without that file, only the bundled demo match is documented to work without a backend.
- Two data sources must not be mixed: SQLite supplies schedules, tracks, events and in-match statistics; the JSON file supplies official season totals such as KDA and average damage.
- Hit events do not record the attacker, so kills, deaths and assists cannot be derived from the SQLite data. Damage dealt by a side is taken as the damage its opponent received.
- Momentum is a hand-weighted sum: 0.30 HP, 0.22 damage pressure, 0.18 midline pressure, 0.12 forward movement, 0.08 gold, 0.08 structures, 0.02 ammo. It is then robustly scaled, clipped to +/-3 and smoothed (EMA, alpha 0.2).
- The README reports no check of the momentum score against match results, so treat it as a descriptive index, not a win probability.
- Heat maps use a 60 x 60 grid over the 28 m x 15 m field with log scaling, for movement, shooting or damage. They accumulate during playback and show the full match when paused.
- Infantry are ranked by K + 0.4A; heroes and darts by average damage; drones and sentries by damage dealt. School standings give 3 points per series win and 1 per draw.
- Field size, field image, robot numbering and the statistics file are specific to RMUC 2026. Another season would need new data and a new field map.
- No license is stated. The repository was created 2026-07-25 and last changed 2026-07-26, so expect an early version. Some README code references still point to the old Python files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
