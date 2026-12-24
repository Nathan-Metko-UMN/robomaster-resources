# Alliance25-Engineer: RMCS-based engineer robot control code, Alliance team, 2025 season

<!-- source: https://github.com/YuuuuuQingChi/Alliance25-Engineer -->
<!-- section: embedded/engineer-control -->
<!-- about: C++ and ROS 2 control code for Alliance's 2025 engineer robot, with separate arm and chassis controllers and Docker-based build and mini PC deployment. -->

C++ control code for the 2025 engineer robot of Alliance (Nanjing University of Science and Technology), built on the team's ROS 2 framework RMCS. It runs on a mini PC with a USB-linked embedded controller and has separate arm and chassis control. The README says little about the robot itself.

[Repository](https://github.com/YuuuuuQingChi/Alliance25-Engineer) · C++ · Alliance (Nanjing University of Science and Technology) · 2025 · license: GPL-3.0 · last change 2025-08-24

## What you need

- x86-64 computer for development and x86-64 mini PC on the robot
- Any Linux distribution; WSL2 also works for development
- Docker
- VSCode with the Dev Containers extension
- Docker image `qzhhhi/rmcs-develop:latest` (development)
- Docker image `qzhhhi/rmcs-runtime:latest` (robot)
- Embedded controller running `rmcs_slave` firmware (separate repository), USB ID a11c:75f3; README example shows v2.1.2
- On WSL2 only: `usbipd` to pass the USB board through to Linux

## Build and run

1. Run `docker pull qzhhhi/rmcs-develop:latest`, then `git clone --recurse-submodules https://github.com/YuuuuuQingChi/Alliance25-Engineer.git`.
2. Open the cloned folder in VSCode and choose `Dev Containers: Reopen in Container`. Copy `.vscode/settings.default.json` to `.vscode/settings.json`.
3. Run `build-rmcs` in the container terminal. It builds the code under `rmcs_ws`.
4. On the host, not in Docker, add a udev rule for USB vendor `a11c` with `MODE="0666"` (full command in README). Check the board with `lsusb`.
5. For a local run, choose the robot type once with `set-robot <robot-name>`, then run `launch-rmcs`.
6. On the mini PC, pull the runtime image (or copy it over with `docker save` and `docker load`), then run `docker run -d --restart=always --privileged --network=host -v /dev:/dev qzhhhi/rmcs-runtime:latest`.
7. In the development container, run `set-remote <remote-host>`, then `sync-remote`. Wait for `Nothing to do`; the sync keeps running until Ctrl+C.
8. Run `ssh-remote`, then `set-robot <robot-name>` and `service rmcs restart`. View live output with `attach-remote`, or restart and view with `attach-remote -r`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/blob/engineer/README.md) | Short code overview, then development and deployment steps, mostly in Chinese |
| [`rmcs_ws/`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/tree/engineer/rmcs_ws) | ROS 2 workspace with the source. The README names `rmcs_core` as the main package |
| [`.script/`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/tree/engineer/.script) | Development commands such as `build-rmcs` |
| [`.devcontainer/`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/tree/engineer/.devcontainer) | VSCode development container setup |
| [`Dockerfile`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/blob/engineer/Dockerfile) | For building the image yourself instead of pulling it |
| [`.gitmodules`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/blob/engineer/.gitmodules) | Git submodules the clone must include |
| [`.vscode/`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/tree/engineer/.vscode) | Recommended editor settings |
| [`LICENSE`](https://github.com/YuuuuuQingChi/Alliance25-Engineer/blob/engineer/LICENSE) | GPL-3.0 text |

## Good to know

- In `rmcs_core`, `hardware` holds the device wrappers and the finite state machine, `controller` holds the control logic, and `engineer.cpp` assigns hardware interfaces and sends commands. Exact paths are not given.
- Arm and chassis controllers do not interfere with each other. On a mode change, the chassis takes a preset that depends on the arm state.
- The README does not state the arm layout, motor models, wiring, chassis type, control gains or test results. Expect to read the code to adapt it to another robot.
- The README does not give the robot name to pass to `set-robot` for the engineer. Its only example is `set-robot sentry`.
- Deployment step 1 pulls `rmcs-develop`, but the later save and run commands use `rmcs-runtime`. Pull `qzhhhi/rmcs-runtime:latest` for the mini PC.
- The README says to open `./RMCS`, but this clone creates `Alliance25-Engineer`. It also links to guides under `docs/zh-cn/`, and no `docs` folder is in the top-level file list.
- The runtime container serves SSH on TCP port 2022, so keep that port free. RMCS starts with the container once set up.
- `service rmcs attach` opens a GNU screen session. Ctrl+C there stops RMCS; use Ctrl+A then D to leave it running.
- License is GPL-3.0. GitHub shows creation and last change on the same day, 2025-08-24, so there is no sign of later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
