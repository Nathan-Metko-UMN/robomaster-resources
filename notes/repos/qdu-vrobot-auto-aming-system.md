# QDU-VRobot vision_dev: ROS 2 Humble auto-aim system with simulation and calibration tools

<!-- source: https://github.com/QDU-VRobot/AUTO-Aming-system -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble auto-aim workspace from QDU-VRobot with light-bar or YOLO detection, EKF tracking, trajectory solving, UART link, simulation, video replay and calibration tools. -->

Auto-aim workspace for the onboard computer by QDU-VRobot (Qingdao University). It covers camera input, armor plate detection, target tracking, trajectory solving, fire decision and UART link to the embedded controller. Adaptable to different robots; also runs without hardware or from recorded video.

[Repository](https://github.com/QDU-VRobot/AUTO-Aming-system) · C++ · WEILAI (Qingdao University) · license: GPL-3.0 · last change 2026-05-15

## What you need

- Ubuntu 22.04
- ROS 2 Humble with `colcon` and `rosdep`
- Hikvision or MindVision industrial camera and its SDK (for live use)
- Embedded controller connected by UART through LibXR; the README example uses `/dev/ttyACM0`
- `git-lfs`, only for test videos, models and replay data
- Optional: Foxglove Bridge for visualization
- Optional YOLO path on Jetson Orin: TensorRT 10.3, CUDA 12.6 (supports up to GCC 13 / Clang 17)

## Build and run

1. Clone with submodules: `git clone https://github.com/QDU-VRobot/vision_dev.git --recursive`, then `cd vision_dev`. If submodules are missing: `git submodule update --init --recursive`.
2. Install dependencies: `rosdep install --from-paths src --ignore-src -r -y`. Set up the camera SDK as its camera package requires.
3. Build: `colcon build --symlink-install`, then `source install/setup.bash` (source again in every new terminal).
4. Try it without hardware: `ros2 launch rm_vision_bringup no_hardware.launch.py`.
5. View data: `ros2 launch foxglove_bridge foxglove_bridge_launch.xml port:=8765`, then connect Foxglove to `ws://localhost:8765`.
6. Calibrate the camera with `ros2 run camera_calibration cameracalibrator` (README example: 11x8 inner corners, 0.02 m squares) and write the intrinsics into the `rm_vision_bringup` config.
7. Hand-eye calibration: `ros2 launch rm_hand_eye_calibrate hand_eye_calibrate.launch.py`, then call the services `/rm_hand_eye/capture`, `/rm_hand_eye/solve` and `/rm_hand_eye/reset`.
8. Run on a robot: `sudo chmod 777 /dev/ttyACM0`, then `ros2 launch rm_vision_bringup vision_bringup.launch.py robot:=<robot_type>`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/QDU-VRobot/AUTO-Aming-system/blob/Observation-of-the-whole-vehicle/readme.md) | Overview, node diagram, package table, build, launch, calibration and model conversion commands (Chinese) |
| `docs/architecture/README.md` | System architecture; `node-graph.md` beside it shows node communication |
| `docs/interfaces/topics.md` | List of ROS topics |
| `docs/packages/README.md` | Details of each package |
| `docs/guide/prerequisites.md` | Dependencies and build |
| `docs/workflow/live-run.md` | Procedure for running on a real robot |
| `docs/workflow/simulation.md` | Simulation procedure; `video-replay.md` beside it covers recorded video |
| `docs/workflow/tuning.md` | Parameter tuning procedure |
| [`src/`](https://github.com/QDU-VRobot/AUTO-Aming-system/tree/Observation-of-the-whole-vehicle/src) | ROS 2 packages, including detector, tracker, trajectory, serial driver, simulator and bringup |
| `src/rm_hand_eye_calibrate/README.md` | Hand-eye calibration parameters |
| [`cameracalibrator.sh`](https://github.com/QDU-VRobot/AUTO-Aming-system/blob/Observation-of-the-whole-vehicle/cameracalibrator.sh) | Script at the top level; by its name, for camera calibration |

## Good to know

- Data flow: camera to `armor_detector` to `armor_tracker` to `planning_trajectory` to `rm_serial_driver`. The serial driver also publishes gimbal state on `/joint_states`, which feeds the TF tree.
- Detection can use classic light bars plus number classification, or YOLO. An EKF tracks the whole-robot center, a single armor plate or an outpost. Trajectory is solved analytically or from a lookup table.
- For another robot, set measured gimbal, camera, barrel and optical-axis frames in `rm_gimbal_description`, then check TF. Kalman variance estimate: `((diff / 4) ^ 2) / stable` (diff = max minus min while slowly swinging the barrel; stable = value at rest).
- Time sync check: move your robot while the target stays still. If the target position swings widely, adjust `time_offset`. The team's goal is to keep `position.x` variation within 0.04 (no unit given).
- The team advises comparing PnP distance with real distance at 1.5, 3, 5 and 7 m after calibration. The README gives no measured accuracy, hit rate, latency or frame rate.
- YOLO on TensorRT: convert OpenVINO IR to ONNX, repair it with `fix_model.py`, then build the engine on the target device with `trtexec`. Direct keypoint, class and confidence output through `EfficientNMS_TRT` works only with TensorRT.
- The clone command points to `QDU-VRobot/vision_dev`, not this repository's name. Test assets are in a separate repository, `QDU-VRobot/test_assets`, cloned over SSH. Whether either is publicly accessible was not checked.
- The README does not list valid `robot:=` values, the serial packet format or matching embedded firmware. Look in `docs/` and `src/`. No season is stated.
- License is GPL-3.0: if you distribute a modified version, its source must be offered under the same license. `master` is the stable branch and `dev` is for development.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
