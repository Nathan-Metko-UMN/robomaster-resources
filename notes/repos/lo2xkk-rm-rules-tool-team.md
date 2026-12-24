# rm-rules-tool: RoboMaster rules search and version comparison web app, 2024 to 2026

<!-- source: https://github.com/Lo2xKK/rm-rules-tool-team -->
<!-- section: tools/other -->
<!-- about: Local web app that downloads the official 2024 to 2026 RoboMaster rule PDFs, searches them by clause and compares versions or seasons. -->

Local Python web app that turns the official RoboMaster rule PDFs into a searchable database. It lists every clause matching a search, compares clauses between versions or seasons, and shows the matching PDF page. It is not robot code. The author's team is not stated.

[Repository](https://github.com/Lo2xKK/rm-rules-tool-team) · Python · 2026 · license: MIT · last change 2026-09-05 · **[Code tour](../code-tours/lo2xkk-rm-rules-tool-team.md)**

## What you need

- Python 3.11+
- Internet access to the RoboMaster community site and robomaster.com for the first download
- Playwright with its Chromium browser
- FastAPI and Uvicorn
- BeautifulSoup and lxml
- PyMuPDF
- SQLite
- About 240 MB for the smallest download (Chinese RMUC rules manuals only)
- Optional: an always-on server with systemd for team hosting

## Build and run

1. Create a virtual environment with `python -m venv .venv`, then activate it: `.venv\Scripts\activate` on Windows, `source .venv/bin/activate` on Linux or macOS.
2. Install packages with `pip install -r requirements.txt`. The README adds a Chinese mirror, which is only there for speed inside China.
3. Install the browser with `playwright install chromium`. The README's `PLAYWRIGHT_DOWNLOAD_HOST` setting is also a China mirror.
4. Download the 2026 documents: `python download.py` gets everything including English versions, `--zh-only` gets all Chinese versions, `--rules-cn` gets only the Chinese RMUC rules manuals.
5. Add earlier seasons with `python download.py --season=2025` and `python download.py --season=2024`.
6. Start with `python server.py` and open `http://127.0.0.1:8000/`. On Windows, `start.bat` also starts it.
7. To share on a local network, start with the environment variable `HOST=0.0.0.0` and open port 8000 at the host's IP address.
8. To host it for a team, clone on the server and run `bash deploy.sh`. It installs dependencies, downloads the rules, asks for an access password and registers a systemd service.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/README.md) | Setup, hosting, data sources and project structure, in Chinese |
| [`download.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/download.py) | Command-line script that downloads the PDFs and builds the database |
| [`server.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/server.py) | FastAPI web server |
| [`crawler.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/crawler.py) | Renders the official pages and reads the list of document versions |
| [`updater.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/updater.py) | Checks for new versions, downloads them and removes duplicates |
| [`parser.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/parser.py) | Splits PDFs into clauses and stores them in the database |
| [`search.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/search.py) | Keyword search with season, document type and version filters |
| [`compare.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/compare.py) | Matches clauses between versions or seasons and marks character-level changes |
| [`release_notes.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/release_notes.py) | Extracts the official change log |
| [`config.json`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/main/config.json) | Settings, including the optional `access_password` |
| [`static/`](https://github.com/Lo2xKK/rm-rules-tool-team/tree/main/static) | Web page files: `index.html`, `app.css`, `app.js` |
| [`tests/`](https://github.com/Lo2xKK/rm-rules-tool-team/tree/main/tests) | End-to-end regression tests using Playwright |

## Good to know

- No rule PDFs or extracted text are included. Each user downloads them from the official sites, and the README says DJI holds the copyright to those documents.
- English documents are mentioned only for the full 2026 download. The README does not say how well search and comparison work on them, or whether 2024 and 2025 include English versions.
- The README does not mention an English interface, so expect to use browser translation or edit the files in `static/`.
- There is no login unless `ACCESS_PASSWORD` or `access_password` in `config.json` is set. Set one before making the server reachable by others.
- The crawler depends on the current layout of two official sites: the community wiki for 2026 and robomaster.com for 2024 and 2025. A site change or a new season may require code changes.
- Clauses are split using each PDF's table of contents. The README says parsed results are for reference only, so check rulings against the official PDF.
- Search and comparison run locally, without a language model or outside API. The server sends single PDF pages as images instead of the whole file.
- The page checks for updates when opened, and a button downloads only new versions. If the database is empty, the page offers a one-click first download.
- MIT license for the code. The repository was created and last changed on 2026-09-05 and has 0 stars, so there is little sign of outside use.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
