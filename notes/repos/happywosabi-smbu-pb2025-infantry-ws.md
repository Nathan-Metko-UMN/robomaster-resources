# pb2025_infantry_ws: ROS 2 infantry auto-aim workspace, SMBU PolarBear, season 2025

<!-- source: https://github.com/happywosabi/SMBU_pb2025_infantry_ws -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble auto-aim workspace for the SMBU PolarBear 2025 infantry, with OpenCV and OpenVINO detectors, EKF tracker, trajectory solver, serial link and a Chinese beginner manual. -->

ROS 2 Humble workspace that runs auto-aim on an infantry robot: Hikvision camera driver, three armor plate detectors, EKF tracker, trajectory compensation and serial link to the embedded controller. Written by SMBU PolarBear; this copy sits on a personal account and comes with a long beginner manual.

[Repository](https://github.com/happywosabi/SMBU_pb2025_infantry_ws) · C++ · Polar bear (Shenzhen MSU-BIT University) · 2025 · license: not stated · last change 2025-11-19

## What you need

- Ubuntu 22.04 LTS with ROS 2 Humble (desktop install)
- Intel Core i5 or better (i7+ advised), 8 GB RAM minimum (16 GB+ advised), 20 GB free disk
- Hikvision industrial camera and its MVS SDK; configured for 165 Hz, 1500 us exposure, gain 12 dB
- Embedded controller running StandardRobot++ on serial port `/dev/ttyACM0` at 115200 baud
- OpenCV
- OpenVINO 2023.3, only for the neural network detector and adaptive mode; Intel GPU optional
- colcon, rosdep, vcstool, git-lfs

## Build and run

1. Clone the workspace. The manual's clone command points to the team repository `SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws`, not to this personal copy.
2. In the workspace root, fetch dependencies: `vcs import --recursive . < dependencies.repos`, then `git lfs install` and `git lfs pull`.
3. Install ROS packages: `sudo rosdep init` (first time only), `rosdep update`, then `rosdep install -r --from-paths src --ignore-src --rosdistro humble -y`.
4. Optional, for OpenVINO: `chmod +x install_openvino.sh`, run `./install_openvino.sh`, then check it with `source test_openvino.sh`. Details are in `QUICKSTART_OPENVINO.md`.
5. Set serial permissions once: run `create_udev_rules.sh` in `src/standard_robot_pp_ros2/script`, then replug the USB device.
6. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release --parallel-workers 10`, then `source install/setup.bash`. Use fewer workers if memory runs out.
7. Put your camera calibration in `camera_info.yaml` and your settings in `node_params.yaml`, both in `src/pb2025_infantry_bringup/params/`.
8. Start: `ros2 launch pb2025_infantry_bringup bringup.launch.py detector:=opencv use_rviz:=True`. `detector` also takes `openvino` or `adaptive`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/happywosabi/SMBU_pb2025_infantry_ws/blob/main/README.md) | Main manual in Chinese: nodes, topics, parameters, install, run, debugging, FAQ |
| `src/pb2025_infantry_bringup/` | Main launch files and parameters, including `params/node_params.yaml` and `params/camera_info.yaml` |
| `src/pb2025_rm_vision/armor_detector_opencv/` | Classical detector: color threshold, light bar pairing, SVM number classifier, PnP |
| `src/pb2025_rm_vision/armor_detector_openvino/` | YOLO-style ONNX detector run through OpenVINO, default model `opt-1208-001.onnx` |
| `src/pb2025_rm_vision/adaptive_detector/` | Experimental node that switches between the two detectors by lighting and missed detections |
| `src/pb2025_rm_vision/armor_tracker/` | EKF tracker for target center, velocity, yaw, yaw rate and armor radius |
| `src/pb2025_rm_vision/projectile_motion/` | Target prediction, armor plate choice, trajectory solver, gimbal and fire commands |
| `src/standard_robot_pp_ros2/` | Serial driver with CRC-checked frames, plus the gimbal manager node |
| `src/dependencies/hik_camera_ros2_driver/` | Hikvision camera driver for ROS 2 |
| `src/pb2025_robot_description/` | Robot URDF model used for the coordinate transforms |
| `src/tools/rosbag2_composable_recorder/` | Rosbag recorder started and stopped through ROS services |
| [`QUICKSTART_OPENVINO.md`](https://github.com/happywosabi/SMBU_pb2025_infantry_ws/blob/main/QUICKSTART_OPENVINO.md) | OpenVINO setup steps |

## Good to know

- Detector figures from the manual: OpenCV about 5 ms latency and 100 Hz; OpenVINO about 15 ms and 40 Hz but better in difficult light. No test hardware or hit rate is given in the text read.
- Adaptive mode publishes OpenCV results at once and samples OpenVINO at 5 to 20 Hz, up to 50 Hz when OpenCV keeps missing. The manual claims about 100 Hz and 10 ms. It recommends this mode but also labels it experimental.
- The OpenVINO detector's `debug_mode` is documented as buggy in this version; keep it `false`.
- The trajectory solver defaults to `gravity`, which ignores drag. Set `solver_type` to `gaf` for the iterative drag model; the listed friction coefficient is 0.001.
- For another robot, change the URDF, camera calibration, `initial_speed` (20 m/s listed), `offset_pitch`, `offset_yaw` and `offset_time` (0.1 s listed). The embedded side must speak the same serial protocol.
- It can be tested without a robot: play a rosbag with `--clock` and launch with `use_sim_time:=True use_hik_camera:=False use_robot_state_pub:=True`. The manual does not mention a sample bag in the part read.
- With `record_rosbag: true`, recording starts at the referee system's 5 second countdown and stops at match end. It is off by default.
- No license is stated, so reuse terms are unclear. The repository was created 2025-11-18 and last changed 2025-11-19; check the team repository named in the clone command for the original.
- The README text supplied for this note was cut in the rosbag section, so the debugging, visualization and FAQ chapters were not read. The source code was not checked either.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
