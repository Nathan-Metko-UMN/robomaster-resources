# RM Control: lab wall dashboard for RoboMaster team tasks, driven by Feishu (Lark) tables

<!-- source: https://github.com/kswlt/Open_Lark_vision -->
<!-- section: tools/team-software -->
<!-- about: Flask and React wall dashboard for a RoboMaster lab: countdowns, late tasks, hours ranking and duty roster from Feishu (Lark) tables, with optional face check-in. -->

Web dashboard for a big screen in a RoboMaster lab. A Flask backend reads tasks from a Feishu (Lark) table and a React page shows countdowns, late and blocked tasks, an hours ranking and a duty roster. It is team management software, not robot code. Originally built for a team called Adam.

[Repository](https://github.com/kswlt/Open_Lark_vision) · Python · Adam (Qilu University of Technology) · license: PolyForm Noncommercial 1.0.0 · last change 2026-09-17

## What you need

- Python 3.11+ (Python 3.8 only for the legacy Windows 7 path)
- Node.js LTS, only to build the frontend
- Windows 10/11 or Ubuntu 22.04/24.04 recommended
- Chrome or Edge on the display
- For live data: a Feishu custom app with read access to tables and contacts
- Optional camera check-in: Huaray industrial camera, MV Viewer SDK and its GenTL CTI file
- Optional camera check-in: packages in `backend/requirements-camera.txt`

## Build and run

1. Clone the repository. The README commands clone `https://github.com/kswlt/Lark_vision.git`, a different name from this repository (`Open_Lark_vision`), so check the URL and folder name.
2. Windows: run `.\scripts\setup.ps1`, then `.\scripts\start.ps1`. Setup creates `.venv`, installs packages, builds the frontend and copies the config templates.
3. Linux: run `chmod +x scripts/*.sh`, `./scripts/setup.sh`, then `./scripts/start.sh`.
4. Open `http://localhost:8080`. The setup scripts default to `DATA_SOURCE=mock`, so demo data appears without a Feishu account.
5. Edit `backend/config/team.yaml`: team name, groups, robot types, aliases and priority names. Restart the backend.
6. For live data, set `DATA_SOURCE=feishu`, `FEISHU_APP_ID`, `FEISHU_APP_SECRET`, `FEISHU_APP_TOKEN`, `FEISHU_TABLE_ID` and `ADMIN_TOKEN` in `backend/.env`.
7. Restart and check `http://localhost:8080/api/health` for `status`, `feishu` and `stale`.
8. Stop with `.\scripts\stop.ps1` or `./scripts/stop.sh`. For start at boot on Linux, adapt `examples/deployment/systemd/rm-control.service.example`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/kswlt/Open_Lark_vision/blob/main/README.md) | Setup, Feishu permissions, table fields, FAQ (Chinese) |
| `backend/app.py` | Entry point: API, static site and Waitress server |
| `backend/.env.example` | Template for credentials, port, data source and camera settings |
| `backend/config/team.example.yaml` | Template for team name, groups, robot types and aliases |
| `backend/config/feishu_fields.py` | Names of the task table columns the backend expects |
| `backend/config/duty.py` | Duty roster names and start date |
| `backend/services/` | Feishu client, data aggregation, work hours and check-in sync |
| `backend/integrations/camera/` | Optional camera capture, preview and face recognition |
| `backend/data/` | Demo tasks and hours for mock mode |
| `frontend/src/` | React and TypeScript pages, components and API client |
| [`scripts/`](https://github.com/kswlt/Open_Lark_vision/tree/main/scripts) | Setup, start, stop and Windows remote deploy scripts |
| `examples/deployment/` | Sample deployment files, including a systemd service |

## Good to know

- License is PolyForm Noncommercial 1.0.0: source-available, not OSI open source. The README allows free use by students, universities and RoboMaster teams; commercial use needs a separate license, and contributors must accept a CLA.
- Live data comes only from Feishu (Lark). A team that tracks tasks elsewhere would have to move them there or write a new data source in the backend.
- The README describes default groups, robot types, priorities and table columns in Chinese. Names and aliases are set in `team.yaml` and columns in `feishu_fields.py`. It mentions no English interface, so expect to translate frontend text.
- The default robot types merge hero and engineer into one heavy class through aliases. Change `robots` and `robot_aliases` to list them separately.
- If Feishu fails, the page shows the last good data and marks it stale. In `feishu` mode it never substitutes demo data; with no earlier success it shows an empty state or an error.
- The hours ranking combines work hours with weighted likes. `FEISHU_WORKTIME_SOURCE` can be `bitable`, `attendance` or `mock`; the sample config uses `mock`, so set it to get real hours.
- Face check-in uses YuNet detection and OpenCV SFace at about 1 to 3 FPS, with a preview target of 20 FPS or more. It rejects unknown faces and needs at least one clear photo per person. It is off by default.
- The Huaray camera SDK cannot be installed with pip. The README says other USB cameras can work through OpenCV and points to `integrations/camera/base.py`.
- Windows 7 with Python 3.8 is still supported for old lab screens, but the README limits it to the lab network. There is no Linux remote deploy script.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
