# FourFire RoboMaster recruiting and interview scoring web app (v2.2.1)

<!-- source: https://github.com/HAO-DR/fourfire-robomaster-interview-system -->
<!-- section: team-admin/recruiting -->
<!-- about: Self-hosted Node.js web app from team FourFire for recruiting: sign-up, random interview questions by role, and interviewer scoring, with demo questions only. -->

Self-hosted web app that team FourFire built to interview new members: applicants sign up and draw random questions, interviewers score them and record a result. It contains no robot code. The public copy is the local version, with JSON file storage and demo questions only.

[Repository](https://github.com/HAO-DR/fourfire-robomaster-interview-system) · JavaScript · FourFire · license: not stated · last change 2026-08-14

## What you need

- Node.js 20 or newer, with npm
- PowerShell for the supplied start script
- A web browser for the applicant and interviewer pages

## Build and run

1. Install dependencies with `npm ci`.
2. Run `.\start-local.ps1`; it asks for the super administrator password at startup and does not save it to source or config files.
3. Or set the environment variables `ADMIN_USERNAME` and `ADMIN_PASSWORD` (the README asks for a unique strong password of at least 12 characters), then run `npm start`.
4. Open the applicant page at `http://127.0.0.1:4173/` and the interviewer page at `http://127.0.0.1:4173/admin`.
5. Check the server at `http://127.0.0.1:4173/api/health` and its version at `http://127.0.0.1:4173/api/version`.
6. To use your own questions, copy `question-bank.example.js` to `question-bank.private.js` and edit it. The app loads the private file first, and Git ignores it.
7. Run the tests with `npm test`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/README.md) | Features, local start, data handling and question bank setup (Chinese) |
| [`server.js`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/server.js) | Server program, judging by its name |
| [`storage.js`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/storage.js) | Data storage code, judging by its name |
| [`question-bank.example.js`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/question-bank.example.js) | Public demo question bank and the template for your own |
| [`index.html`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/index.html) | Web page, probably the applicant side, with `app.js` |
| [`admin.html`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/admin.html) | Web page for interviewers, with `admin.js` |
| [`start-local.ps1`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/start-local.ps1) | PowerShell start script that asks for the administrator password |
| `docs/MAINTENANCE.md` | Maintenance handover and version update notes |
| `docs/CLOUD_SERVER_NOTES.md` | Checklist for running on a cloud server |
| [`SECURITY.md`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/SECURITY.md) | Security requirements |
| [`test/`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/tree/main/test) | Tests |
| [`CHANGELOG.md`](https://github.com/HAO-DR/fourfire-robomaster-interview-system/blob/main/CHANGELOG.md) | Version history |

## Good to know

- Each draw gives 5 general RoboMaster questions and 5 for the chosen role: mechanical, embedded control, algorithm or operations. An applicant may redraw twice, then confirms and the set is locked.
- Applicants can look up their drawn questions with student ID and the phone number used at sign-up.
- Interviewers can manage sign-ups, see reference answers, score and record the outcome. The super administrator can create more interviewer accounts.
- Administrator sessions end after 30 idle minutes, or 8 hours at most.
- The team's real questions, reference answers and applicant data are not included, so write your own question bank for real interviews.
- This version is meant for development, demos or one machine on an internal network. The README says not to expose it to the internet; public use calls for a separate cloud version with PostgreSQL, an HTTPS reverse proxy and a restricted firewall.
- Applicant names, student IDs, phone numbers and results are stored in `data/registrations.json`; salted password hashes for ordinary administrators are in `data/admins.json`. Git ignores both. Stop the server before a backup and store it outside the repository.
- The README is in Chinese and mentions no English interface, so expect to translate the pages and questions.
- No license is stated, so reuse terms are unclear; ask the authors before you adapt it. The repository was created and last changed on 2026-08-14.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
