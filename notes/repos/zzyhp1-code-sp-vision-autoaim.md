# sp-vision-autoaim: SP-Vision auto-aim copy with calibration tools and debug menu

<!-- source: https://github.com/zzyhp1-code/sp-vision-autoaim -->
<!-- section: vision/auto-aim -->
<!-- about: Modified SP-Vision 2026 auto-aim source with a Hikrobot camera color fix, calibration tools and a Chinese terminal debug menu, for Ubuntu 22.04 and ROS 2 Humble. -->

One maintainer's modified copy of the sp-vision-2026-integration-archive auto-aim source. It adds a Hikrobot camera color fix and a Chinese terminal menu for calibration, preview and builds. Firmware source for infantry and sentry is included. The README says this version has not had a new round of hardware acceptance tests.

[Repository](https://github.com/zzyhp1-code/sp-vision-autoaim) · C++ · license: MIT · last change 2026-10-31

## What you need

- Small Linux computer on the robot; existing setup runs Ubuntu 22.04
- ROS 2 Humble
- OpenVINO 2024.6
- OpenCV, Eigen, Ceres, fmt, spdlog, yaml-cpp (versions not given in README)
- Industrial camera with its vendor SDK; the color fix is for Hikrobot cameras
- Bash and Python 3 for the menu
- Python packages `ruamel.yaml` (needed to write the config) and `PyYAML`
- Model weights and vendor SDK libraries, obtained separately

## Build and run

1. Clone with submodules into a folder that does not exist yet: `git clone --recurse-submodules https://github.com/zzyhp1-code/sp-vision-autoaim.git /home/rm/sp_vision`, then `cd /home/rm/sp_vision`.
2. Install the dependencies listed in `docs/dependencies.md`.
3. Get the model files and SDK libraries listed in `docs/artifacts.json`, then check them with `python3 scripts/check_runtime_assets.py`.
4. Build the main program and camera tests: `bash scripts/build.sh standard camera_test camera_detect_test camera_pnp_test`.
5. Build the calibration tools: `bash scripts/build.sh capture calibrate_camera calibrate_handeye verify_handeye`.
6. From the project root, run `bash scripts/sp_vision_debug.sh` with `--help`, then `--dry-run`, then `--check`, before opening the full menu.
7. Start the menu in a terminal inside a graphical session: `bash scripts/sp_vision_debug.sh`. Use it for intrinsic and hand-eye calibration, armor plate detection and camera preview.
8. Review `configs/standard.yaml` and `configs/calibration.yaml` before running `standard`, the main program.

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/src) | Program entry points, including the main one, `standard` |
| [`tasks/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/tasks) | Vision algorithms: armor plate detection, tracking, prediction, aiming |
| [`io/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/io) | Camera, serial port, ROS 2 and control board interfaces |
| [`calibration/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/calibration) | Image capture, intrinsic and hand-eye calibration, verification |
| [`configs/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/configs) | `standard.yaml` and `calibration.yaml` |
| [`scripts/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/scripts) | Build script, asset checks and the debug menu |
| `scripts/debug_menu/registry.sh` | Links menu entries to the existing programs |
| [`tools/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/tools) | Shared C++ utilities and the on-site start and stop scripts |
| [`docs/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/docs) | Dependencies, configuration, debug menu, development and status notes |
| [`tests/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/tests) | Camera, armor plate detection and module tests |
| [`firmware/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/firmware) | Embedded source for infantry and sentry hardware |
| [`simulation/`](https://github.com/zzyhp1-code/sp-vision-autoaim/tree/main/simulation) | Simulation source, configuration and existing result reports |

## Good to know

- The clone does not include model weights, vendor dynamic libraries or firmware images, so the program will not be ready to run after cloning alone.
- This copy keeps a red/blue channel fix for Hikrobot Bayer decoding. The README warns that OpenCV's Bayer enum names cannot be taken as the physical output channel order; details are in the camera code and maintenance notes.
- The README says process exit and config writing in the menu still need checking on Linux. Back up the YAML files before letting the menu write to them.
- Existing intrinsic calibration values stay in the config. Check them again after changing the camera, lens or resolution; moving to another computer does not by itself require recalibration.
- If you change a program's parameters, also update the menu's adapter layer and interface checks, or the menu can stop matching the program.
- The debug menu is in Chinese, so a team that cannot read it will need to translate it or call the programs directly.
- The README gives no detection rate, latency or hit rate, and does not name a team, a camera model or a control board.
- The README calls the repository private and says cloning needs an account with access. If the clone fails, try the upstream project, kukuaxing/sp-vision-2026-integration-archive.
- GitHub lists the license as MIT. The README says upstream license and source information is kept; `librm` is a separate submodule, so check its license too.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
