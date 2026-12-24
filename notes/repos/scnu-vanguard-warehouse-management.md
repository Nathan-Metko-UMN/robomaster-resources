# Warehouse management: parts inventory web app on Feishu tables (SCNU Vanguard, 2027)

<!-- source: https://github.com/SCNU-Vanguard/warehouse-management -->
<!-- section: tools/team-software -->
<!-- about: Web app for checking team parts in and out by serial number with QR labels, using GitHub Pages, a Cloudflare Worker and Feishu (Lark) tables. -->

A small web app for checking team parts in and out by serial number and printing QR labels, from Vanguard at South China Normal University. A static GitHub Pages site calls a Cloudflare Worker API, which reads and writes a Feishu (Lark) table. It is team administration software, not robot code.

[Repository](https://github.com/SCNU-Vanguard/warehouse-management) · JavaScript · VANGUARD (South China Normal University, Foshan Campus) · 2027 · license: not stated · last change 2026-10-18 · **[Code tour](../code-tours/scnu-vanguard-warehouse-management.md)**

## What you need

- Feishu custom enterprise app with table read and write permissions
- Feishu multi-dimensional table (Base): one stock table, plus an optional records table
- Permission `wiki:node:read` and wiki access if the table sits inside a Feishu wiki page
- Cloudflare Workers account and the `wrangler` command-line tool
- GitHub Pages or another static host for `docs/`
- Optional: EdgeOne as an access point inside China

## Build and run

1. Create the stock table in Feishu with the fields listed in the README. Add a second table if you want a check-in and check-out history.
2. Create a Feishu custom app, grant table read and write permissions, then publish a new app version. Permission changes have no effect until a version is published.
3. Copy `api/wrangler.toml.example` to `api/wrangler.toml`.
4. In that file set `FEISHU_WIKI_TOKEN` (or `FEISHU_APP_TOKEN` for a direct table link), `FEISHU_SHEET_ID`, `FEISHU_ITEMS_TABLE_ID`, optional `FEISHU_RECORDS_TABLE_ID`, and `ALLOWED_ORIGIN`.
5. Store the credentials as secrets: `wrangler secret put FEISHU_APP_ID` and `wrangler secret put FEISHU_APP_SECRET`.
6. Run `cd api`, then `wrangler deploy`. Open `/api/health` on the Worker address and check for `ok: true`.
7. Set `CLOUDFLARE_API_BASE` at the top of `docs/app.js` to your Worker address.
8. Publish with GitHub Pages: deploy from a branch, branch `main`, folder `/docs`. Setup works if the page shows your Feishu data.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/warehouse-management/blob/main/README.md) | Setup guide in Chinese: table fields, permissions, variables, API routes |
| `docs/index.html` | Front-end page |
| `docs/app.js` | Page logic, QR scanning, check-in and check-out, label creation; holds `CLOUDFLARE_API_BASE` |
| `docs/styles.css` | Page styles |
| `docs/vendor/` | Bundled front-end libraries |
| `api/worker.js` | Cloudflare Worker back end |
| `api/wrangler.toml.example` | Worker configuration template |
| [`edge-functions/`](https://github.com/SCNU-Vanguard/warehouse-management/tree/main/edge-functions) | Optional EdgeOne entry point |
| [`edgeone.json`](https://github.com/SCNU-Vanguard/warehouse-management/blob/main/edgeone.json) | Optional EdgeOne configuration |

## Good to know

- All stock, serial numbers and history live in Feishu; the app has no database of its own. A team that does not use Feishu or Lark would have to rewrite the data layer.
- Each serial number stands for one physical item and gets its own table row. A parent-record field groups those rows under one part type.
- Check-in and check-out change a serial number's used/not-used status and never delete it. An empty status counts as in stock. Current stock can be a formula field: quantity in minus quantity out.
- Default Feishu field names are Chinese. They can be changed through variables such as `FIELD_CODE`, `FIELD_NAME` and `FIELD_SN`. The README does not mention an English interface.
- Check-out records the reason, details and operator. The README describes no login or user roles, so check who can reach the API before using it.
- API routes: GET `/api/health`, `/api/items`, `/api/items/:code`, `/api/records`; POST `/api/items/update`, `/api/inbound`, `/api/outbound`.
- If the page shows demo data, `CLOUDFLARE_API_BASE` was usually not changed or the Worker cannot be reached.
- Keep `FEISHU_APP_SECRET` out of front-end code and do not commit `api/wrangler.toml`. The README also lists `api/wrangler.toml.backup`, a backup of the team's own deployment settings; do not reuse its values.
- No license is stated, so reuse terms are unclear; ask the team. The README gives no `wrangler` or library versions and no test instructions.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
