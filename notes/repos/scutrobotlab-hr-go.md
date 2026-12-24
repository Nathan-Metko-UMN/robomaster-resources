# HR_Go: recruiting and interview management backend, South China Tiger (SCUT), 2024

<!-- source: https://github.com/scutrobotlab/HR_Go -->
<!-- section: team-admin/recruiting -->
<!-- about: Go backend for a RoboMaster team's recruiting season from SCUT: sign-up, interview scheduling, scoring, room assignment, SMS and results, with a separate web frontend. -->

Go backend of a web system that handles a RoboMaster team's yearly recruiting: applicant sign-up, interview times, scoring, room assignment, SMS and results. Built by the South China University of Technology team as its third version, started 2023-06-29. It is team administration software, not robot code.

[Repository](https://github.com/scutrobotlab/HR_Go) · Go · SouthChinaTiger (South China University of Technology) · 2024 · license: GPL-3.0 · last change 2023-11-26 · **[Code tour](../code-tours/scutrobotlab-hr-go.md)**

## What you need

- Go (version not stated in the README; check `go.mod`)
- Separate web frontend: scutrobotlab/HR_Frontend
- An SQL database (type not stated in the README)
- Docker Compose is probably usable, since `docker-compose.yml` is present
- WeChat login for applicants, as used in the official demo
- Access to the team's own unified login system, or replacement login code

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/HR_Go/blob/main/README.md) | Feature list, demo links, version history and roadmap (Chinese) |
| [`docker-compose.yml`](https://github.com/scutrobotlab/HR_Go/blob/main/docker-compose.yml) | Docker Compose file; check it first for the services the system needs |
| [`Makefile`](https://github.com/scutrobotlab/HR_Go/blob/main/Makefile) | Make targets; contents not described in the README |
| [`go.mod`](https://github.com/scutrobotlab/HR_Go/blob/main/go.mod) | Go version and library dependencies |
| [`hr-api/`](https://github.com/scutrobotlab/HR_Go/tree/main/hr-api) | By its name, the API for the applicant side |
| [`hr-service/`](https://github.com/scutrobotlab/HR_Go/tree/main/hr-service) | By its name, the service logic for the applicant side |
| [`hr-admin-api/`](https://github.com/scutrobotlab/HR_Go/tree/main/hr-admin-api) | By its name, the API for the administrator side |
| [`hr-admin-service/`](https://github.com/scutrobotlab/HR_Go/tree/main/hr-admin-service) | By its name, the service logic for the administrator side |
| [`dal/`](https://github.com/scutrobotlab/HR_Go/tree/main/dal) | By its name, the data access layer for the database |
| [`common/`](https://github.com/scutrobotlab/HR_Go/tree/main/common) | By its name, code shared between the services |
| [`unittest/`](https://github.com/scutrobotlab/HR_Go/tree/main/unittest) | By its name, unit tests |
| [`.gitmodules`](https://github.com/scutrobotlab/HR_Go/blob/main/.gitmodules) | Lists Git submodules, so a plain clone may be incomplete |

## Good to know

- The README has no build, configuration or deployment steps. It points to two Chinese pages in the repository's GitHub wiki, one for usage and one for technical implementation; they were not read for this note.
- Login depends on the team's own unified account system. Username and password login is still an open roadmap item, so another team should expect to change the login code first.
- The database is not created automatically and there is no migration support; both are open roadmap items.
- Final results cannot be exported. The README says administrators often have to write SQL by hand.
- Room assignment has no graphical interface, and interview time setup is only partly covered, so an administrator sometimes has to edit the database directly.
- Applicants can sign up, arrange interview times, see results and use a question bank with study advice. Administrators can score and comment, view statistics and the schedule, send automatic SMS and edit settings.
- The README links a public demo with an applicant page and an admin page at hr-demo.scutbot.cn. Every visitor has super administrator rights there, so do not enter real personal data. Whether it is still online was not checked.
- The README links two Bilibili videos: a system demo (BV1DC4y1f7Fh) and an RMU 2024 recruiting course talk by SCUT on collecting and using recruiting data (BV1Gh4y1Y73x).
- It replaces two earlier systems: recruitment (2019) and HR_LV (2020 to 2022). The last repository change listed is 2023-11-26. License is GPL-3.0: if you distribute a modified version, its source must be offered under the same license.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
