# rmRobotData: web dashboard of RoboMaster robot stats and match results, 2026 season

<!-- source: https://github.com/JiaweiJiangAngus/rmRobotData -->
<!-- section: strategy/data -->
<!-- about: Scrapers and a prebuilt web dashboard of RoboMaster robot stats by region, robot type, school and team, plus RMUC and RMUL results. -->

Scrapes RoboMaster robot statistics and turns them into a static multi-page website with filters, rankings and a radar chart per team. It also shows RMUC and RMUL schedules and results and a live stream page. It is a data tool, not robot code. A prebuilt site is included; the author's team is not stated.

[Repository](https://github.com/JiaweiJiangAngus/rmRobotData) · Python · 2026 · license: not stated · last change 2026-09-06

## What you need

- Linux, WSL or macOS to build and fetch data
- `g++`
- `python3` (version not stated)
- libcurl development library (`libcurl4-openssl-dev` on Ubuntu)
- Only a web browser to view the prebuilt pages

## Build and run

1. To only view the data, open `docs/index.html` in a browser, or run `python3 -m http.server 8000 -d docs` and go to `http://localhost:8000`.
2. To build from source on Ubuntu, run `sudo apt install g++ python3 libcurl4-openssl-dev`.
3. If the scripts are refused for permissions, run `chmod +x build.bash run.bash publish_pages.bash`.
4. Run `./build.bash` to check Python, compile `fetch_robot.cpp` and `analyzer.cpp` into `bin/`, and fetch the latest data.
5. Run `./run.bash` to query the data. It writes `bin/robot_dashboard.html` and tries to open it in the default browser on a Linux desktop.
6. Run `./publish_pages.bash` to regenerate the site in `docs/` from the current `data/`, or `./publish_pages.bash --fetch` to download new data first.
7. To host it, commit and push `data/` and all of `docs/`, then in GitHub Settings, Pages, deploy from branch `master`, folder `/docs`.

## Where things are

| Path | What is there |
|---|---|
| `docs/index.html` | Prebuilt robot statistics page and site entry point |
| `docs/schedule.html` | University Championship (RMUC) schedule and results |
| `docs/league.html` | University League (RMUL) schedule and results |
| `docs/live.html` | Live stream page |
| `data/rmuc_results/` | RMUC results, plus `replay_links.json` |
| `data/rmul_results/` | RMUL results, split into one JSON file per year and region under `matches/` |
| `data/rules/` | Rule PDFs and `manifest.json` |
| [`fetch_robot.cpp`](https://github.com/JiaweiJiangAngus/rmRobotData/blob/master/fetch_robot.cpp) | C++ program that downloads the robot data |
| [`analyzer.cpp`](https://github.com/JiaweiJiangAngus/rmRobotData/blob/master/analyzer.cpp) | C++ analysis and CSV generation |
| [`view_table.py`](https://github.com/JiaweiJiangAngus/rmRobotData/blob/master/view_table.py) | Turns the CSV into the HTML dashboard |
| [`publish_pages.bash`](https://github.com/JiaweiJiangAngus/rmRobotData/blob/master/publish_pages.bash) | Regenerates the site in `docs/` |

## Good to know

- The README is in Chinese. It does not say what language the web pages use, so expect to need browser translation.
- Robot data can be filtered by region, robot type and keyword, and sorted by metric. The radar chart appears once the filter is narrowed to a single team, and compares its robot types.
- The README does not name the source of the robot data or define the metrics. Read `fetch_robot.cpp` and `analyzer.cpp` before relying on the numbers.
- Publishing reads the split results in `data/rmuc_results/` and `data/rmul_results/` first. If they are missing, it falls back to an Excel workbook at a path on the author's PC; set `RM_RESULTS_XLSX` to use another file.
- That fallback workbook covers results from 2015 to 2026 according to its file name. The README does not say it is included, and it is not in the top-level file list.
- The README's `git add` examples stage only `docs/index.html` from the site, but it also says the other pages and assets must be committed. Stage all of `docs/`.
- The README does not explain the separate Python scripts for replay links, RMUL rankings, rule PDFs, MVP import and complete-form review rankings, nor the `systemd/` folder.
- No license is stated, so terms for reuse of the code and data are not given. Ask the author before republishing.
- Created 2026-02-05, last changed 2026-09-06. Newer data requires a fetch, which depends on the online source still working.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
