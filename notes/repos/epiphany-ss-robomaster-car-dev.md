# robomaster-car-dev: RoboMaster EP desktop control console for Windows

<!-- source: https://github.com/epiphany-ss/robomaster-car-dev -->
<!-- section: s1-ep/projects -->
<!-- about: Windows Python console, Wi-Fi pairing scripts and offline demo for the RoboMaster EP education robot; the full console is not yet tested on a real robot. -->

Python desktop tools for DJI's RoboMaster EP education robot: Wi-Fi pairing, a connection check, a simple drive window and a full console with an offline demo. Published by GitHub user epiphany-ss; no team is named. The console has only been checked in software, not on a real robot.

[Repository](https://github.com/epiphany-ss/robomaster-car-dev) · Python · license: not stated · last change 2026-12-08

## What you need

- RoboMaster EP robot (not needed for the offline demo)
- Windows PC
- 64-bit Python 3.8.8
- RoboMaster SDK 0.1.1.68
- Python packages pinned in requirements.txt
- For STA mode: a Wi-Fi network shared by the PC and the robot

## Build and run

1. Install a compatible Python and RoboMaster SDK by following DJI's RoboMaster developer documentation. The repository does not include them.
2. Match package versions to `requirements.txt`, a snapshot of the author's PC that has not been tested as a clean install.
3. Edit the hard-coded `D:\RoboMaster` paths in the older `.cmd` launchers, the pairing temp folder and the drive log folder to suit your PC.
4. To try the interface without a robot, run `04_ep_console.py` with `--demo`, or double-click the offline demo `.cmd` in the console folder.
5. To join the robot to Wi-Fi, run `01_sta_pair.py` with `python -X utf8`, enter the network details and wait for the robot to join using the temporary QR code.
6. Run `02_sta_check.py` to connect in STA mode and read the firmware version. It sends no motion commands. Use `--local-ip` to pick the PC network adapter and `--sn` to pick the robot.
7. Run `03_ep_control.py` for the simple drive window. Connect manually over STA or AP, hold a direction button to move and release it to stop.
8. For the full console, double-click the `.cmd` launcher in the repository root. It finds the Python environment by relative path inside the project, so that environment must be there.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/epiphany-ss/robomaster-car-dev/blob/main/README.md) | Overview, file table, run commands and notes on moving to another PC (Chinese) |
| [`requirements.txt`](https://github.com/epiphany-ss/robomaster-car-dev/blob/main/requirements.txt) | Snapshot of Python package versions from the author's PC |
| [`docs/`](https://github.com/epiphany-ss/robomaster-car-dev/tree/main/docs) | Development history and a template for logging robot test sessions |
| Console folder (Chinese name, contains ep_console/) | Full console: 04_ep_console.py entry point, offline demo launcher and user guide |
| ep_console/ (inside the console folder) | Interface, background SDK scheduling, media, live data subscriptions, checks and Wi-Fi pairing |
| tests/test_console.py (inside the console folder) | Automated tests that need no hardware |
| Control code folder (Chinese name, contains 01_sta_pair.py) | Original scripts 01 to 03 and their .cmd launchers; its 04_ep_console.py only forwards to the new console |
| Root .cmd launcher (Chinese name) | Double-click start for the full console |

## Good to know

- This targets the EP education robot through DJI's Python SDK. The README describes no competition robot, custom main controller or referee system support.
- The full console covers chassis, gimbal, camera, vision, LEDs, blaster, servos and sensors, and shows battery level and live data.
- The author checked the console's features against the SDK examples and interfaces, but behavior on a real robot is still to be tested.
- The README lists two SDK folders, but they are not in the repository. The Python interpreter, virtual environment and installers are also left out, so a fresh clone does not run as is.
- The drive window does not connect to the robot by itself when opened. Clear the area before driving and be ready to stop with the stop button or the space bar.
- No license has been chosen for the author's own code. Ask the author before reusing or redistributing it.
- The README is in Chinese, and some folder and launcher names contain Chinese characters. The README commands run Python with `-X utf8`.
- The repository was created on 2026-11-27 and last changed on 2026-12-08. It had 0 stars when indexed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
