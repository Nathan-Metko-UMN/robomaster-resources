# Transistor RM2027 infantry auto-aim: C++17 pipeline without ROS 2 (season 2027)

<!-- source: https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws -->
<!-- section: vision/auto-aim -->
<!-- about: Infantry auto-aim for the 2027 season in C++17 without ROS 2: YOLO on OpenVINO, 3D solving, EKF prediction, fire control, a shared-memory viewer and video replay. -->

Auto-aim software for an infantry robot, by a team called Transistor (university not stated). It detects armor plates with YOLO on OpenVINO, solves 3D position, predicts spinning targets with an EKF, and sends gimbal commands. It can be tested on a bundled video without hardware.

[Repository](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws) · C++ · 2027 · license: not stated · last change 2026-08-29 · **[Code tour](../code-tours/zsj2007-transistor-rm2027-algorithm-visual-ws.md)**

## What you need

- Ubuntu 22.04 x86_64 computer; tuning notes assume an Intel CPU with P and E cores
- OpenVINO 2024 Runtime (2024.6.0 is the example version), found through pkg-config
- Sophus 1.22.10 and g2o, both built from source
- apt packages: OpenCV, Eigen3, fmt, spdlog, yaml-cpp, nlohmann-json, TBB, libudev, SuiteSparse, FFmpeg
- Hikrobot GigE camera for real use; its library is included in the repository
- Serial link to the embedded controller on `/dev/ttyACM*`, with the user in the `dialout` group
- Optional: Ceres, only for the torque command channel
- Optional: ROS 2, only for the bridge in `io/ros2/`

## Build and run

1. Run `./setup.sh` from the repository root to install or check dependencies and compile.
2. Or, after installing dependencies by hand, build with `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release` and `cmake --build build -j$(nproc)`.
3. Test without hardware: `./build/infantry_debug configs/infantry_video.yaml`. It loops a bundled video and continues if no serial port is found.
4. In a second terminal, start the viewer with the same config: `./build/visualizer configs/infantry_video.yaml`. Add `-headless` for statistics without windows.
5. Run `./scripts/cpu_topology.sh` on each computer and copy its suggestions into `cpu_pinning` in the YAML files.
6. In `cpu_pinning`, set `enabled: false`, `yolo_core_type: "pcore"` and `yolo_enable_cpu_pinning: true`. Set `RP24_YOLO_infer_threads` to the number of physical P cores.
7. For the robot, set the computer's network card to `192.168.10.25/24` and the camera to `192.168.10.10`.
8. Start the robot program from the repository root: `./build/infantry configs/infantry.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`configs/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/configs) | YAML settings: `infantry.yaml` for the robot, `infantry_video.yaml` for video replay |
| [`users/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/users) | Entry points for `infantry`, `infantry_debug` and `visualizer` |
| [`tasks/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/tasks) | Detection, classification, tracking, 3D solving, prediction, fire control and debug output |
| `tasks/auto_aim/EKF/` | SuperPowerEKF prediction: filter, target, tracker and predictor |
| `tasks/auto_aim/predictor/` | TargetManager (target life cycle) and PredictorMain (step interface) |
| [`io/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/io) | Camera, serial port, watchdog and shared memory; publishes each frame with its source timestamp |
| [`assets/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/assets) | YOLO model and test video |
| [`TorqueController/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/TorqueController) | Bundled torque control code for the optional torque channel |
| [`tools/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/tools) | Logging, math and CPU pinning helpers |
| [`scripts/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/main/scripts) | `cpu_topology.sh`, which identifies P and E cores and suggests settings |
| [`setup.sh`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/blob/main/setup.sh) | One-step dependency install and build |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the authors before copying code.
- Each frame carries its source timestamp, and the EKF computes its time step from it. Video replay faster than real time therefore still predicts at the source frame rate.
- Debug images go to a separate viewer process through System V shared memory, replacing the ROS topics of the team's 2026 version. Both processes need the same `shm_key` (default `0x0251`).
- On the authors' machine the pipeline ran at about 70 fps. The viewer showed about 69 fps headless and 48 fps with windows open; it drops old frames and shows the newest.
- Input queue depth `in_q` in the log should stay at 0 to 1. If it stays above 3 to 4, delay is growing; lower `frame_rate`. The sample log shows 12.4 ms YOLO inference, 38.6 ms queue wait and 89.4 ms total; it is not a benchmark.
- Do not copy the CPU pinning settings between computers. With `enabled: true`, inference threads inherit the E-core mask and slow down sharply, even if `pcore` is selected.
- The older RotationMotionModel predictor was removed from the build, but the viewer still has a window named for it.
- The README links to `DEPLOY.md` for camera network setup, but that file is not in the top-level listing.
- The README gives no hit rate, serial protocol, camera model, calibration steps or model training steps. A team with another robot must work these out from the code and configs.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
