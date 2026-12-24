# Code tour: tarsgo-website: team website and management platform, TARS-Go (Jilin University), 2027

<!-- source: https://github.com/Tyr1onX/tarsgo-website -->
<!-- section: tools/team-software -->
<!-- about: Source of the TARS-Go team website and member platform: recruiting, homework, weekly reports, leave and forum, in React, Go and MariaDB. -->

Public team site plus member workbench: recruiting, homework grading, weekly reports, leave, forum. A React 19 single-page app talks to a Go/Gin API with MariaDB 11.4; Docker Compose is used for development and deployment. The team runs it live at jijiamaster.com. It contains no robot control code.

[Repository](https://github.com/Tyr1onX/tarsgo-website) · TARS Go (Jilin University) · 2027 · license: MIT · commit `f198bf8` of 2026-12-13 · [README notes](../repos/tyr1onx-tarsgo-website.md)

## How it runs

1. Config: `Load()` in `internal/backend/config/config.go` reads `.env` (path found by `envfile.go`), applies defaults such as port 8080, and stops if `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` or `JWT_SECRET` is missing.
2. Database: the README names `internal/backend/database/migrations.go` as the migration entry. `APP_AUTO_MIGRATE` defaults to true. Versioned steps such as `legacy_assignment_cohorts_v76.go` also change stored data.
3. Page load: `internal/frontend/app/routes.ts` maps each URL to a page file. `react-router.config.ts` sets `ssr: false` and prerenders nine public pages. `root.tsx` adds theme, navigation feedback and the offline banner.
4. Session: `app/lib/auth-client.ts` logs in by password or email code, caches the user, and syncs identity and permission changes between browser tabs over a `BroadcastChannel`.
5. Menu and badges: `app/components/dashboard-section-navigation.tsx` builds the workbench menu by role and group. `useDashboardTaskCounts` in `dashboard-steady-ui.tsx` fetches the pending counts.
6. Request: pages call typed clients in `app/lib/*-client.ts`. These use `apiRequest` in `api-client.ts`, which sends cookies, unwraps the `code`/`message`/`data` envelope and throws `ApiError`.
7. Backend: per the README, requests go from `internal/backend/router/router.go` to `handler/`, then `service/`. Example: `handler/co_builder_badge.go` reads the session user; `service/cobuilderbadge/service.go` requires `super_admin` to grant or revoke.
8. Homework upload: `uploadAssignmentFiles` in `app/lib/assignment-client.ts` opens an upload ticket, sends chunks by PUT, then posts the final request with the `uploadId`. It deletes the ticket on failure.
9. After a homework submission, the handler starts an asynchronous Feishu (Lark) sync in `internal/backend/handler/feishu_review.go`. Per the README, a Feishu failure does not roll back the submission.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/README.md) | Feature list, setup commands and a table that maps each business area to its code entry (Chinese) |
| [`internal/frontend/app/routes.ts`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/frontend/app/routes.ts) | Every page URL and its file: public site, dashboard, admin pages |
| [`internal/frontend/app/lib/api-client.ts`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/frontend/app/lib/api-client.ts) | `apiRequest`, `ApiError`, response envelope and the 401 hook used by all clients |
| [`internal/frontend/app/lib/auth-client.ts`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/frontend/app/lib/auth-client.ts) | Login, registration, account switching, session cache, cross-tab sync |
| [`internal/frontend/app/components/dashboard-steady-ui.tsx`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/frontend/app/components/dashboard-steady-ui.tsx) | Task counts, breadcrumb, Ctrl/Cmd+K command palette, mobile navigation |
| [`internal/frontend/app/routes/admin/recruitment-management.tsx`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/frontend/app/routes/admin/recruitment-management.tsx) | Recruiting admin tabs: form, interview sessions, groups, standing interest list, admission notices |
| [`internal/frontend/app/lib/assignment-client.ts`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/frontend/app/lib/assignment-client.ts) | Homework types, chunked upload, review and Feishu calls |
| [`internal/backend/config/config.go`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/backend/config/config.go) | Backend environment variables, defaults, and the production and acceptance checks |
| [`internal/backend/router/router.go`](https://github.com/Tyr1onX/tarsgo-website/blob/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/backend/router/router.go) | API route table (named in the README, source not shown here) |
| [`internal/backend/handler/`](https://github.com/Tyr1onX/tarsgo-website/tree/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/backend/handler) | Gin HTTP handlers: input checks, session user, error mapping |
| [`internal/backend/service/`](https://github.com/Tyr1onX/tarsgo-website/tree/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/backend/service) | Business logic by area: `registration`, `assignment`, `community`, `weeklyreport`, `leave`, `auth` and more |
| [`internal/backend/service/recruitmentanalytics/`](https://github.com/Tyr1onX/tarsgo-website/tree/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/backend/service/recruitmentanalytics) | Report per recruiting form: counts, admission rate, groups, and campus estimated from college |
| [`internal/backend/service/cobuilderbadge/`](https://github.com/Tyr1onX/tarsgo-website/tree/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/backend/service/cobuilderbadge) | Small complete service with repository, tiers and unlock claims; a good first example of the layering |
| [`internal/backend/database/`](https://github.com/Tyr1onX/tarsgo-website/tree/f198bf87c279f0c68fd3c7bcc312444f82e64200/internal/backend/database) | Migrations and frozen legacy schemas |
| [`scripts/assets/`](https://github.com/Tyr1onX/tarsgo-website/tree/f198bf87c279f0c68fd3c7bcc312444f82e64200/scripts/assets) | Python scripts that cut official RMUC field CAD (STEP) into GLB parts: technology core, dart station and base, outpost, power rune |
| [`docs/operations/`](https://github.com/Tyr1onX/tarsgo-website/tree/f198bf87c279f0c68fd3c7bcc312444f82e64200/docs/operations) | Acceptance environment, production deployment and rollback |

## To run it on your robot

- Run locally (macOS/Linux; Docker Compose v2, Go 1.25+, Node.js 22.23.4): `make env`, `make install`, `make db-up`, `make backend`, then `make frontend` in a second terminal. Vite on port 5173 proxies `/api` and `/upload` to the backend on 8080.
- In `internal/backend/.env`, set the database values and a `JWT_SECRET`. With `APP_ENV=production`, the secret needs at least 32 characters without the text "change", and `JWT_COOKIE_SECURE` must be true (`config.go`).
- Email: set `EMAIL_API_KEY` or `RESEND_API_KEY`, and `EMAIL_FROM`, whose default is the team's own address. Production accepts only the Resend API URL (`config.go`).
- Feishu: set the `FEISHU_*` app keys and Bitable table IDs in `.env`, or replace this integration if your team does not use Feishu. Douyin import uses `DOUYIN_CLIENT_KEY` and `DOUYIN_CLIENT_SECRET`.
- Language and time: the interface, API messages and email text shown are hard-coded Chinese, with no translation layer visible. `salonDate` and `formatAssignmentDate` are fixed to `Asia/Shanghai`; dates use the `zh-CN` locale.
- Campus statistics: replace the `collegeCampuses` map in `service/recruitmentanalytics/campus.go`. `CollegeAggregates` in `service.go` also finds the college question by its Chinese label.
- Group names: migrations v76 and v77 select groups by five Chinese names (mechanical, embedded control, vision, AI, operations). Check these before you rename or seed groups.
- Branding: replace names, logos and photos in `public/assets/`, `root.tsx` and the public pages. Update the prerender list in `react-router.config.ts` if you remove pages.

## Worth reusing

- `app/lib/api-client.ts`: small typed fetch wrapper with one error class. No package imports; it expects the `code`/`message`/`data` envelope.
- `sendChunk` and `uploadAssignmentFiles` in `assignment-client.ts`: chunked upload with progress, cancel and a 60 s stall timeout. Needs the matching ticket API on the server.
- `service/cobuilderbadge/`: contribution badges with tiers at 1, 3 and 10, revocation, and a one-time unlock notice. Needs GORM, two tables and the user model.
- `service/recruitmentanalytics/service.go`: recruiting report built from SQL aggregates, without applicant names. Depends on this registration schema and `JSON_TABLE`.
- `DashboardCommandPalette` in `dashboard-steady-ui.tsx`: keyboard search over menu entries. Needs React Router, the theme provider and `dashboard-navigation.ts`.
- `scripts/assets/build_rmuc_*.py`: field CAD to GLB conversion. Needs `rm-map-tools` at one pinned commit, its CAD Python environment and the matching STEP hierarchy.

## Watch out

- Only 50 of 222 text files were available for this tour. `router.go`, `migrations.go`, middleware and the main recruiting, homework and forum services were not shown.
- `APP_AUTO_MIGRATE` defaults to true, and some migrations delete data. `archiveRetiredRecruitment` empties `registration_interviews`. Back up the database before you start a new version on it.
- Do not delete old migrations or `*_legacy_schema.go` files. The README says historical versions must stay, and the frozen schemas exist for them.
- Hiding a menu item is not access control. The README says the server decides, and that workbench access also depends on account activity and a valid group membership.
- Development defaults are not safe for the internet: `GIN_MODE` is `debug` and `JWT_COOKIE_SECURE` is false. The strict checks run only when `APP_ENV` is `production`.
- `Grant` in `service/cobuilderbadge/service.go` stores the constant `genericContributionDescription` for every new contribution, so the reason for a badge is not recorded.
- The CAD scripts check a fixed commit, source hash and face counts with `assert`. A new season's field file will stop them until the IDs are reviewed again.
- The code is MIT, but the README excludes the team name, logos, photos, certificates and third-party material. The CAD scripts mark their output as DJI / RoboMaster source CAD.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
