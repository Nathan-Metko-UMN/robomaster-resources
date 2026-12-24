# Transistor 2027 infantry auto-aim: C++17 pipeline without ROS 2, plus separate visualizer

<!-- source: https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws -->
<!-- section: vision/auto-aim -->
<!-- about: Transistor's 2027 infantry auto-aim in C++17 without ROS 2: YOLO on OpenVINO, EKF prediction, fire control, a shared-memory visualizer, and a test video for running without hardware. -->

Auto-aim program for team Transistor's 2027 infantry robot. It detects armor plates with YOLO, solves 3D position, predicts rotating targets with an EKF, computes fire control and sends gimbal commands. It has a real-robot mode and a video replay mode; the README gives no hit-rate results.

[Repository](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws) · C++ · Transistor (Beihang University) · 2027 · license: not stated · last change 2026-08-26

## What you need

- Ubuntu 22.04 x86_64; Intel hybrid CPU assumed in the core pinning advice
- OpenVINO 2024 Runtime (example version 2024.6.0), found through pkg-config
- Sophus 1.22.10 and g2o, both built from source
- apt: OpenCV, Eigen3, fmt, spdlog, yaml-cpp, nlohmann-json, TBB, libudev, SuiteSparse, FFmpeg
- Hikvision GigE camera for real use; its SDK library is included in `io/camera/lib/`
- Serial link to the embedded controller at `/dev/ttyACM*`; user must be in the `dialout` group
- Optional: Ceres, for the torque command channel
- Optional: ROS 2, only for the bridge in `io/ros2/`

## Build and run

1. Run `./setup.sh` to install or check dependencies and build. For a manual build, install the dependencies first, then do the next step.
2. `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release` then `cmake --build build -j$(nproc)`
3. Run `./scripts/cpu_topology.sh`, then set `cpu_pinning` and `RP24_YOLO_infer_threads` in the YAML file in `configs/` from its suggestions.
4. Test without hardware, from the repository root: `./build/infantry_debug configs/infantry_video.yaml`
5. In a second terminal, open the debug windows: `./build/visualizer configs/infantry_video.yaml` (add `-headless` for statistics only)
6. For the robot, set the computer's network card to `192.168.10.25/24`; the camera is at `192.168.10.10`.
7. Add serial permission with `sudo usermod -aG dialout $USER`, then log in again.
8. Start on the robot: `./build/infantry configs/infantry.yaml`

## Where things are

| Path | What is there |
|---|---|
| [`configs/`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/tree/main/configs) | YAML settings: `infantry.yaml` for the robot, `infantry_video.yaml` for video replay |
| [`users/`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/tree/main/users) | Sources of the three programs: infantry, infantry_debug, visualizer |
| [`tasks/`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/tree/main/tasks) | Detection, tracking, classification, 3D solving, prediction, fire control, debug output |
| `tasks/auto_aim/EKF/` | SuperPowerEKF prediction: filter, target, tracker, predictor |
| `tasks/auto_aim/predictor/` | TargetManager (target life cycle) and the PredictorMain step interface |
| [`io/`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/tree/main/io) | Camera, serial port, watchdog, shared memory and optional ROS 2 bridge |
| [`TorqueController/`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/tree/main/TorqueController) | Included copy of the torque control code, used by the torque command channel |
| [`assets/`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/tree/main/assets) | YOLO models and test video |
| `scripts/cpu_topology.sh` | Finds P-cores and E-cores and suggests pinning values |
| [`tools/`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/tree/main/tools) | Logging, math and CPU pinning helpers |
| [`setup.sh`](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws/blob/main/setup.sh) | Dependency install and build in one step |

## Good to know

- Four asynchronous stages: YOLO detection, 3D solve, prediction and fire control, visualization and logging. Each frame carries its source timestamp, so the EKF time step stays correct when replay runs faster than real time.
- TargetManager tracks targets through detecting, tracking, temporarily lost, lost and switching states. The EKF is set up for rotating four-plate targets. The older RotationMotionModel is no longer in the build.
- Set CPU pinning per computer. With `enabled: true`, OpenVINO threads inherit the E-core mask and inference slows sharply. Use `enabled: false`, `yolo_core_type: "pcore"`, `yolo_enable_cpu_pinning: true`, and `RP24_YOLO_infer_threads` equal to the physical P-core count.
- On the authors' machine the pipeline ran at about 70 fps; the visualizer showed about 69 fps headless and 48 fps with windows open. It drops old frames and shows the newest, so a low display rate does not mean slow auto-aim.
- The sample timing report lists 12.4 ms for YOLO inference, 38.6 ms waiting for inference, 89.4 ms total and 11.2 FPS. It shows the log format and does not match the 70 fps figure, so do not treat it as a benchmark.
- The input queue (`in_q`) should stay at 0 to 1. A value that stays above 3 to 4 means frames are piling up and latency is growing. Keep `frame_rate` at or below what the pipeline can process.
- Publishing debug frames through shared memory costs about 0.5 to 1 ms per frame, and almost nothing when the visualizer is not running. `visualizer.shm_key` must match in both processes.
- The README points to `DEPLOY.md` for camera network setup, but that file is not in the top-level list. The README also does not describe the serial protocol, camera calibration or model training.
- No license is stated. The repository was created on 2026-08-25 and last changed on 2026-08-26, so there is little public history.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
