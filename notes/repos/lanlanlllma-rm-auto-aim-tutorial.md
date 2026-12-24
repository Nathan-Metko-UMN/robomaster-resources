# rm_auto_aim_tutorial: ROS 2 auto-aim workspace with a setup guide (RM_AUTO_AIM 2024)

<!-- source: https://github.com/lanlanlllma/rm_auto_aim_tutorial -->
<!-- section: vision/tutorials -->
<!-- about: C++ ROS 2 Jazzy auto-aim workspace with a guide to install, build, run on a recorded video and view armor plate detections in Foxglove. -->

C++ auto-aim workspace for ROS 2, published by GitHub user lanlanlllma (team not stated), with a guide from installing ROS 2 to detecting armor plates in a recorded video and viewing the results in Foxglove. It covers deployment only; the algorithms and use on a real robot are not explained.

[Repository](https://github.com/lanlanlllma/rm_auto_aim_tutorial) · C++ · 2024 · license: not stated · last change 2025-12-16

## What you need

- Ubuntu 24.04
- ROS 2 Jazzy (recommended distribution)
- MindVision camera SDK, installed by the setup script
- Foxglove desktop app
- `ros-jazzy-foxglove-bridge` package
- A recorded video containing armor plates, for the video test
- Enough RAM for a parallel `colcon` build (amount not stated)

## Build and run

1. Install ROS 2 Jazzy. The README uses a third-party Chinese installer (`wget http://fishros.com/install -O fishros && bash ./fishros`), choosing option 1 at each prompt.
2. Check the install: run `ros2 run demo_nodes_cpp talker` in one terminal and `ros2 run demo_nodes_cpp listener` in another.
3. Install Foxglove from `https://foxglove.dev/download`, then `sudo apt install ros-jazzy-foxglove-bridge -y`.
4. Get the code: `mkdir -p rm_auto_aim_ws/src && cd rm_auto_aim_ws`, then `git clone https://github.com/lanlanlllma/rm_auto_aim_tutorial.git src`.
5. Install dependencies and the MindVision SDK: `bash ./src/scripts/setup.bash`. Then build with `colcon build --symlink-install` and run `source ./install/setup.bash`.
6. In `src/auto_aim/config/config.yaml`, set `videoflag` to `true`, `video_path` to your video file, and `enemy_color` to `red` or `blue` to match the target.
7. Start it with the scripts the README lists: `bash ./src/scripts/run.bash` and `bash ./src/scripts/debug.bash`.
8. Run the Foxglove bridge, connect Foxglove to `ws://localhost:8765`, then add an image panel on `/image_for_armor` and a 3D panel on `/visualization_marker`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/blob/master/README.md) | Setup guide in Chinese with screenshots, from ROS 2 install to Foxglove |
| [`scripts/`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/tree/master/scripts) | `setup.bash` (dependencies and MindVision SDK), `run.bash`, `debug.bash` |
| [`auto_aim/`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/tree/master/auto_aim) | Holds `config/config.yaml`, with the video input and enemy color settings |
| [`armor_auto_aim/`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/tree/master/armor_auto_aim) | Armor plate auto-aim code, judging by the name |
| [`auto_aim_interfaces/`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/tree/master/auto_aim_interfaces) | Probably the shared ROS 2 message definitions, judging by the name |
| [`sensor/`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/tree/master/sensor) | Probably camera or other sensor input, judging by the name |
| [`communicate/`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/tree/master/communicate) | Probably the link to the embedded controller, judging by the name |
| [`shooter/`](https://github.com/lanlanlllma/rm_auto_aim_tutorial/tree/master/shooter) | Shooter-related code, judging by the name; not described in the README |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- The README shows how to run on a recorded video. It gives no steps for a live camera, camera calibration, or connecting to an embedded controller.
- The detection method, tracking, trajectory compensation, accuracy, frame rate and onboard computer are not described in the README.
- The README starts the bridge with `ros2 run ros_foxglove_bridge ros_foxglove_bridge`, but the installed package is `ros-jazzy-foxglove-bridge`. If the command is not found, try the package name `foxglove_bridge`.
- If the PC freezes during the build, memory is the likely cause. The README suggests `--parallel-workers 4`, or even `--parallel-workers 2`.
- If a dependency is missing at build time, run `rosdep install --from-paths src --ignore-src -r -y` and build again.
- The ROS 2 installer is a script downloaded over plain HTTP and run directly. The official ROS 2 Jazzy instructions are an English alternative.
- The README title says 2024, but the repository was created 2025-03-23 and last changed 2025-12-16. The season and robot type are not stated.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
