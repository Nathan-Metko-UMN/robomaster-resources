# RMUC Notebook: shared question bank for the RMUC 2027 rules test (community project)

<!-- source: https://github.com/lin-messi/RMUC-Notebook -->
<!-- section: tools/other -->
<!-- about: TypeScript web app for RMUC 2027 rules-test study: captures questions from screenshots, searches the manuals you supply, and estimates answers from scored papers, with optional DeepSeek. -->

Web app that turns screenshots or phone photos of rules-test questions into a shared bank, searches the RMUC 2027 V1.0.0 manuals, and estimates correct answers from the total scores of past papers. It is study software, not robot code. Runs standalone or inside Feishu tables. The team is not named.

[Repository](https://github.com/lin-messi/RMUC-Notebook) · TypeScript · 2027 · license: MIT · last change 2026-12-16

## What you need

- Windows recommended, with PowerShell
- Node.js 24 LTS recommended, 22.13 or later required
- Recent Chrome or Edge
- Python 3.11, only to index the real manuals
- Original PDFs of the RMUC 2027 V1.0.0 rules manual and robot building specification manual
- Cloudflare account with Pages and D1, only for remote hosting
- Feishu account with app publishing rights, only for the Feishu version
- DeepSeek API key, optional

## Build and run

1. In the folder with `package.json`, install: `npm.cmd ci --registry=https://registry.npmjs.org --no-audit --no-fund` (use `npm` in other terminals).
2. Run `npm.cmd run demo`, keep the terminal open, and go to `http://127.0.0.1:8787`. Log in with a code from `private/team-codes.txt`, without the name before it.
3. Later starts: `npm.cmd start`. After source changes: `npm.cmd run dev`. Add a member: `npm.cmd run member -- "Name"`, plus `--admin` for an administrator.
4. For real rules, put both original PDFs in `private/sources/`, create a Python venv in `.venv`, and install `requirements.txt` into it.
5. Run `.\.venv\Scripts\python.exe scripts/build_sources.py` to create `private/library.json`. It also needs network or a valid cache for a battery safety notice. For a first start, then run `npm.cmd run dev`.
6. On a database already in use, stop the server, back up, run `node scripts/setup.mjs`, then `npm.cmd start`. This replaces the rules index and keeps recorded papers.
7. Cloudflare: log in with wrangler, create a D1 database and Pages project, edit `wrangler.toml`, build, run `node scripts/setup.mjs --remote`, add an admin with `--admin --remote`, then deploy `dist` with `wrangler pages deploy`.
8. Optional AI, local: copy `.dev.vars.example` to `.dev.vars`, set `DEEPSEEK_API_KEY`, check the model name, keep `AI_MAX_CALLS=1` for a first trial, and restart.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lin-messi/RMUC-Notebook/blob/main/README.md) | Setup, daily use, algorithm summary and troubleshooting, in Chinese |
| `docs/FEISHU.md` | Feishu deployment, AI relay setup and troubleshooting |
| `docs/article/` | Full article, screenshots and `comparison.csv` with the experiment counts |
| `shared/solve.ts` | Exact count of answer combinations that fit the paper scores |
| `shared/belief.ts` | Belief propagation for larger problems |
| `shared/forecast.ts` | Batch prediction, with score-weighted ranking as fallback |
| `shared/guidance.ts` | Combines the score estimate with the AI suggestion |
| `shared/ai.ts` | Checks that AI quotations appear in the retrieved rules text |
| `scripts/build_sources.py` | Checks and parses the manuals into the rules index |
| [`functions/`](https://github.com/lin-messi/RMUC-Notebook/tree/main/functions) | Backend API of the standalone version; database schema is in `migrations/` |
| [`src/`](https://github.com/lin-messi/RMUC-Notebook/tree/main/src) | Front end, together with common logic in `shared/` |
| [`tests/`](https://github.com/lin-messi/RMUC-Notebook/tree/main/tests) | Unit, browser and simulated collaboration tests |

## Good to know

- The demo rules are fictional and cannot settle a real rules question. Real use needs your own copies of the two PDFs.
- The importer checks file fingerprints and structure for RMUC 2027 V1.0.0. Reprinted, recompressed or updated PDFs change the fingerprint. Another season needs edits to `scripts/build_sources.py` and its test samples.
- The README describes a Chinese workflow and mentions no English interface or English manual support. Check this first if your team does not read Chinese.
- Score estimates assume single-choice papers at 1 point per question. Few papers, wrongly entered scores or a shared wrong answer all distort them.
- Synthetic test, 500 questions and 10 papers: adding DeepSeek raised the hit rate from 70.77% to 93.18% and coverage from 59.40% to 88.10%. With 200 questions and 40 papers the hit rate gained only 0.45 points. Hit rate covers only questions both methods answered.
- In a separate score-only simulation (200 questions, 40 papers, mean near 60), clustered wrong answers cut the hit rate from 99.2% to 79.0%. The authors say the results do not predict real test scores.
- AI is optional: OCR, search and score statistics work without it. When used, it sends questions, options and rules excerpts to the model provider and may cost money.
- Standalone and Feishu versions keep separate data, users and logins. Stop the server, then back up `.wrangler/team` together with `private/`. Never publish codes, keys, PDFs or the index.
- Own code is MIT and allows commercial use if the notices are kept. Third-party code, models and rules documents have their own terms, see `THIRD_PARTY_NOTICES.md`. The project is not affiliated with the organizer.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
