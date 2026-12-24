# RM Member Hub: team roster web app (team and season not stated)

<!-- source: https://github.com/qzxkgin/rm-member-hub -->
<!-- section: tools/team-software -->
<!-- about: Offline-capable team roster web app with search, charts and CSV/JSON export, plus an optional Python server; fields assume Chinese student IDs, QQ numbers and four fixed groups. -->

A browser panel for keeping records of RoboMaster team members: statistics, search, add/edit/delete, import and export. It is team administration software, not robot code. By GitHub user qzxkgin; the README describes a working app with 32 sample records.

[Repository](https://github.com/qzxkgin/rm-member-hub) · JavaScript · license: not stated · last change 2026-12-21

## What you need

- Browser with CSS `color-mix()` support: Chrome 111+ or Edge 111+
- Python for the optional shared server; standard library only, version not stated
- No CDN, fonts, frameworks or pip packages; works offline

## Build and run

1. Single user: double-click `index.html`. Data is kept in the browser's localStorage and a badge shows local storage mode.
2. Shared data: run `python server.py` (default port 8771) or `python server.py 9000` for another port.
3. Open `http://127.0.0.1:8771/`. The badge changes to server storage mode and records are saved to `data.json` beside the server script.
4. On first server start with a missing or empty `data.json`, the page writes the 32 sample records to the server. Replace them with your own members.
5. Back up with the JSON export. Importing a JSON backup overwrites the current roster.

## Where things are

| Path | What is there |
|---|---|
| [`index.html`](https://github.com/qzxkgin/rm-member-hub/blob/main/index.html) | Page structure; also the entry point for local use |
| `assets/app.js` | All front-end logic: rendering, statistics, editing, import and export |
| `assets/data.js` | 32 built-in sample records in `window.SEED_MEMBERS` |
| `assets/style.css` | Color variables, components, dark theme, responsive layout |
| [`server.py`](https://github.com/qzxkgin/rm-member-hub/blob/main/server.py) | Python HTTP server with GET/PUT `api/members` and GET `api/health`; writes `data.json` |
| [`README.md`](https://github.com/qzxkgin/rm-member-hub/blob/main/README.md) | Features, field rules, API table and shortcuts, in Chinese |

## Good to know

- Each record has name, student ID, major, QQ number, group and role. Roles are member, group leader and captain.
- Groups are fixed to four: algorithm, embedded control, mechanical, and business/publicity. A team with other groups would have to change the code.
- Validation assumes Chinese IDs: student ID is 8 to 16 digits and unique, with the first 4 digits as entry year; QQ number is 5 to 12 digits and unique. US teams would need to change these rules.
- Class year is calculated from the student ID's entry year, with September as the start of the academic year. The year charts depend on this.
- The overview has a group ring chart, group cards, stacked bars by year, the top 6 majors and a group-by-year matrix. The directory has card and table views, search and four sort orders.
- `PUT api/members` replaces the whole member list, so simultaneous edits by two people could overwrite each other. The README describes no conflict handling.
- The README mentions no login or access control for the server. It calls the roster internal information and warns against committing `data.json` or CSV/JSON exports to a public repository.
- The README mentions no English interface, so expect to translate the on-screen text.
- No license is stated. The repository was created and last changed on 2026-12-21 and has 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
