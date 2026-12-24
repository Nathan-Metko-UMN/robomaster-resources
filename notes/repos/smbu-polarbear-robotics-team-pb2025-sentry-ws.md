# pb2025_sentry_ws: ROS 2 sentry workspace, PolarBear (Shenzhen MSU-BIT University), 2025

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Top-level ROS 2 Humble workspace for PolarBear's 2025 sentry; imports the serial, vision, navigation, decision and simulation modules and launches the robot stack with one command. -->

Top-level ROS 2 Humble workspace for the PolarBear team's 2025 sentry. It pulls in the serial, vision, navigation, decision and simulation modules and starts the robot modules from one launch file. This repository itself holds only the bringup package, scripts and the dependency list.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws) · Python · Polar bear (Shenzhen MSU-BIT University) · 2025 · license: not stated · last change 2025-11-24 · **[Code tour](../code-tours/smbu-polarbear-robotics-team-pb2025-sentry-ws.md)**

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Ignition Fortress (simulation)
- OpenVINO 2023.3
- small_gicp, built from source, with `libeigen3-dev` and `libomp-dev`
- `git-lfs` and `vcstool2`
- Hikvision industrial camera (inferred from the `hik_camera_ros2_driver` package)
- Livox Mid-360 lidar (inferred from `mid360_user_config.json` and the `/livox/lidar` topic)

## Build and run

1. Install ROS 2 Humble, Ignition Fortress and OpenVINO 2023.3. Clone `https://github.com/koide3/small_gicp.git`, build it with CMake in Release mode and run `sudo make install`.
2. Install the fetch tools: `sudo apt install git-lfs` and `sudo pip install vcstool2`.
3. Clone `https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws.git`, enter it, then run `vcs import --recursive . < dependencies.repos` to fetch all modules.
4. Install ROS dependencies: `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`
5. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release --parallel-workers 10`
6. Source the workspace (`source install/setup.zsh`, or the file for your shell) and edit `src/pb2025_sentry_bringup/params/node_params.yaml`.
7. Start everything: `ros2 launch pb2025_sentry_bringup bringup.launch.py world:=<YOUR_WORLD_NAME> use_rviz:=True`. The world name is the file name of your map and point cloud.
8. To test one module, use its own launch file, for example `ros2 launch pb2025_nav_bringup rm_navigation_reality_launch.py world:=<YOUR_WORLD_NAME> slam:=False`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/main/README.md) | Setup, build, per-module launch commands, map tools and rosbag commands |
| [`dependencies.repos`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/main/dependencies.repos) | List of all module repositories that `vcs import` fetches |
| [`src/pb2025_sentry_bringup/launch/bringup.launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/main/src/pb2025_sentry_bringup/launch/bringup.launch.py) | Main launch file for serial, vision, navigation and behavior tree |
| [`src/pb2025_sentry_bringup/launch/record_rosbag_launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/main/src/pb2025_sentry_bringup/launch/record_rosbag_launch.py) | Launch file for rosbag recording |
| [`src/pb2025_sentry_bringup/params/node_params.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/main/src/pb2025_sentry_bringup/params/node_params.yaml) | Shared parameter file for the modules |
| [`src/pb2025_sentry_bringup/params/camera_info.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/main/src/pb2025_sentry_bringup/params/camera_info.yaml) | Camera calibration file, judging by its name |
| [`src/pb2025_sentry_bringup/params/mid360_user_config.json`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/blob/main/src/pb2025_sentry_bringup/params/mid360_user_config.json) | Mid-360 lidar configuration, judging by its name |
| [`src/pb2025_sentry_bringup/map/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/tree/main/src/pb2025_sentry_bringup/map) | Folder for 2D maps; only a .gitignore is listed |
| [`src/pb2025_sentry_bringup/pcd/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/tree/main/src/pb2025_sentry_bringup/pcd) | Folder for point clouds; only a .gitignore is listed |
| [`script/.templates/`](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_ws/tree/main/script/.templates) | Nine shell script templates for simulation, SLAM, navigation and rosbag recording; hidden folder |

## Good to know

- The algorithm code is not in this repository. The modules come from the repositories in `dependencies.repos`, so check those for quality, documentation and license terms. Update them with `vcs pull ./src`.
- No map or point cloud files are listed here. You need your own pair, with file names that match the `world` argument. The README gives commands to save a map and to convert .pcd to .pgm.
- The README's full launch example sets `world:=<YOUR_PARAMS_FILE>`, but its rosbag playback example uses `world:=<YOUR_WORLD_NAME>`. The first looks like a typo.
- Where a module launch command takes `params_file`, the README asks for an absolute path.
- With `standard_robot_pp_ros2.record_rosbag` set to True, recording starts at the referee system's 5 s countdown and stops at match settlement. `rosbag_recorder.topics` selects the topics.
- The manual record command saves sensor data but no TF. Play back with `--clock`, and launch with `use_sim_time:=True`, `use_robot_state_pub:=True`, `use_hik_camera:=False` and `use_composition:=False`.
- Camera images make rosbags very large. The README suggests dropping the image topics if they are not needed, or lowering the camera frame rate.
- For another robot, expect to replace the camera calibration, lidar configuration, node parameters and maps. The README has no porting guide and does not describe the embedded controller firmware.
- No license is stated. The README gives no onboard computer model and no performance results. Last change: 2025-11-24.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
