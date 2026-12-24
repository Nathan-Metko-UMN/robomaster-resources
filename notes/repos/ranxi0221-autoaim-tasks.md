# autoaim-tasks: ROS2 Humble auto-aim practice project based on sp_vision_25

<!-- source: https://github.com/ranxi0221/autoaim-tasks -->
<!-- section: vision/auto-aim -->
<!-- about: ROS2 Humble practice rework of Tongji's sp_vision_25 auto-aim with rosbag replay, a live swing-arm rig and a fix log; the bag and one model file are missing. -->

A summer practice rework of sp_vision_25, the auto-aim code of Tongji's SuperPower team, as a ROS2 package. It runs YOLO detection, PnP and EKF tracking on a rosbag, and also on a real swing-arm rig. The README says all five milestones (M1 to M5) run. The author's team is not named.

[Repository](https://github.com/ranxi0221/autoaim-tasks) · C · license: not stated · last change 2026-09-18

## What you need

- ROS2 Humble with colcon (ament_cmake packages)
- OpenVINO from Intel's APT repository, not the pip build
- OpenCV 4
- PlotJuggler with its ROS2 plugin
- Hikrobot camera and MVS SDK for live use; the bag config is for a 6 mm lens and 1280x1024 images
- Embedded controller on USB serial at `/dev/gimbal`, 115200 baud, for live use
- Model files in `src/sp_vision/assets/`, including `tiny_resnet.onnx`, which is not in the repository
- Rosbag `move_translate_bag` (2 to 5 GB) for replay, not in the repository

## Build and run

1. Get `tiny_resnet.onnx` from another copy of the project and put it in `src/sp_vision/assets/`. Git ignores `*.onnx`, so a clone does not have it.
2. Build the workspace with `colcon build`. The README gives no full build or dependency install steps.
3. In every terminal, source `/opt/ros/humble/setup.bash` and the workspace `install/setup.bash`, then `cd` to `src/sp_vision`. Config and model paths are relative.
4. Replay: run `ros2 run sp_vision bag_replay_node`, then `ros2 bag play <bag path>` in a second terminal. Add `--rate 0.3` if inference cannot keep up.
5. Plots: remove `/opt/MVS` from `LD_LIBRARY_PATH`, run `ros2 run plotjuggler plotjuggler`, start the ROS2 Topic Subscriber after the node and bag are running, and select `/target/state`.
6. Live camera check: `ros2 run sp_vision camera_test -c=configs/arm_deploy.yaml -d`. Expect at least 30 fps. Close it before the main node, because only one program can use the camera.
7. Live serial check: power the embedded controller first, then `ros2 run sp_vision gimbal_test -f configs/arm_deploy.yaml`. Wait for `First q received.`
8. Full live chain: `ros2 run sp_vision standard_mpc configs/arm_deploy.yaml`. For start at boot and restart after a crash, use `bash src/sp_vision/watchdog.sh` from the workspace root.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ranxi0221/autoaim-tasks/blob/feature/tiexuejuan-ros-migration/README.md) | Start commands, error tables, file list and milestone summary (Chinese) |
| [`FIX_RECORD.md`](https://github.com/ranxi0221/autoaim-tasks/blob/feature/tiexuejuan-ros-migration/FIX_RECORD.md) | Development log for M1 to M5: problems met and how they were traced |
| [`LEARNING_GUIDE.md`](https://github.com/ranxi0221/autoaim-tasks/blob/feature/tiexuejuan-ros-migration/LEARNING_GUIDE.md) | Explanation of ROS2 workspaces, colcon and rosbag for beginners |
| `src/sp_vision/src/bag_replay_node.cpp` | Replay node: pairs images with gimbal quaternions, detects, solves, tracks, publishes |
| `src/sp_vision/src/standard_mpc.cpp` | Live node, with debug topics and a reprojection window added |
| `src/sp_vision/tasks/auto_aim/` | YOLO detector, PnP solver, EKF tracker, target model, aimer and planner |
| `src/sp_vision/configs/standard3.yaml` | Camera intrinsics and extrinsics, model paths, device, enemy color, tracker settings |
| `src/sp_vision/configs/arm_deploy.yaml` | Config used by the live swing-arm commands |
| `src/sp_vision/io/` | Camera drivers and embedded controller communication |
| `src/autoaim_msgs/msg/` | Custom messages: `Orienta.msg` (gimbal quaternion) and `TargetState.msg` (16 fields) |
| [`shots/`](https://github.com/ranxi0221/autoaim-tasks/tree/feature/tiexuejuan-ros-migration/shots) | Build, detection and PlotJuggler screenshots, plus a 20 s recording |
| Root .md files with Chinese names | Swing-arm learning guide, rig operating manual, deployment and protocol migration plan, task brief, study notes |

## Good to know

- No license is stated for this repository. Check the terms of the original sp_vision_25 before reusing code.
- A fresh clone cannot run as is: the rosbag and `tiny_resnet.onnx` are excluded from git, and the README gives no download link for either.
- Reported speed: about 31 fps for CPU inference against a 46.5 fps bag, so full-rate replay drops frames. The live rig runs at about 35 Hz. GPU inference is listed as unsolved.
- The author checked tracking with PlotJuggler curves and reports a regression slope of about 0.1 mm per frame, read as no systematic drift.
- `Orienta.msg` has no header, so images and quaternions are paired by arrival order, not by ROS time synchronization. Other bags must keep the same order.
- The tracker needs 5 detecting frames before tracking and drops a target after 15 temporarily lost frames. A wrong `enemy_color` silently filters out every target.
- The live node blocks at startup until the first gimbal quaternion arrives. After a serial replug, an old process can stay stuck: reset the controller and restart `standard_mpc`.
- The pip build of OpenVINO has a different C++ ABI from the system libraries (ABI 0 against ABI 1). Changing to the Intel APT version solved it.
- For another robot, change the camera intrinsics and extrinsics, enemy color, tracker settings and serial link. The aimer and planner are described as not connected in the practice work.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
