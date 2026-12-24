# Code tour: RM BattleScope: rebuilds and replays RMUC 2026 regional matches from public data

<!-- source: https://github.com/ezthor/rm-battlescope -->
<!-- section: strategy/match-analysis -->
<!-- about: Python tool that turns the public RMUC 2026 regional SQLite data into cleaned robot paths and HTML match replays, with inferred attacks, buffs, respawns and dart effects. -->

Python 3.13 program for a PC, not robot code. It opens the public RMUC 2026 regional SQLite file read-only, cleans the 1 Hz robot positions, infers attacks, buffs, respawns and dart effects, and writes an HTML replay. Unit tests cover cleaning, inference and match search; the README calls the project early-stage.

[Repository](https://github.com/ezthor/rm-battlescope) · 2026 · license: MIT · commit `bd5c185` of 2026-07-19 · [README notes](../repos/ezthor-rm-battlescope.md)

## How it runs

1. Start: `scripts/rmuc_web.py` calls `create_server` in `rmuc_trajectory/webapp.py` and serves http://127.0.0.1:8765/. `scripts/rmuc_trajectory.py --game-id N` runs the same processing without a server.
2. Pick a match: in `rmuc_trajectory/webapp.py`, GET `/api/matches?q=` runs `search_matches`; POST `/api/jobs` goes through `validate_job_payload` and queues a job. One worker thread runs `generate_replay`; the page can read `/api/jobs/<id>`.
3. Load: `load_and_clean_tracks` in `rmuc_trajectory/pipeline.py` reads `matches` and `timeseries` and groups rows by `TrackKey`. It runs once for the robots and once for the base and outposts. `load_match_events` reads `events`.
4. Clean: `clean_track` in `rmuc_trajectory/pipeline.py` drops off-field points and one-frame spikes, fills gaps of up to 3 frames, smooths over 3 frames and breaks the path where speed is still too high (8 m/s default, 15 m/s for the drone).
5. Match hits to shots: `infer_attacks` in `rmuc_trajectory/combat.py` looks back 2 s (17mm) or 3 s (42mm) for enemy shots of the same caliber, then scores heading error, delay, distance and burst size into high, medium or low confidence.
6. Rebuild buffs: `build_buff_intervals` in `rmuc_trajectory/buffs.py` gives each buff start event a rule-based length: 30 s terrain, 45 s small power rune, 30 to 60 s large power rune by arm count. Terrain buffs end early on death.
7. Rebuild deaths: `infer_paid_revivals` in `rmuc_trajectory/revival.py` looks for 0 HP jumping to at least 75% with a team coin drop of 50 or more. `infer_respawn_intervals` then builds each death interval.
8. Read dart hits: `infer_dart_impacts` in `rmuc_trajectory/dart.py` maps base damage 200, 300, 625 or 1000 to a target type and computes how long the operators' view is blocked.
9. Write results: `render_interactive_html` in `rmuc_trajectory/render.py` packs all data and the field image into one `trajectory.html`. `quality_report.json` is saved beside it. The command-line script also writes `trajectory.png` and an optional GIF.
10. Check the whole dataset: `scripts/rmuc_trajectory_audit.py` runs `audit_database` in `rmuc_trajectory/audit.py` on every game. It writes a CSV with review reasons per game, a JSON summary and a Markdown list of the 20 worst games.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/README.md) | Setup, dataset link, commands, output folders and known limits (Chinese). |
| [`scripts/rmuc_sqlite.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/scripts/rmuc_sqlite.py) | Read-only query tool: `summary`, `schema`, `matches`, `events`, `timeseries`. Prints a table or exports CSV, JSON or JSONL. Start here to learn the data. |
| [`scripts/rmuc_trajectory.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/scripts/rmuc_trajectory.py) | Command-line replay builder. Its `main` shows the full order of processing in one place. |
| [`rmuc_trajectory/pipeline.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/pipeline.py) | Core: SQL loading, `TrackKey`, `CleanTrack`, `MatchEvent`, `clean_track`, gap filling, diagnostics and `quality_report`. |
| [`rmuc_trajectory/field.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/field.py) | 28 m x 15 m field size, field image crop in pixels, and approximate base, outpost and fortress positions. |
| [`rmuc_trajectory/combat.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/combat.py) | `infer_attacks`: shot-to-hit matching, confidence levels, continuous attack counts and deployed hero lob shot detection. |
| [`rmuc_trajectory/buffs.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/buffs.py) | `build_buff_intervals` and the buff duration tables. |
| [`rmuc_trajectory/revival.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/revival.py) | Paid revival detection and death/respawn intervals. |
| [`rmuc_trajectory/dart.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/dart.py) | `infer_dart_impacts`: dart target type, blinding time and buff suppression. |
| [`rmuc_trajectory/render.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/render.py) | PNG, GIF and HTML output. The replay player's CSS and JavaScript are inside one large Python f-string. |
| [`rmuc_trajectory/webapp.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/webapp.py) | Local HTTP server, match search, job queue and `generate_replay`. |
| [`scripts/rmuc_web.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/scripts/rmuc_web.py) | Starts the server. Options: `--db`, `--host`, `--port`, `--output-dir`. |
| [`rmuc_web/index.html`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_web/index.html) | Match selection page used by the server. Its source was not shown for this tour. |
| [`rmuc_trajectory/audit.py`](https://github.com/ezthor/rm-battlescope/blob/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/rmuc_trajectory/audit.py) | Per-game quality audit; run it through `scripts/rmuc_trajectory_audit.py`. |
| [`tests/`](https://github.com/ezthor/rm-battlescope/tree/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/tests) | `test_trajectory.py` covers cleaning and inference with small made-up matches; `test_webapp.py` covers search and input checks. Good usage examples. |
| [`docs/`](https://github.com/ezthor/rm-battlescope/tree/bd5c185e4a39eedc5699f9950b11e58b754ea0d4/docs) | Two Chinese notes (rules and data index, trajectory processing) and one finished sample replay under `replays/north-region-match-90-game-1/`. |

## To run it on your robot

- Dataset: download it from the RoboMaster forum link in `README.md` and save it as `rmuc_2026_region_dataset/rmuc_2026_region_dataset.sqlite`, or pass `--db <path>` to any script.
- Other data: column and event names are Chinese strings. Change `load_rows`, `load_events`, `clean_track` and `EXTRA_TELEMETRY` in `pipeline.py`, queries in `webapp.py`, `audit.py` and `rmuc_sqlite.py`, and names in `combat.py`, `buffs.py`, `dart.py`.
- New season field: in `rmuc_trajectory/field.py` change `FIELD_WIDTH_M`, `FIELD_HEIGHT_M`, `SOURCE_IMAGE_SIZE`, `INNER_FIELD_RECT_PX`, `OBJECTIVE_POSITIONS`, `FORTRESS_POSITIONS` and the image path in `default_canvas`.
- New rules: update `BUFF_DURATIONS` and `BIG_RUNE_DURATIONS` in `buffs.py`, `BASE_TARGETS` and `FIXED_BLIND_DURATIONS` in `dart.py`, and the respawn formula in `infer_respawn_intervals` in `revival.py`.
- Attack matching: tune `PROJECTILE_WINDOWS` (2 s, 3 s), `PROJECTILE_SPEEDS` (25 m/s for 17mm, 16.5 m/s for 42mm) and the score limits in `rmuc_trajectory/combat.py`.
- Hero lob shots: `_hero_deployed_evidence` in `combat.py` uses fixed zones (red x <= 6.0 m, y >= 10.0 m; blue x >= 22.0 m, y <= 5.8 m) and chassis power up to 5 W. `infer_attacks` also requires base damage of 225 or 300.
- Match length: the replay countdown in `rmuc_trajectory/render.py` is fixed at 420 s.
- Fonts: `_configure_matplotlib_fonts` in `rmuc_trajectory/render.py` looks only for two fonts in `C:/Windows/Fonts`. On Linux or macOS, add a font with Chinese characters for the PNG and GIF labels.

## Worth reusing

- `scripts/rmuc_sqlite.py`: standalone query and export tool for the dataset. Needs only the Python standard library.
- `clean_track` in `rmuc_trajectory/pipeline.py`: cleaning for 1 Hz position logs. Needs NumPy, the constants in `field.py` and rows with the dataset's Chinese column names.
- `infer_attacks` in `rmuc_trajectory/combat.py`: shot-to-hit matching with confidence levels. Needs NumPy and `CleanTrack` and `MatchEvent` from `pipeline.py`.
- `infer_paid_revivals` and `infer_respawn_intervals` in `rmuc_trajectory/revival.py`: death and buyback timeline from HP and coins. Needs `CleanTrack`.
- `render_interactive_html` in `rmuc_trajectory/render.py`: a replay file with its data and field image embedded. Needs the project's data classes and the field image.
- `ReplayApplication` and `make_handler` in `rmuc_trajectory/webapp.py`: small job server with progress reports, built on the standard library `http.server`.

## Watch out

- Attacks, paid revivals, buff end times, hero lob shots and some dart effects are guesses from 1 Hz data, not referee system results. Check them against match video.
- The dataset is not in the repository. The field image `assets/rmuc_2026_field_top_view.jpeg` is required for every replay but was not in the file list for this tour, so check that your clone has it.
- Rule tables follow manual V2.1.0, which is newer than the regional data. The code itself warns that the 30 s step-crossing buff is an approximation. An unknown buff type is shown until the end of the game.
- In `scripts/rmuc_trajectory.py`, `--event-type` filters events before inference, so leaving out shots or hits removes attacks. `--camp` removes the other side's tracks, so hits cannot be matched to an attacker.
- The base and outposts are stored at (0, 0) in the data. Their positions in `field.py` were read off a rule manual picture, so distances and angles to them are approximate.
- The server has no login. Keep the default `--host 127.0.0.1`. Jobs are held in memory, so replay links stop working after a restart, though the files stay in `outputs/web_replays/`.
- `audit.py` forces the database index `ix_ts_game`; the audit query fails on a copy without it. Replay pages and messages are in Chinese; report files mix English field names with Chinese text.
- The code is MIT, but the README says the field image and other third-party material are not covered. See `THIRD_PARTY_NOTICES.md` before republishing replays, since each HTML file embeds the image.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
