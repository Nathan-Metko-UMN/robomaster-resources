# RM2027-item-manager: parts inventory web app for the Cangqiong hardware group, 2027

<!-- source: https://github.com/MirikoHi/RM2027-item-manager -->
<!-- section: tools/team-software -->
<!-- about: Next.js parts inventory app for a hardware group: Excel file storage, check-in and check-out, LCSC part lookup and an optional AI part selection page. -->

A Next.js web app that tracks a hardware group's electronics parts, with one Excel file as the database. It covers search, low-stock filters, check-in and check-out, manual editing, Excel import and export, part lookup by LCSC number, and an optional AI page that suggests parts from current stock. It is not robot code.

[Repository](https://github.com/MirikoHi/RM2027-item-manager) · JavaScript · 2027 · license: not stated · last change 2026-11-02

## What you need

- Node.js with npm (version not stated in the README)
- Next.js with App Router (installed by npm)
- Internet access for part lookup by LCSC number
- Optional: API key for an AI service that supports the Anthropic Messages API

## Build and run

1. Install the packages: `npm install`
2. For server-side AI settings, copy the template: `cp .env.example .env.local`. Next.js does not read `.env.example` itself.
3. Optional: set `AI_API_KEY`, `AI_BASE_URL` (without a trailing `/v1`) and `AI_MODEL` in `.env.local`. Restart the server after any change.
4. Start the development server with `npm run dev` and open `http://localhost:3000`
5. For production, run `npm run build`, then `npm run start`
6. Open `/ai` for the part selection assistant. A key can also be typed at the top of that page and takes priority over the server key.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/MirikoHi/RM2027-item-manager/blob/master/README.md) | Setup, data columns, AI settings and API routes, in Chinese |
| `data/item.xlsx` | The parts database, a single Excel file |
| `src/lib/excelUtils.js` | Server code that reads and writes the Excel file |
| [`src/`](https://github.com/MirikoHi/RM2027-item-manager/tree/master/src) | Application source code |
| [`.env.example`](https://github.com/MirikoHi/RM2027-item-manager/blob/master/.env.example) | Template for the AI environment variables |
| [`package.json`](https://github.com/MirikoHi/RM2027-item-manager/blob/master/package.json) | npm scripts and dependencies |
| [`web.config`](https://github.com/MirikoHi/RM2027-item-manager/blob/master/web.config) | Configuration file at the top level; the README does not explain it |

## Good to know

- The Excel columns are fixed, in this order: name, package, quantity, part number, top-level category, shelf, modified time, modified by. The headers are in Chinese.
- Do not keep `data/item.xlsx` open in Excel or WPS while the app writes to it.
- The README is in Chinese and mentions no English interface, so expect to translate the interface text. The column names are fixed, so check `src/lib/excelUtils.js` before renaming any header.
- The README describes no login or user permissions. Check this before exposing the app beyond a trusted network.
- Each AI request sends the stock list (names, part numbers, packages, quantities, categories, shelves) to the configured AI service. The AI cannot change stock.
- A key typed on the AI page stays in page memory and is not stored by the server, but over plain HTTP it crosses the local network unencrypted. The README advises HTTPS for production.
- The AI page only supports the Anthropic Messages API. The README gives DeepSeek's compatible endpoint as an example. Replies are capped at 4096 tokens by default, adjustable from 256 to 8192.
- Main API routes: `GET` and `POST /api/inventory`, `POST /api/inventory/upload`, `GET /api/lcsc?code=C1592`, `POST /api/ai/chat` (streamed reply).
- No license is stated, so reuse terms are unknown. The README does not name a university.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
