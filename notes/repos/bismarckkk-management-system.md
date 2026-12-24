# NUAA Changkong Yufeng management system: team inventory and attendance, 2020

<!-- source: https://github.com/bismarckkk/management_system -->
<!-- section: tools/team-software -->
<!-- about: NUAA's 2020 web and WeChat system for part loans, repairs, approvals and Wi-Fi attendance, with QQ alerts; it depends on QQ and WeChat accounts and a China-registered domain. -->

Web app and WeChat mini program from the Nanjing University of Aeronautics and Astronautics team for tracking parts and member attendance. It is team administration software, not robot code. One person wrote it; the README warns of bugs and few comments, and the repository is archived.

[Repository](https://github.com/bismarckkk/management_system) · CSS · Changkong Yufeng (Nanjing University of Aeronautics and Astronautics) · 2020 · license: GPL-3.0 · last change 2020-12-08

## What you need

- Python 3 on the host, used to initialize the database
- Docker and docker-compose (the quick start script can install both)
- MySQL (the script can install it)
- Apache httpd as HTTPS reverse proxy
- Domain with a China ICP filing and an SSL certificate
- QQ Connect developer account with an approved app (appid and appkey)
- WeChat mini program account (AppID and AppSecret)
- mirai and mirai-api-http for QQ group messages

## Build and run

1. Register an app at connect.qq.com. Its name must match the domain's ICP filing name, and the callback address is the web address plus `/callback`. Note the appid and appkey.
2. Register a WeChat mini program, note its AppID and AppSecret, and add the backend domain to its server domain whitelist. See `ManagementMiniProgram/README.md`.
3. Fill in `settings_example.json` using `config.md`, then rename it to `settings.json`.
4. Download the Apache version of your SSL certificate, unpack it into `conf/cert`, and correct the certificate file names in `conf/extra2/httpd-ssl.conf`.
5. In the repository root run `chmod +x quick_start.sh`, then `sudo ./quick_start.sh`.
6. Answer the script's prompts: whether to install docker, docker-compose and MySQL, and which database root password to set. It then writes the compose file and initializes the database.
7. Set up mirai separately from its own documentation; this README gives no steps for it.

## Where things are

| Path | What is there |
|---|---|
| [`config.md`](https://github.com/bismarckkk/management_system/blob/main/config.md) | Explains the settings file |
| [`settings_example.json`](https://github.com/bismarckkk/management_system/blob/main/settings_example.json) | Settings template, to be renamed settings.json |
| [`database.md`](https://github.com/bismarckkk/management_system/blob/main/database.md) | Database guide, needed for super administrator tasks |
| [`quick_start.sh`](https://github.com/bismarckkk/management_system/blob/main/quick_start.sh) | Interactive install script |
| [`docker-compose-example.yaml`](https://github.com/bismarckkk/management_system/blob/main/docker-compose-example.yaml) | Example container setup |
| [`init.py`](https://github.com/bismarckkk/management_system/blob/main/init.py) | Python script in the root, probably the database initialization |
| [`ManagementWeb/`](https://github.com/bismarckkk/management_system/tree/main/ManagementWeb) | Web inventory system |
| [`ManagementBackend/`](https://github.com/bismarckkk/management_system/tree/main/ManagementBackend) | Python backend for the mini program; start with app.py |
| [`ManagementMiniProgram/`](https://github.com/bismarckkk/management_system/tree/main/ManagementMiniProgram) | WeChat mini program and its own README |
| [`webhook/`](https://github.com/bismarckkk/management_system/tree/main/webhook) | Receives GitHub and SVN events for forwarding to QQ |
| [`conf/`](https://github.com/bismarckkk/management_system/tree/main/conf) | Apache configuration, including the certificate folder |
| [`static/`](https://github.com/bismarckkk/management_system/tree/main/static) | Static web files, including favicon.ico |

## Good to know

- Items are managed by category through creation, loan, project use, return, repair and scrapping. Every action by an ordinary member needs administrator approval, and requests stay on record. Barcode scanning matches an item to its ID.
- Attendance covers Wi-Fi based check-in and check-out at several locations, work hour totals and leave requests. Important notices and GitHub or SVN repository updates go to a QQ group through mirai; the webhooks are authenticated to block fake messages.
- Hard to use outside China as is: login relies on QQ OAuth, which requires an ICP filing number, and WeChat requires the backend to use HTTPS on port 443. A US team would need to replace the login and the mini program.
- Deleting projects and appointing administrators have no user interface. They must be done by editing the database directly, following `database.md`.
- Approval inside the mini program is on the to-do list, so approvals are not available there. A safer web authkey scheme, WeChat subscription messages and DingTalk support are also listed as not done.
- One subdomain serves everything through Apache: `/` goes to port 8000 (web), `/wx` to 8001 (mini program backend), `/webhook` to 8002 and `/static` to 8003.
- The setup script's prompt refers to `setting.sh`, while the README says the settings file is `settings.json`. Follow the README, and check the script if startup fails.
- GPL-3.0. The README also asks that derived code stay GPL-3.0 and credit this repository prominently, and that any commercial use state that the code is available for free.
- Created and last changed on 2020-12-08, so expect outdated dependencies. The README gives no library versions; check `ManagementBackend/requirements.txt`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
