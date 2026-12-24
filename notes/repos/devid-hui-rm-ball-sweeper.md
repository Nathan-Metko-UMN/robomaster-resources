# RM-ball-sweeper: autonomous 17 mm projectile sweeper car (in development, 2027 season)

<!-- source: https://github.com/Devid-hui/RM-ball-sweeper -->
<!-- section: tools/other -->
<!-- about: In-development mecanum car that finds leftover 17 mm projectiles with YOLO, locates itself from a wall AprilTag and pushes them to a drop zone, with host code and OpenRF1 firmware. -->

Software and firmware for a small mecanum car that finds leftover 17 mm projectiles on a RoboMaster field with YOLO, pushes them with a front fork and drops them near a wall AprilTag. Published by GitHub user Devid-hui; team not stated. Early stage: field acceptance steps are described, but no full-run results are given.

[Repository](https://github.com/Devid-hui/RM-ball-sweeper) · C · 2027 · license: MIT · last change 2026-12-09

## What you need

- ROCK 4D (RK3576) onboard computer running Ubuntu
- OpenRF1 motor control board, linked by CH340 USB serial to its MV port
- HikRobot USB3 industrial camera (theirs: 3.37 mm F2.8 lens, run at 1440x1080) and the HikRobot SDK
- Mecanum chassis with 60 mm wheels and wheel encoders (default 4680 counts/rev)
- Printed AprilTag tag36h11, ID 0, about 100 mm, on the wall
- C++17 compiler, CMake (3.18+ for live detection), pybind11, Python dev headers
- NumPy, ONNX Runtime, OpenCV with `aruco.ArucoDetector`; libfmt and libspdlog for the camera
- PyUSB for CH340, or pyserial for a system serial port
- Optional debugging: ROS 2 Lyrical and Foxglove bridge

## Build and run

1. Build for image replay: `cmake -S . -B build-collector -DBALL_BUILD_CAPTURE=OFF -DBALL_BUILD_RUNTIME=ON -DPython3_EXECUTABLE="$(command -v python3)"`, then `cmake --build build-collector -j2`.
2. Replay without hardware: `BALL_COLLECTOR_BUILD_DIR="$PWD/build-collector" tools/run_collector.sh --images test/picture/*.jpg --vision onnx-ground --follow-ball`. Drop `--follow-ball` for the full sweep.
3. On the ROCK 4D, configure `build-hik` with the same options plus `-DBALL_WITH_HIKROBOT=ON -DBALL_BUILD_YOLO_CAMERA=ON`, then `cmake --build build-hik -j2`.
4. Preview with the camera, no wheel commands: `tools/run_collector.sh --serial DA6415777 --frames 60`. Use your own camera serial and check `balls_m`, `tag_pose` and `wheels`.
5. Flash the C26 firmware patch as described in `firmware/openrf1/README.md`. With wheels off the ground, verify that the car stops after about 500 ms without commands.
6. Check the serial link with zero wheel speeds: `python3 tools/check_openrf1_uart.py --port ch340 --factory-car`.
7. Copy `configs/collector.json`, enter measured geometry, wheel order and encoder signs, then set `drive_calibrated` and `c26_watchdog_verified` to `true` once each check passes.
8. Drive one-ball following first: `tools/run_collector.sh --serial DA6415777 --drive --config /path/to/vehicle.json --follow-ball`. Then remove `--follow-ball` for the full task.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Devid-hui/RM-ball-sweeper/blob/main/README.md) | Main guide: modes, parameters, calibration, ROS 2 debugging |
| [`BUILD_AND_RUN.md`](https://github.com/Devid-hui/RM-ball-sweeper/blob/main/BUILD_AND_RUN.md) | Build, run and debug commands |
| `tasks/ball_collect/` | Sweep, follow and push logic; `openrf1.py` sends wheel speeds and estimates heading |
| `tasks/ball_detect/` | CPU YOLO detection (`detect_cpu.py`) and ground position (`ground_position.py`) |
| `io/chassis/` | Body velocity interface and mecanum kinematics in C++ |
| `io/hikrobot/` | HikRobot camera driver taken from an earlier RoboMaster codebase |
| `firmware/openrf1/README.md` | Firmware versions, C26 patch, wheel order and single-wheel test record |
| `configs/collector.json` | Default task and field parameters for preview and tests |
| `configs/collector.rock4d.json` | Copy of the real car's configuration, synced 2026-12-06 |
| `configs/hikrobot_DA6415777.yaml` | Camera intrinsics and mounting pose |
| [`tools/`](https://github.com/Devid-hui/RM-ball-sweeper/tree/main/tools) | Launch script, serial check, camera calibration, AprilTag pose tool |
| [`test/`](https://github.com/Devid-hui/RM-ball-sweeper/tree/main/test) | Unit tests and sample pictures for replay |

## Good to know

- The car sweeps lanes facing the wall tag, moves behind a ball, pushes it to the drop zone, backs off, turns 90 degrees, then turns back and resumes. If the tag is lost while pushing or reversing, it stops.
- Default follow, approach and push speeds are 0.05 m/s. In one test a 0.10 m/s wheel command gave only about 0.0244 m/s of real car speed, so `c26_command_scale` and the speed limits need checking on the ground.
- Detector test on a Mac M1 Pro (4 threads, 45 labeled images): `full` averaged 44.34 ms with 180 correct and 41 false detections; `floor-roi` 37.17 ms with 177 and 53. RK3576 frame rate and temperature are not measured.
- Ball position comes from projecting the box center onto a plane 8.5 mm above the floor. Valid range defaults to 1 m, so camera height and angles must be measured on the car.
- The camera matrix was reused from another robot's config with the same camera serial, and its original calibration resolution is unknown. Recalibrate with `tools/calibrate_ball_camera.py` before trusting positions.
- For another car, change wheel radius, wheelbase, track, fork size, lane coordinates, drop zone, tag size, wheel order and signs. Kinematics assume an X-type roller layout.
- The main loop must send wheel commands faster than the firmware's timeout of about 500 ms. Slow detection or serial waits will make the chassis stop.
- The `releases` log value counts completed drop sequences, not balls. The number left in the zone must be counted by hand.
- MIT license. The README names no CAD files, parts list or detector training steps. `HANDOFF.md`, `proposal.docx` and a progress spreadsheet are in the top level but were not read for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
