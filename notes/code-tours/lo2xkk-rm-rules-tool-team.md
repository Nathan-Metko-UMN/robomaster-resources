# Code tour: RM rules search tool: search and diff RoboMaster rule PDFs, seasons 2024 to 2026

<!-- source: https://github.com/Lo2xKK/rm-rules-tool-team -->
<!-- section: tools/other -->
<!-- about: Python web app that downloads official RoboMaster rule PDFs for 2024 to 2026, searches them by clause and compares versions or seasons. -->

A local FastAPI web app in Python 3.11+ that downloads the official RoboMaster rule PDFs, splits them into clauses in SQLite, then searches and compares them. It runs on a PC or a shared team server. The full chain from crawler to web page is present, with unit and browser tests. The team is not known.

[Repository](https://github.com/Lo2xKK/rm-rules-tool-team) · 2026 · license: MIT · commit `28d6cc0` of 2026-09-06 · [README notes](../repos/lo2xkk-rm-rules-tool-team.md)

## How it runs

1. `download.py` builds the database from the command line. With no season it calls `fetch_manifest()` for 2026; with `--season=2025` or `--season=2024` it calls `fetch_announcement()`. `--rules-cn` and `--zh-only` narrow the list.
2. `crawler.py` opens each official page in headless Chromium (`render_page()`, fixed 6 s wait). `parse_versions()` or `parse_announcement()` turns the tables into records with type, language, version, date and PDF URL.
3. `updater.py` `download_and_ingest()` skips versions already in the database, saves each new PDF to `data/pdfs`, and records errors per file so that one failure does not stop the rest.
4. `parser.py` `extract_clauses()` reads the PDF table of contents with PyMuPDF, finds each numbered heading in the text and cuts out the clause. `ingest_pdf()` writes tables `documents` and `clauses` in `data/rules.db`.
5. `server.py` starts Uvicorn on `127.0.0.1:8000` by default and opens a browser. `auth_middleware()` asks for a login only if a password is set. `static/index.html` and `static/app.js` are the page.
6. Search: `/api/search` in `server.py` calls `search()` in `search.py`. All keywords must appear in the clause (`LIKE`). Hits are scored by count, position, title and clause number; `clean.py` then makes the snippet.
7. Compare: `/api/compare` and `/api/compare-seasons` call `compare()` in `compare.py`. It pairs clauses by number, marks them added, removed or modified, and builds a character-level diff with `<ins>` and `<del>`.
8. Original page: `/api/pdf/{doc_id}/page/{page}` in `server.py` renders one PDF page as a 150 dpi JPEG and caches it in `data/pages/<doc_id>`.
9. Update: `/api/check-update` runs `check_update()` in `updater.py`, which compares the newest official versions with the local ones. `/api/update` downloads what is missing. The official list is cached for 600 s.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/README.md) | Chinese guide: install, first download, start, team deployment, data sources |
| [`config.json`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/config.json) | Official page URLs per event and season, and the browser user agent; can also hold `access_password` |
| [`download.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/download.py) | Command-line script that fills the database the first time |
| [`crawler.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/crawler.py) | Renders the official pages and parses the version tables; 600 s list cache |
| [`updater.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/updater.py) | Finds new versions, downloads PDFs and ingests them; `parse_version()` and `normalize_doc_type()` |
| [`parser.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/parser.py) | Database tables, and splitting a PDF into clauses by its table of contents |
| [`clean.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/clean.py) | Regex cleanup of PDF text: broken glyphs, rule numbers, footers, page numbers, captions; search snippets |
| [`search.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/search.py) | Keyword search, relevance scoring and `<mark>` highlighting |
| [`compare.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/compare.py) | Clause matching and character-level diff between two versions or seasons |
| [`release_notes.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/release_notes.py) | Reads the official change log from the first 15 pages of a rule PDF |
| [`server.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/server.py) | FastAPI app: login, all `/api/` routes, PDF page rendering, start-up |
| [`static/app.js`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/static/app.js) | Front-end logic: search, version compare, season compare and table-of-contents tabs |
| [`tests/test_core.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/tests/test_core.py) | Unit tests for cleanup, diff, version parsing and the list cache; the parser test needs `data/pdfs` |
| [`tests/e2e_test.py`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/tests/e2e_test.py) | Playwright browser test; needs a running server on port 8000 with data loaded |
| [`deploy.sh`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/deploy.sh) | Server set-up script (source not shown); README says it installs, downloads, sets a password and adds a systemd service |
| [`start.bat`](https://github.com/Lo2xKK/rm-rules-tool-team/blob/28d6cc0f0a23876bfa004400bd2003fa6774e6a3/start.bat) | Windows one-click start (source not shown) |

## To run it on your robot

- New season, URLs: set the current RMUC and RMUL pages under `wiki_urls` in `config.json`, and add the finished season's page to `announcement_urls`. `--season=YYYY` fails for a year that has no entry there.
- New season, code: `2026` is also a default in `check_update()`, `local_versions()` and `_official_best()` in `updater.py`, in `compare.py`, `parser.py` and `crawler.py`, and in several `server.py` routes. Changing only `config.json` is not enough.
- Team server: set environment variables `HOST=0.0.0.0`, `PORT` if 8000 is taken, and `ACCESS_PASSWORD` (or `access_password` in `config.json`). All are read in `server.py`.
- English rules: `python download.py` without filters also fetches the current season's English files. Search, compare and list routes accept `lang` but default to the Chinese label. The two update routes take no `lang`, so edit `check_update()`.
- Older seasons in English: `parse_announcement()` in `crawler.py` labels every file as Chinese and keeps only the rule manual, robot building specification and participant manual. Edit `CATEGORY_MAP` to add other documents.
- Outside China: the README install commands use Chinese mirrors for pip and the Playwright browser. The standard sources can be used instead by dropping the mirror options.
- Interface language: the page text is Chinese, in `static/app.js` and in `LOGIN_HTML` in `server.py`. An English interface means translating those strings; `static/index.html` was not shown.

## Worth reusing

- `extract_clauses()` in `parser.py`: splits any PDF with a numbered table of contents into clauses with page numbers. Needs only PyMuPDF.
- `inline_diff()`, `old_diff_html()` and `new_diff_html()` in `compare.py`: escaped HTML diffs, standard library only. Copy them out with `_esc()`, because importing `compare.py` also loads PyMuPDF and Playwright.
- `clean.py`: cleanup rules for text taken from RoboMaster PDFs, with unit tests in `tests/test_core.py`. Standard library only.
- `crawler.py`: gives a structured list of official rule versions and PDF links. Needs Playwright with Chromium, BeautifulSoup and lxml.
- `extract_release_notes()` in `release_notes.py`: returns date, version and change items from a Chinese rule manual. Needs PyMuPDF.
- `api_pdf_page()` in `server.py`: serves single PDF pages as cached JPEGs instead of the whole file. Needs FastAPI, PyMuPDF and the `documents` table.

## Watch out

- The download button in the web page fetches only the newest Chinese version of each 2026 document. To compare versions within a season, run `download.py`, which fetches all listed versions.
- Clauses are matched by number only. If a new version renumbers a chapter, unrelated clauses are compared or shown as added and removed. This matters most between seasons.
- `clean_text()` replaces rule numbers such as R57 with a full stop and drops figure captions. Snippets and diffs therefore do not show rule numbers; use the raw text button or the PDF page.
- `search()` returns at most 100 clauses (`limit=100`), and the page is not told that hits were cut. A common word may have more matches than shown.
- If an official page loads slowly or its layout changes, the parser can return an empty list. That list is cached for 600 s, and the update check then reports nothing new instead of an error.
- No password is set by default, so `HOST=0.0.0.0` alone opens the app, including `/api/update`, to the whole network. The login cookie is an unsalted SHA-256 of the password, with no login rate limit and plain HTTP.
- `data/rules.db` and `data/pdfs` are relative paths, so start the app from the repository folder. If you delete the database, also delete `data/pages`: document IDs restart and old page images would be shown.
- Some `server.py` routes pick the newest version by text order, so a V1.10.0 would rank below V1.9.0. `parse_version()` reads only three number parts, so deeper clauses such as 5.4.2.1 have no fixed order in a comparison.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
