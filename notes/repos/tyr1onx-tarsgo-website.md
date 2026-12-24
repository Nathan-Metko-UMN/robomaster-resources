# TARS-Go team website and management platform (Jilin University, 2027 season)

<!-- source: https://github.com/Tyr1onX/tarsgo-website -->
<!-- section: tools/team-software -->
<!-- about: Jilin University TARS-Go's team website and management platform with recruiting, homework grading, forum and weekly reports, built with React 19, Go and MariaDB. -->

Source code of the public website and internal management platform of TARS-Go, the Jilin University RoboMaster team. It covers public team pages, recruiting, homework grading, a forum, weekly reports and leave requests. It is web software only, with no robot code, and the README links a live site.

[Repository](https://github.com/Tyr1onX/tarsgo-website) · TypeScript · TARS Go (Jilin University) · 2027 · license: MIT · last change 2026-12-15 · **[Code tour](../code-tours/tyr1onx-tarsgo-website.md)**

## What you need

- macOS or Linux for the Make workflow; Windows only has a database start script
- Git and Make
- Docker Compose v2
- Go 1.25 or newer (backend uses Gin and GORM)
- Node.js 22.23.4 with Corepack
- pnpm 9.15.4 (pinned in `package.json`)
- MariaDB 11.4 (local database started by `make db-up`)
- Frontend libraries: React 19, React Router 7, TypeScript, Tailwind CSS 4, Vite

## Build and run

1. Clone: `git clone git@github.com:Tyr1onX/tarsgo-website.git`, then `cd tarsgo-website`.
2. Run `make env` to create the local backend configuration, then review the `.env` file.
3. Run `make install` to install frontend and backend dependencies.
4. Run `make db-up` to start MariaDB, by default on 127.0.0.1:3307. `make db-down` stops it.
5. Run `make backend` to serve the API at http://127.0.0.1:8080.
6. In a second terminal run `make frontend`, then open http://localhost:5173. The dev server proxies `/api` and `/upload` to the backend.
7. Check changes with `make backend-test`, `make frontend-test` and `make frontend-check`.

## Where things are

| Path | What is there |
|---|---|
| `internal/frontend/app/routes.ts` | Frontend route list; the README's suggested starting point for tracing a feature |
| `internal/frontend/app/lib/` | API client files (`*-client.ts`) and dashboard navigation |
| `internal/backend/router/router.go` | Backend API routes, leading to handlers, services and models |
| `internal/backend/service/registration/` | Recruiting logic: submission, lists, review, notification, export, data access |
| `internal/backend/service/assignment/` | Homework publishing, submission and grading logic |
| `internal/backend/service/community/` | Forum logic |
| `internal/backend/middleware/admin_auth.go` | Server-side authorization; read with `internal/backend/model/workbench_access.go` |
| `internal/backend/database/migrations.go` | Database migration entry point |
| `docs/operations/production-deployment.md` | Production deployment and rollback |
| `docs/reference/brand-and-asset-rights.md` | Usage terms for branding, photos and other assets |
| [`scripts/`](https://github.com/Tyr1onX/tarsgo-website/tree/main/scripts) | Development, test and operations scripts, including `start-db.ps1` for Windows |
| [`CONTRIBUTING.md`](https://github.com/Tyr1onX/tarsgo-website/blob/main/CONTRIBUTING.md) | Full contribution rules |

## Good to know

- Code is MIT licensed, but the team name, logo, photos, certificates and third-party assets are not covered by that license. See `docs/reference/brand-and-asset-rights.md` before reusing any.
- Recruiting covers application forms, status lookup, interview booking, screening, result notices and year-over-year statistics. Ordinary admins can view records across groups; only super admins can change the recruiting setup.
- Homework supports attachments, scores, pass or return for rework, and a kept history. It is the only new-member training feature the README describes as open.
- Submitted homework syncs to Feishu (a Chinese workplace chat and document suite) asynchronously. A Feishu failure does not undo the submission on the site.
- Permissions are enforced on the server. Dashboard access also depends on account activity and a valid group membership, so a visible menu item does not prove access.
- Old database migrations must not simply be deleted. The forum model `internal/backend/model/training_question.go` keeps old table names from an earlier training Q&A system.
- This is the main development repository. The older `Tyr1onX/TarsGo` repository no longer takes new features, and this project is not the separate `tarsgo-base`.
- The README does not mention an English interface or a way to rebrand the site for another team. Expect to translate and replace content yourself.
- The README warns to use only local or isolated test data and never commit `internal/backend/.env`, production keys or real applicant data.

## Known problems and fixes

- **What must be migrated before deploying the daily check-in feature (PR #76)?** Apply database migration 14, which adds the daily_signals table. The author reports it was applied in production after a backup, but no restore drill was done. ([issue 68](https://github.com/Tyr1onX/tarsgo-website/issues/68))
- **test:public-site has 5 failures in a local sparse checkout** The author put them down to asset files missing from the sparse checkout. CI on a full checkout passed, so use a full clone to run this test. ([issue 68](https://github.com/Tyr1onX/tarsgo-website/issues/68))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
