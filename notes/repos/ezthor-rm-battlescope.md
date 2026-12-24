# RM BattleScope: match replay and analysis tool for the RMUC 2026 regional dataset

<!-- source: https://github.com/ezthor/rm-battlescope -->
<!-- section: strategy/match-analysis -->
<!-- about: Python tool that turns the public RMUC 2026 regional SQLite dataset into searchable matches, cleaned robot paths and interactive HTML replays, with some combat events inferred. -->

Python tool by GitHub user ezthor that reads the public RMUC 2026 regional SQLite dataset, rebuilds robot paths and makes HTML replays of single games showing HP, barrel heat, heading, shots, buffs, penalties, deaths and respawns. It runs on a PC, not on a robot. Early-stage: some combat links and rule states are inferred.

[Repository](https://github.com/ezthor/rm-battlescope) · Python · 2026 · license: MIT · last change 2026-07-18 · **[Code tour](../code-tours/ezthor-rm-battlescope.md)**

## What you need

- PC; README commands are written for Windows PowerShell
- Python 3.13
- Conda (recommended) or pip
- NumPy, Matplotlib, Pillow
- Web browser for the match picker and replays
- RMUC 2026 regional SQLite dataset, downloaded separately from the RoboMaster forum

## Build and run

1. Clone the repository and enter it: `git clone https://github.com/ezthor/rm-battlescope.git`, then `Set-Location rm-battlescope`.
2. Create the environment: `conda env create --prefix .\.conda\envs\rmuc2026 --file environment.yml`, then `conda activate .\.conda\envs\rmuc2026`. With an existing Python 3.13: `python -m pip install -r requirements.txt`.
3. Download the dataset from https://bbs.robomaster.com/article/1936220 and save it as `rmuc_2026_region_dataset/rmuc_2026_region_dataset.sqlite`, or pass another location with `--db <path>`.
4. Start the match browser: `python .\scripts\rmuc_web.py` (optional `--db` and `--port`). Open http://127.0.0.1:8765/, pick a match, set the path cleaning options and start parsing.
5. Inspect the data from the command line: `python .\scripts\rmuc_sqlite.py summary` or `schema`. The `matches`, `events` and `timeseries` subcommands filter by school, game ID, event type, robot type and time.
6. Build one replay without the web page: `python .\scripts\rmuc_trajectory.py --game-id 1779323658229`. Add `--start`, `--end`, `--robot-type` and `--gif` for a shorter clip. Robot type values are in Chinese.
7. Check data quality across all games: `python .\scripts\rmuc_trajectory_audit.py`. Results go to `outputs/`.
8. Run the unit tests: `python -m unittest discover -s tests -v`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ezthor/rm-battlescope/blob/main/README.md) | Setup, commands, data tables, processing steps and known limits (Chinese) |
| `scripts/rmuc_web.py` | Starts the local web server for choosing a match |
| `scripts/rmuc_sqlite.py` | Read-only database queries |
| `scripts/rmuc_trajectory.py` | Builds the path and replay files for one game |
| `scripts/rmuc_trajectory_audit.py` | Quality audit of every game in the database |
| [`rmuc_trajectory/`](https://github.com/ezthor/rm-battlescope/tree/main/rmuc_trajectory) | Core parsing, rule inference and rendering modules |
| [`rmuc_web/`](https://github.com/ezthor/rm-battlescope/tree/main/rmuc_web) | Front-end page for match selection |
| [`docs/`](https://github.com/ezthor/rm-battlescope/tree/main/docs) | Notes on rules, data field mapping, path processing and field calibration |
| [`assets/`](https://github.com/ezthor/rm-battlescope/tree/main/assets) | Field image used as the replay background |
| [`tests/`](https://github.com/ezthor/rm-battlescope/tree/main/tests) | Unit tests |
| [`environment.yml`](https://github.com/ezthor/rm-battlescope/blob/main/environment.yml) | Conda environment definition |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/ezthor/rm-battlescope/blob/main/THIRD_PARTY_NOTICES.md) | Terms for material not covered by the MIT license, such as the field image |

## Good to know

- The data has one sample per second. The author rules it out for robot control, collision checks and millimeter-level path analysis; suggested uses are tactical review, feature engineering and picking candidate samples.
- Hits are matched to shooters from shot and hit timing, team, caliber, barrel direction and distance. This is listed as experimental, so check it against raw events and match video.
- Inferred rather than confirmed by the referee system: instant respawn, hero deployed lob shots, fortress capture, base armor opening, outpost rotation, dart blinding and drone countermeasures. Confidence is marked in the interface and reports.
- The database has three main tables: `matches` (one row per game), `timeseries` (per second and entity: HP, position, heading, power, barrel heat, shots, economy) and `events` (shots, hits, buffs, power rune, darts and more).
- Path cleaning flags off-field and missing points, removes single-frame jumps, fills short gaps, smooths, and breaks the line where speed is still too high. Raw coordinates are kept for checking. The field is mapped as 28 m x 15 m.
- The source database is never modified. Each game gets `trajectory.html`, `trajectory.png` and `quality_report.json` under `outputs/trajectories/`; queries export to CSV, JSON or JSONL.
- It targets the RMUC 2026 regional dataset. The README warns that the later V2.x national finals rules cannot explain all regional mechanics. It gives no steps for other seasons or datasets.
- Code is MIT licensed, but the field image and other third-party material are excluded. The dataset and rule manual PDF are not in the repository.
- A sample replay runs in the browser without installing anything: https://ezthor.github.io/rm-battlescope/replays/north-region-match-90-game-1/. The README and docs are in Chinese.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
