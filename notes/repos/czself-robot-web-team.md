# YZ Control: RoboMaster team website and member portal (Next.js, TypeScript)

<!-- source: https://github.com/czself/robot_web_team -->
<!-- section: tools/team-software -->
<!-- about: Next.js 16 website and member portal of team YZ Control with recruiting forms, a moderated message wall, internal documents and member/admin roles. -->

Web application by team YZ Control, not robot code. Visitors see the robots, apply to join and leave messages; members log in to read internal documents; admins handle applications, message moderation and accounts. Tests and CI are included.

[Repository](https://github.com/czself/robot_web_team) · TypeScript · YZ Control · license: not stated · last change 2026-12-21

## What you need

- Node.js with npm (Node version not stated in the README)
- Next.js 16 (App Router) and React 19
- TypeScript
- Tailwind CSS 4 and Framer Motion
- Vercel KV storage for production (REST URL and token)
- SMTP mail account for application emails (optional), sent with Nodemailer
- Vitest and ESLint for checks

## Build and run

1. Install packages with `npm install`.
2. Put the variables you need in `.env.local`. Without remote KV, local development uses in-process memory storage.
3. To create the first admin, set both `TEAM_ADMIN_USERNAME` (6 to 20 digits) and `TEAM_ADMIN_PASSWORD` (6 to 72 characters, letters and digits). It is created at the first login request; then change the password.
4. For application emails, set `SMTP_HOST`, `SMTP_PORT` (example value 465), `SMTP_USER`, `SMTP_PASS` and `SMTP_TO`.
5. Start with `npm run dev` and open http://localhost:3000.
6. Run the checks that CI also runs: `npm run lint`, `npm run typecheck`, `npm test`, `npm run build`.
7. For production, set `KV_REST_API_URL` and `KV_REST_API_TOKEN`, then check KV and mail configuration status at `/api/health`.

## Where things are

| Path | What is there |
|---|---|
| [`app/`](https://github.com/czself/robot_web_team/tree/main/app) | Public pages, member portal and API route handlers |
| `app/api/recruit/route.ts` | Recruiting form endpoint: validation, storage, email notice |
| `app/api/health/route.ts` | Reports KV and mail configuration status |
| `lib/auth.ts` | Authentication rules and the member/admin distinction |
| `lib/session-store.ts` | Server-side sessions and their revocation |
| `lib/kv.ts` | Storage wrapper around Vercel KV |
| `lib/recruit.ts` | Recruiting application module |
| `lib/wall.ts` | Message wall and moderation queue |
| [`components/`](https://github.com/czself/robot_web_team/tree/main/components) | Reusable interface components and animations |
| [`__tests__/`](https://github.com/czself/robot_web_team/tree/main/__tests__) | Vitest tests for authentication, sessions, CSRF checks and KV behavior |
| `.github/workflows/ci.yml` | CI: lint, type check, tests and build |

## Good to know

- The public website is live at https://czself.github.io/robot_web_team/.
- No license is stated, so the terms for reusing the code are unclear. Ask the authors before building on it.
- In production, endpoints that depend on data return HTTP 503 if KV is not configured. In local development without remote KV, data is lost when the server restarts.
- Keep internal documents out of `public/`: anyone who knows the path can open files there. Pages under `/portal/*` need a member login, and `/portal/admin/*` needs an admin.
- There is no visitor sign-up and no default account. Admins create accounts, and new users must change the initial password after first login.
- Disabling an account, resetting its password or changing its permissions revokes its existing sessions.
- New wall messages stay hidden from the public list until an admin approves them.
- The first admin's username must be a numeric student ID of 6 to 20 digits. A team with other ID formats would need to change this rule.
- The README gives no step-by-step deployment guide and does not explain how to replace the team's text, images or robot data.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
