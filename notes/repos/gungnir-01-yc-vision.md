# YC_vision: infantry and sentry auto-aim, Y-Crane, Wuhan Donghu University

<!-- source: https://github.com/Gungnir-01/YC_vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 and OpenCV auto-aim for infantry and sentry with classical armor plate detection, mock hardware for offline runs, and Hikvision camera support; not yet validated on a robot. -->

C++17 auto-aim program shared by infantry and sentry, written by the Y-Crane team in its first year. It finds armor plates by classical thresholding, tracks one target and sends gimbal commands. Stage one works on mock and recorded input; on-robot calibration and hit-rate tests are still to do.

[Repository](https://github.com/Gungnir-01/YC_vision) · C++ · Y-Crane (Wuhan Donghu University) · license: not stated · last change 2026-12-24

## What you need

- Linux or WSL2; developed on Ubuntu 24.04.5 x86_64
- GCC 9 or newer (tested 13.3.0), CMake 3.16 or newer (tested 3.28.3)
- OpenCV 4.5 or newer (tested 4.6.0); Eigen, yaml-cpp, fmt and spdlog are not needed
- No hardware for mock runs
- Real camera: Hikvision MV-CS016-10UC (1440x1080, USB3) with 6 mm MVL-HF0628M-6MPE lens, or a USB V4L2 camera
- Hikvision MVS SDK for Linux, 5.x advised, 4.6.1 or newer as minimum advice, default path /opt/MVS
- Native Ubuntu 22.04 or 24.04 NUC advised for real camera use
- Embedded controller that speaks the Tongji SP serial protocol (infantry) or WDU Seasky over USB (sentry)
- Sentry attitude source: the embedded controller's C board, or a Damiao IMU

## Build and run

1. Check the environment: `./scripts/check_env.sh` should end with `RESULT: PASS`.
2. Build: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j"$(nproc)"`. Add `-DMVS_SDK_ROOT=/opt/MVS` to the first command for the Hikvision camera.
3. Run the automatic tests: `ctest --test-dir build --output-on-failure`.
4. Run without hardware: `./build/infantry_main configs/infantry.yaml --frames=600` or `./build/sentry_main configs/sentry.yaml --frames=600`. Add `--display` for the debug window.
5. Replay your own video through the full chain: `./build/auto_aim_offline_test configs/infantry_hik.yaml data/test.avi 300`. `data/` is gitignored, and the replay assumes the gimbal did not move.
6. Calibrate: capture boards with `./build/camera_snapshot_test configs/sentry_hik.yaml data/calibration/images board`, use `calibrate_camera.py` in `tools/calibration/`, then update `transform` in the config.
7. Connect the robot: set `gimbal.mock: false`, `gimbal.port`, `baud` and `gimbal.protocol` (`sp` or `seasky`). Set `aimer.auto_fire: false` until gimbal directions are confirmed.
8. Run with the Hikvision camera: `export LD_LIBRARY_PATH=/opt/MVS/lib/64:$LD_LIBRARY_PATH`, then `./build/sentry_main configs/sentry_hik.yaml --frames=300`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Gungnir-01/YC_vision/blob/main/README.md) | Setup, serial frame tables, coordinate conventions, config keys and limits, in Chinese |
| [`src/`](https://github.com/Gungnir-01/YC_vision/tree/main/src) | Entry points `infantry_main.cpp` and `sentry_main.cpp`, plus the debug window |
| `tasks/auto_aim/` | Detector, PnP solver, tracker, EKF target model and aimer; start with `detector.cpp` |
| [`io/`](https://github.com/Gungnir-01/YC_vision/tree/main/io) | Cameras, serial port, IMU, and the SP and Seasky gimbal protocols |
| [`configs/`](https://github.com/Gungnir-01/YC_vision/tree/main/configs) | YAML files for mock, Hikvision (`_hik`) and WSL bridge (`_winbridge`) runs |
| [`tools/`](https://github.com/Gungnir-01/YC_vision/tree/main/tools) | YAML parser, logger, math, EKF, trajectory and CRC code |
| `tools/calibration/` | ChArUco board generator and camera calibration script |
| `tools/wsl_camera_bridge/` | Windows script that sends camera frames to WSL over TCP |
| [`tests/`](https://github.com/Gungnir-01/YC_vision/tree/main/tests) | Unit, pipeline, serial link and video replay tests, plus recording tools |
| [`docs/`](https://github.com/Gungnir-01/YC_vision/tree/main/docs) | Guides to calibration, drag model, tuning, MVS SDK setup and sentry serial link |
| `assets/targets/` | Printable and on-screen armor plate targets for testing without real plates |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/Gungnir-01/YC_vision/blob/main/THIRD_PARTY_NOTICES.md) | MIT license and copyright notice for the Tongji code it draws on |

## Good to know

- The four-layer layout and many modules follow TongjiSuperPower/sp_vision_25 (MIT). No license is stated for YC_vision itself, so ask the authors before reusing their code.
- Synthetic 120-frame test: 100% detection, 0.104 px reprojection error, 0.36% relative distance error. Tongji demo video, 200 frames: 92.5% detection, 3.17 px, about 200 fps. The authors say these do not represent hit rate on a robot.
- Not implemented: number or robot-type classification, neural detection, whole-robot rotation and plate switching, parallel multi-target tracking, MindVision cameras. The tracked point jumps when the visible plate changes.
- Camera intrinsics and camera-to-gimbal transforms in the configs are placeholders. Recalibrate them for your robot, and measure the drag coefficient, muzzle speed and barrel offset.
- The sentry's embedded controller currently acts only on yaw increments. Pitch and fire fields are sent but not yet used there. If the target is lost, it holds the last yaw target and does not return to manual by itself.
- SP and Seasky differ in framing, CRC and angle units (SP radians, Seasky degrees) and cannot be mixed. Seasky accepts only `relative` angle mode. Check every field with your embedded control group.
- Infantry has no IMU input, so chassis rotation is not compensated. The sentry tracks in world coordinates using IMU attitude.
- Direct USB forwarding of the Hikvision camera into WSL failed (`0x80000301`); the `winbridge` route received 120 fps. The README lists the UVC camera, serial gimbal and Damiao IMU as only compile- or interface-checked. NUC capture and calibration are still to be done.
- `auto_fire` is on by default. Fire is sent only when the target was seen in the current frame, the trajectory is solvable and the angle is within tolerance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
