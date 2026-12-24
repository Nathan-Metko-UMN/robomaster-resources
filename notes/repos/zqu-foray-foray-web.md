# foray_web: team portal and browser-based STM32 flashing and serial console, Foray (Zhaoqing)

<!-- source: https://github.com/ZQU-Foray/foray_web -->
<!-- section: tools/team-software -->
<!-- about: Self-hosted web portal from team Foray that flashes STM32 boards, provides wireless serial debugging and shooter motor tuning, and syncs team management data with Feishu. -->

Self-hosted lab web server by team Foray. A management portal synced with Feishu shows milestones, tasks, schedules, a read-only Gantt chart, work hours and purchasing. A debug console flashes STM32 boards and handles serial data over USB or Wi-Fi. The README describes a deployed system with end-to-end tests and backups.

[Repository](https://github.com/ZQU-Foray/foray_web) · Python · Foray (Zhaoqing University) · license: MIT · last change 2026-12-10

## What you need

- Linux server (Ubuntu/Debian); a Windows development PC can also flash if `OPENOCD_BIN` points to a local openocd.exe
- Python 3 with venv; packages in `requirements.txt`; FastAPI, pyserial, pyudev
- OpenOCD 0.12 or newer advised; 0.11 from Ubuntu 22.04 works but is slower
- VLLINK fork of OpenOCD in `/opt/openocd-vllink` for TCP-DAP
- Debug probe: Vllink Basic2 (wireless), DAPLink or J-Link
- Target chip: STM32F407IGHx or STM32H723VGx
- Shooter tuning page: M2006, M3508 or GM6020C motors
- Node.js and npm only to rebuild the Vue 3 + Vite + TypeScript front end
- Feishu organization account for the portal data and normal login

## Build and run

1. Install system packages: `sudo apt install -y openocd python3-venv python3-pip`.
2. Copy the project to `/opt/stm32-webserver` and run `sudo bash run.sh` there. It creates the venv and starts the server in the foreground.
3. Copy `scripts/99-vllogic.rules` to `/etc/udev/rules.d/`, run `sudo udevadm control --reload-rules && sudo udevadm trigger`, then replug the probe.
4. For a permanent service, copy `deploy/webserver.service` to `/etc/systemd/system/`, then run `sudo systemctl daemon-reload && sudo systemctl enable --now webserver`. Default port is 80.
5. For debugging without Feishu, create a local account: `.venv/bin/python scripts/emergency_ctl.py create <username>`. Then log in and open `/debug/`.
6. Wireless setup: connect SWDIO, SWCLK, GND, TXD and RXD from the Basic2 STA unit to the STM32. Scan for the STA or enter its IPv4 address. Default ports: 4441 flashing, 20010 serial.
7. Command line: `python wsctl.py login --method emergency`, then `python wsctl.py flash mc02.elf --target stm32h723vg --probe jlink`. Set the server with `--server URL` or `WS_SERVER`.
8. After front-end changes, run `npm run build` in `web/` and deploy `static/app/` with it.

## Where things are

| Path | What is there |
|---|---|
| `app/main.py` | FastAPI entry point: REST, WebSocket and static pages |
| `app/config.py` | All settings, which environment variables can override |
| `app/flashing.py` | OpenOCD flash jobs and live log broadcast |
| `app/transports.py` | Common byte stream layer for USB and TCP UART |
| `app/portal/` | Portal back end: Feishu sync, snapshots, API |
| `app/auth/` | Feishu OAuth, sessions and emergency accounts |
| [`web/`](https://github.com/ZQU-Foray/foray_web/tree/main/web) | Vue 3 source for the portal, debug console and login page |
| [`wsctl.py`](https://github.com/ZQU-Foray/foray_web/blob/main/wsctl.py) | Single-file command line client, standard library only, Python 3.8+ |
| [`scripts/`](https://github.com/ZQU-Foray/foray_web/tree/main/scripts) | udev rules, emergency accounts, Feishu check, backup and restore |
| [`deploy.py`](https://github.com/ZQU-Foray/foray_web/blob/main/deploy.py) | Deployment script with `--dry-run`, `--list-backups` and `--restore` |
| [`docs/`](https://github.com/ZQU-Foray/foray_web/tree/main/docs) | Operations manual, Feishu setup, front-end and purchasing notes |
| `tests/e2e/` | End-to-end tests; start with `run_all.py` |

## Good to know

- The portal depends on Feishu: it syncs 7 tables every 60 s and keeps the last snapshot if a sync fails. A team without Feishu would have to replace this part. The emergency login gives access to debugging only, not to management data.
- The shooter page tunes 3 motors: model and mode, PID, target speed, angle or torque, enable and emergency stop, with 50 Hz telemetry. It needs telemetry from the MCU, but the README does not give the protocol or name matching firmware.
- The README describes plain HTTP on port 80 with no HTTPS. Keep it on a trusted network or add your own TLS proxy, since it handles logins and can flash robots.
- The scan button actively probes ports 4441 and 20010 across the server's /24 subnet. Set `SCAN_SUBNET` to choose the subnet.
- In single-STA mode the web page cannot change the UART baud rate. Enable TCP-UART on the Basic2 and set its baud rate there to match the MCU.
- The serial console and the shooter page cannot use the serial port at the same time. Firmware uploads are limited to 64 MB.
- The README lists only two target chips and does not explain how to add another.
- Server addresses, domain and Feishu IDs are replaced by placeholders. You must supply your own `.env`, `config/feishu.json` and `config/deploy_server.json`.
- Code is MIT. Bundled fonts are under SIL OFL 1.1. Some fonts and textures are left out for licensing reasons; a fresh clone uses fallback fonts and works the same.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
