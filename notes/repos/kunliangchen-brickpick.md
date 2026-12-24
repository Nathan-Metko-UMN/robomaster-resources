# BrickPick: autonomous brick picking with a RoboMaster EP arm (ROS 2 Humble)

<!-- source: https://github.com/KunLiangChen/BrickPick -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 Humble package that lets a RoboMaster EP with arm and YDLidar navigate a mapped room, detect bricks with YOLO and pick them up under behavior tree control. -->

ROS 2 package that makes a RoboMaster EP with an arm drive through a mapped room, find toy bricks with YOLO, and pick them up. A C++ behavior tree runs the mission. Built for a group course project, not for a RoboMaster competition robot. Covers mapping through pickup.

[Repository](https://github.com/KunLiangChen/BrickPick) · Python · license: Apache-2.0 · last change 2026-05-25

## What you need

- RoboMaster EP with arm and camera
- YDLidar with YDLidar SDK and its ROS 2 driver (lidar model not stated)
- Ubuntu 22.04 and ROS 2 Humble
- Python 3.10 or newer; C++17 compiler
- BehaviorTree.CPP 4.x
- Nav2 (Humble) and slam_toolbox
- RoboMaster SDK (Robomaster-SDK-Ultra suggested if versions conflict) and the RoboMaster ROS bridge
- Python packages: ultralytics, scikit-image, scipy, opencv-python, pyyaml
- Trained YOLOv8 weights placed in `model/`

## Build and run

1. Install ROS 2 Humble, BehaviorTree.CPP 4.x, Nav2, slam_toolbox, the RoboMaster and YDLidar packages, then `pip install ultralytics scikit-image scipy opencv-python pyyaml`.
2. Put YOLOv8 weights in `model/`. In `~/brickpick_ws` run `colcon build --packages-select brickpick --symlink-install`, then `source install/setup.bash`.
3. Start the YDLidar and the robot: `ros2 launch robomaster_ros main.launch model:=ep conn_type:=sta`. Run `ros2 run brickpick odom_2d_filter.py` for the 2D odometry frame.
4. Map the room: launch `slam_toolbox online_async_launch.py` with `config/mapper_params_online_async.yaml`, and drive with `ros2 run brickpick teleop_keyboard_node.py`.
5. Split the map into regions with `python3 brickpick/map_partitioner.py`. It writes a partition image and `region_centers.txt`.
6. Start `nav2_bringup` `localization_launch.py` (your map plus `config/nav2_params.yaml`) and `navigation_launch.py` (same parameter file), both with `use_sim_time:=false`.
7. Start the mission with `ros2 launch brickpick main.launch.py`. It launches the vision, find, approach, arm and behavior tree nodes.
8. To debug one pickup, add `bt_xml_path:=` with the full path to `config/simple_pick_tree.xml` to that launch command.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/KunLiangChen/BrickPick/blob/main/README.md) | Full documentation in English and Chinese |
| [`config/`](https://github.com/KunLiangChen/BrickPick/tree/main/config) | Vision, approach, arm, Nav2 and SLAM parameters, plus the behavior tree XML files |
| `config/brickpick_tree.xml` | Full mission: visits all regions, with local pickup loops |
| `brickpick/approach_node.py` | State machine for yaw alignment, forward drive and blind final extension |
| `brickpick/arm_preset_node.py` | Arm controller that plays preset position sequences |
| `brickpick/map_partitioner.py` | Offline tool that splits a map into regions and orders the visits |
| [`src/`](https://github.com/KunLiangChen/BrickPick/tree/main/src) | C++ behavior tree executor and custom tree nodes |
| [`launch/`](https://github.com/KunLiangChen/BrickPick/tree/main/launch) | ROS 2 launch files, including `main.launch.py` |
| [`map/`](https://github.com/KunLiangChen/BrickPick/tree/main/map) | Occupancy grid maps |
| [`dataset.zip`](https://github.com/KunLiangChen/BrickPick/blob/main/dataset.zip) | Dataset archive; contents not described in the README |
| [`robomaster_description/`](https://github.com/KunLiangChen/BrickPick/tree/main/robomaster_description) | Robot description package; not covered in the README |
| [`sim/`](https://github.com/KunLiangChen/BrickPick/tree/main/sim) | Map generation and simulation utilities |

## Good to know

- Long tasks stay outside the behavior tree: each Python node has a `~/start` Trigger service and a `~/status` topic, which the C++ tree nodes poll. The tree runs at 50 Hz.
- The approach node aligns yaw, drives forward, then extends blind once the brick enters the camera's dead zone. Main settings in `approach_params.yaml`: `yaw_kp`, `forward_speed`, `stop_y_threshold`.
- The arm plays fixed preset positions (home, forward, down, backward) from `arm_presets.yaml`. The README describes no grasp planning or check that a brick was actually picked up.
- Map regions come from a distance transform and watershed split, then a greedy merge. The visit order is a nearest-neighbor tour from home, so it is not guaranteed to be the shortest.
- The return-to-start pose is hardcoded, so check it for a new room. README commands also use fixed paths under `/home/nvidia/` and a living room map; replace both.
- The README gives no pickup success rate, detection accuracy, cycle time or inference speed.
- The README says to supply your own trained weights, although its directory tree lists `.pt` files under `model/`. Check that folder before training.
- Install steps are incomplete: only the pip packages have a command. The lidar model, its mounting and the onboard computer model are not stated.
- Apache-2.0 license. The README links a Notion page with the development log.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
