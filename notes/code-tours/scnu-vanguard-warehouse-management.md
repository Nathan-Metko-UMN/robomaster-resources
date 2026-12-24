# Code tour: warehouse-management: parts inventory web app on Feishu tables, SCNU Vanguard, season 2027

<!-- source: https://github.com/SCNU-Vanguard/warehouse-management -->
<!-- section: tools/team-software -->
<!-- about: Web app for checking team parts in and out by serial number with QR labels, using GitHub Pages, a Cloudflare Worker and Feishu tables. -->

A static web page for checking parts in and out by serial number (SN), with QR scanning and label printing. The page runs on GitHub Pages, the API on a Cloudflare Worker, and all data lives in Feishu (Lark) tables. It has no robot code. The main paths look complete, but about 70,000 characters of source were not visible for this tour.

[Repository](https://github.com/SCNU-Vanguard/warehouse-management) · VANGUARD (South China Normal University, Foshan Campus) · 2027 · license: not stated · commit `74ec894` of 2026-10-19 · [README notes](../repos/scnu-vanguard-warehouse-management.md)

## How it runs

1. Deploy: a push to `main` runs `.github/workflows/pages.yml`, which uploads `./docs` to GitHub Pages. The Worker in `api/` is deployed separately with `wrangler deploy`.
2. Page start: `docs/app.js` calls `initFromUrl()` (reads an item code, record ID or SN from the link), `bindEvents()`, `setMovementType("inbound")`, then `loadData()`.
3. API choice: `defaultApiBase()` in `docs/app.js` picks the Worker address from the page's host name. An empty result makes `loadData()` show `DEMO_ITEMS` and `DEMO_RECORDS`.
4. Load: `loadData()` in `docs/app.js` requests `/api/items` and `/api/records` in parallel, then `renderAll()` draws the totals, item list, detail pane, first 50 records returned and a chart of the 8 items with the most stock.
5. Routing: `fetch()` in `api/worker.js` matches method and path, calls functions such as `getItems`, `getRecords` or `createMovement`, and returns JSON with CORS headers.
6. Check in or out: `createMovement()` in `api/worker.js` requires a positive integer quantity and an operator. Check-out also needs a reason and detail, and cannot exceed current stock.
7. Write: `createMovement()` in `api/worker.js` updates the stock row first. If the item uses SN status, `updateSnStatus()` then marks each submitted SN used or unused. If that step fails, it tries to roll both back.
8. History: if `FEISHU_RECORDS_TABLE_ID` is set, `createMovementRecordWithFallback()` in `api/worker.js` logs the movement. The API then returns the updated item and any warning.
9. Edit or create: in `api/worker.js`, `/api/items/update` calls `updateItemProfile()`, which rejects codes or SNs that belong to another item. `/api/items/create` calls `createInventoryItem()`. New items start with zero stock.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/README.md) | Chinese setup guide: table fields, Feishu permissions, environment variables, endpoints and deployment steps. |
| [`api/worker.js`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/api/worker.js) | The whole backend: routes, stock and SN rules, Feishu access. Start with `fetch()`, then `createMovement()` and `updateItemProfile()`. The middle of the file was not visible for this tour. |
| [`api/wrangler.toml.example`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/api/wrangler.toml.example) | Worker config template. Copy it to `api/wrangler.toml` and fill in your own IDs. Contents not shown here. |
| [`docs/app.js`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/docs/app.js) | All page logic: demo data, API address, rendering, scanning, forms and QR labels. Part of the file was not visible for this tour. |
| [`docs/index.html`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/docs/index.html) | The page markup. `docs/app.js` looks up its elements by ID. Contents not shown here. |
| [`docs/styles.css`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/docs/styles.css) | Page styles. Contents not shown here. |
| [`docs/vendor/qrcode.js`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/docs/vendor/qrcode.js) | Bundled third-party QR code library. |
| [`api/worker.test.mjs`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/api/worker.test.mjs) | Tests for the Worker, judging by its name. Contents not shown here. |
| [`.github/workflows/pages.yml`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/.github/workflows/pages.yml) | GitHub Actions job that publishes `docs/` on every push to `main`, or when started by hand. |
| [`edge-functions/api/[[default]].js`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/edge-functions/api/%5B%5Bdefault%5D%5D.js) | Optional EdgeOne entry point. It passes each request to the same `api/worker.js`. |
| [`edgeone.json`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/edgeone.json) | Optional EdgeOne config. The README says to ignore it if you use GitHub Pages and Cloudflare. |
| [`api/wrangler.toml.backup`](https://github.com/SCNU-Vanguard/warehouse-management/blob/74ec894f93dca7a84fc151906e17076783584c6e/api/wrangler.toml.backup) | Described in the README as a backup of the team's current local deployment config. Do not deploy from it. |

## To run it on your robot

- `docs/app.js`: set `CLOUDFLARE_API_BASE` to your Worker address. The committed value points to the original team's Worker.
- `docs/app.js`: also set `CLOUDFLARE_FRONTEND_HOST` to your Pages host. The README steps omit this. In the visible code, any other `github.io` host, or localhost, gets an empty API address and shows demo data.
- `api/wrangler.toml`: set `FEISHU_ITEMS_TABLE_ID`, plus either `FEISHU_APP_TOKEN` or `FEISHU_WIKI_TOKEN` with `FEISHU_SHEET_ID`. `FEISHU_RECORDS_TABLE_ID` is optional and turns on history.
- `api/wrangler.toml`: set `ALLOWED_ORIGIN` to your page address. If it is missing, `corsHeaders()` accepts every origin.
- Worker secrets: run `wrangler secret put FEISHU_APP_ID` and `wrangler secret put FEISHU_APP_SECRET`. Do not put them in a file.
- Table columns: default names are Chinese. For English columns, set variables such as `FIELD_CODE`, `FIELD_NAME`, `FIELD_SN` and `FIELD_IN_STOCK` in `api/wrangler.toml`. `createMovement()` still writes the used status as Chinese yes/no text.
- Feishu side: create a custom app, grant `wiki:node:read` and table read and write, then publish a new version. The README says permission changes have no effect until you publish.
- Language: page messages in `docs/app.js` and many errors in `api/worker.js` are hard-coded in Chinese, and `formatTime()` uses the `zh-CN` locale. Translate the strings in place.

## Worth reusing

- `createMovement()` in `api/worker.js`: the stock and SN checks and the rollback order are a useful model for any parts tracker. It depends on the Feishu row helpers in the same file.
- `corsHeaders()`, `json()` and `readJson()` in `api/worker.js`: small helpers for a Worker JSON API. They depend only on the `ALLOWED_ORIGIN` variable.
- `renderChart()` in `docs/app.js`: a bar chart on a plain canvas with no chart library. It needs `state.items` and the `stockChart` canvas.
- `.github/workflows/pages.yml`: a short workflow that publishes a `docs/` folder to GitHub Pages. It has no project-specific settings.
- The two-table layout in `README.md`: one stock table with a row per SN under a parent record, and one movement log. It can be rebuilt in another table service.

## Watch out

- No login or token check appears in the `fetch()` router of `api/worker.js`. Anyone who knows the Worker address may be able to read or change stock. CORS only limits browsers. Add authentication before real use.
- `/api/debug/sheets` and `/api/debug/record-fields` are open routes in `api/worker.js`. Remove or protect them.
- `/api/health` returns `ok: true` even when secrets or table IDs are missing. Read the `config` flags in its reply, then test `/api/items`.
- If the API fails, `loadData()` in `docs/app.js` shows demo items instead of an empty page. Check the data mode label before trusting any number.
- For items with SNs, the count of SNs in stock must equal the stock number. If not, `createMovement()` refuses every check-in and check-out until the SNs are corrected in the edit dialog.
- `createMovement()` reads stock and later writes a new value, with no lock in the visible code. Two people submitting at once could leave a wrong count. A failed history write gives only a warning, and the stock change stays.
- The README recommends Pages deployment from the `main` branch and `/docs` folder, but the repository also has a GitHub Actions deployment. Choose one method in the Pages settings.
- No license is stated, so ask the team before reusing code. `FEISHU_HOST` is fixed to `https://open.feishu.cn` in `api/worker.js`. Check that it serves your account if you use the international Lark version.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
