# pb2025_infantry_ws: PolarBear infantry ROS 2 workspace, Shenzhen MSU-BIT University, 2025

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble workspace that fetches, builds and launches the PolarBear team's 2025 infantry camera, serial and vision packages. -->

Top-level ROS 2 Humble workspace for the PolarBear team's 2025 infantry robot. It pulls in the camera driver, serial link and vision packages and starts them with one launch file. Most of the code lives in other repositories listed in `dependencies.repos`.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws) · Python · Polar bear (Shenzhen MSU-BIT University) · 2025 · license: not stated · last change 2025-04-09

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- OpenVINO 2023.3
- `git-lfs` and `vcstool2`
- Hikvision industrial camera (driver package `hik_camera_ros2_driver`; model not stated)
- Embedded controller on a serial link that works with `standard_robot_pp_ros2` (board not stated)

## Build and run

1. Install ROS 2 Humble and OpenVINO 2023.3, then run `sudo apt install git-lfs` and `sudo pip install vcstool2`.
2. Run `git clone https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws.git`, then `cd pb2025_infantry_ws`.
3. Fetch all packages: `vcs import --recursive . < dependencies.repos`. Update them later with `vcs pull ./src`.
4. Install dependencies: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`.
5. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release --parallel-workers 10`.
6. Source the workspace (`source install/setup.zsh`, or the `.bash` file) and edit `src/pb2025_infantry_bringup/params/node_params.yaml`.
7. Start serial and vision: `ros2 launch pb2025_infantry_bringup bringup.launch.py detector:=opencv use_rviz:=True`.
8. To replay a recording, run `ros2 bag play <YOUR_ROSBAG>.bag --clock` and launch bringup with `use_composition:=False use_sim_time:=True use_hik_camera:=False use_robot_state_pub:=True`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws/blob/main/README.md) | Setup, build, launch, debugging and rosbag commands (text partly in Chinese) |
| [`dependencies.repos`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws/blob/main/dependencies.repos) | List of the repositories that `vcs import` downloads |
| `src/pb2025_infantry_bringup/params/node_params.yaml` | Parameters for the serial and vision nodes; edit this first |
| [`src/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws/tree/main/src) | ROS 2 packages, including `pb2025_infantry_bringup` |
| [`Dockerfile`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_infantry_ws/blob/main/Dockerfile) | Container build file; the README does not explain how to use it |

## Good to know

- No license is stated, so ask the team about reuse terms. The imported repositories may have their own licenses.
- With `--symlink-install`, changes to launch and YAML files need only a restart, not a rebuild.
- Each part can be launched alone for debugging: `hik_camera_ros2_driver`, `standard_robot_pp_ros2` and `pb2025_vision_bringup`. Pass `params_file:=` with an absolute path.
- Setting `standard_robot_pp_ros2.record_rosbag` to `True` records automatically: it starts at the referee system's 5 s countdown and stops at match settlement. Choose topics in `rosbag_recorder.topics`.
- Camera images make rosbags very large. The README advises lowering the camera frame rate, or leaving out the image and camera info topics if you do not need them.
- The manual recording command saves sensor data without TF. Set `use_robot_state_pub:=True` on replay so TF is rebuilt from the joint states.
- `ros2 run teleop_gimbal_keyboard teleop_gimbal_keyboard` moves the gimbal from the keyboard for testing.
- The README gives no wiring, serial protocol, embedded controller firmware, camera calibration steps, onboard computer model or measured auto-aim results.
- The last change was 2025-04-09, during the 2025 season. Check the team's GitHub organization for newer work.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
