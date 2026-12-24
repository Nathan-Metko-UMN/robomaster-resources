# RCIA SP25 Vision: auto-aim and power rune code, RCIA team, 2025 season

<!-- source: https://github.com/BenmaoNeko/RCIA_SP25_Vision -->
<!-- section: vision/auto-aim -->
<!-- about: RCIA's 2025 auto-aim and power rune code, based on Tongji's open-source stack, with calibration tools, ONNX/OpenVINO models, robot configs and Docker files. -->

Vision code from team RCIA that finds armor plates and the power rune, tracks targets, corrects for trajectory and sends yaw/pitch commands to the gimbal over serial. It builds on Tongji's open-source auto-aim code, with changes made during on-robot tuning. The robot type is not stated.

[Repository](https://github.com/BenmaoNeko/RCIA_SP25_Vision) · C · RCIA (Shenzhen Polytechnic University) · 2025 · license: MIT · last change 2026-07-07

## What you need

- Mini PC on the robot (model not stated)
- Camera and its vendor SDK (model not stated)
- OpenVINO (version not stated)
- OpenCV, used for target candidates and solvePnP
- IMU that supplies a quaternion
- Serial or USB link to the gimbal or control board
- Docker with Compose, for the container route
- ROS2: the `io/` folder has an interface; whether it is required is not stated

## Build and run

1. Check the camera, serial port, model paths and robot parameters in `configs/*.yaml`; `configs/standard3.yaml` and `configs/standard4.yaml` are the commonly used robot configs.
2. Calibrate the camera and the camera-to-gimbal transform with the programs in `calibration/`. A hand-eye calibration shell script also sits in the top folder; its name is partly Chinese and starts with `run_`.
3. Native route: run `./scripts/check_minipc_host.sh` to check the mini PC environment.
4. Native route: start the program with `./scripts/run_minipc_native.sh`.
5. Docker route: run `docker compose up --build standard_mpc`.

## Where things are

| Path | What is there |
|---|---|
| [`src/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/src) | Main programs: standard, standard_mpc, and debug entries for auto-aim and the power rune |
| `tasks/auto_aim/` | Armor plate pipeline: detection, PnP, tracker, EKF, aimer, shooter |
| `tasks/auto_buff/` | Power rune detection, pose solving, prediction and aiming |
| `tasks/omniperception/` | Input of target information from multiple sensing sources |
| [`io/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/io) | Camera, gimbal, serial, IMU and ROS2 interfaces |
| [`configs/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/configs) | Camera parameters, hand-eye transforms, algorithm thresholds, control parameters |
| [`calibration/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/calibration) | Camera, hand-eye and robot-world hand-eye calibration programs |
| [`assets/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/assets) | ONNX and OpenVINO models, calibration images, hand-eye data |
| [`scripts/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/scripts) | Deployment, diagnosis, calibration and experiment scripts |
| [`tools/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/tools) | Shared EKF, math, trajectory, logging, plotting and recording code |
| [`tests/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/tests) | Regression tests and offline checking tools |
| [`docker/`](https://github.com/BenmaoNeko/RCIA_SP25_Vision/tree/main/docker) | Files for mini PC and Docker deployment |

## Good to know

- The README does not list the changes made to Tongji's code, so you would need to compare the two code bases to find them.
- No accuracy, frame rate, latency or hit rate figures are given in the README.
- The README gives no dependency install steps, library versions or manual CMake commands. A `CMakeLists.txt` and a `Dockerfile` are present.
- Target positions go from camera to gimbal frame by the hand-eye transform, then to world frame by the IMU quaternion. This keeps gimbal motion out of the EKF, prediction and trajectory steps.
- Another robot needs its own camera parameters, hand-eye transform, serial settings, model paths and control parameters in `configs/`.
- Included models: `best2-sim.onnx`, `tiny_resnet.onnx`, and OpenVINO files for `yolo11`, `yolov5` and `yolov8`, all in `assets/`. The README does not say which task each one serves.
- `skills/` holds analysis workflows written for the Codex coding assistant. Topics include PnP, a static gimbal, shooting, spinning targets and a 5 m spin case.
- Logs, output files and recordings are kept out of the repository, so the team's match or test recordings are not available there.
- MIT license. The repository was created on 2026-06-23 and last changed on 2026-07-07, although the code is labeled for the 2025 season.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
