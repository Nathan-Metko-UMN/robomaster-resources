# Code tour: TR-Simulation-ARCTIC-2026: ROS 2 ManiSkill simulator, Triton Robotics (UCSD), 2026

<!-- source: https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026 -->
<!-- section: autonomy/simulation -->
<!-- about: ROS 2 Humble simulator on ManiSkill with one infantry (camera and lidar), three target robots and the 2026 ARC 3v3 field, for testing auto-aim and navigation. -->

ROS 2 Humble simulator for an Ubuntu 22.04 PC, built on ManiSkill/SAPIEN. It puts one infantry with camera and lidar and three simple target robots on the 2026 ARC 3v3 field. Driving, sensors and ground truth are implemented; the shown source has no projectile simulation.

[Repository](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026) · Triton Robotics (University of California San Diego) · 2026 · license: MIT · commit `02df00a` of 2026-06-23

## How it runs

1. `launch/sim_node_teleop_tf_launch.py` includes `launch/sim_node_launch.py` (parameters and the `main.py` node) and also starts `keyboard_controls.py` and `tf_tree_helper.py`.
2. `sim_node/main.py` spins `Sim_Node` from `sim_node/ros_bridge.py`. Its constructor declares parameters, topics and services, builds `ARC2026EnvConfig`, and creates `Simulation` with seed 2930.
3. `sim_node/simulation.py`: `Simulation.__init__` calls `gym.make("ARC2026")`, choosing CPU or GPU backends from `cpu_sim`. `SPAWN_SCENARIO_KEYFRAME_MAPPING` selects the start poses.
4. `sim_node/ARC2026_env.py`: `_load_scene` loads the field glTF parts and builds collision shapes with CoACD. `_load_agent` creates one `InfantryRobot` and three `EllipseRobot` targets.
5. `util_nodes/keyboard_controls.py` reads keys with `pynput` and publishes `SimTeleopInput` every 0.05 s on `simulation/primary_robot_teleop` and the `secondary`, `third` and `fourth` versions. It never sets gimbal angles.
6. `sim_node/ros_bridge.py`: `simulation_callback` runs on a timer at `control_freq` x `sim_time_scale` (default 150 Hz). It uses the last `write_chassis` command or the keyboard command, depending on `control_mode`.
7. `sim_node/simulation.py`: `step` calls `build_robot_action` per robot, which rotates x/y velocity by the yaw joint angle and packs x, y, angular, yaw, pitch. It then steps the environment and draws the viewer if enabled.
8. `sim_node/ros_bridge.py` publishes the RGB image on `camera/image`. `sensor_data_to_pointcloud` in `sim_node/utils.py` turns the lidar images into world points, published on `pointcloud`.
9. `sim_node/ros_bridge.py` publishes sim time on `/clock` and fills `SimGroundTruth` with robot poses, armor plate poses and step timings in ms for `simulation/ground_truth`.
10. `util_nodes/tf_tree_helper.py` subscribes to `/simulation/ground_truth` and broadcasts camera, lidar, turret, chassis and four armor plate frames per robot, all as direct children of `map`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/README.md) | Install, build, launch arguments, key bindings, RViz2 steps. |
| [`src/tr-simulation-maniskill/launch/sim_node_teleop_tf_launch.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/launch/sim_node_teleop_tf_launch.py) | Normal entry point: simulator, keyboard node and TF node. |
| [`src/tr-simulation-maniskill/launch/sim_node_launch.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/launch/sim_node_launch.py) | Simulator parameters and defaults for physics rate, camera and lidar. |
| [`src/tr-simulation-maniskill/sim_node/ros_bridge.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/sim_node/ros_bridge.py) | `Sim_Node`: all simulator topics and services, the main timer loop, choice of keyboard or program control. |
| [`src/tr-simulation-maniskill/sim_node/simulation.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/sim_node/simulation.py) | `Simulation`: creates and steps the environment, builds robot actions, holds the spawn scenarios. |
| [`src/tr-simulation-maniskill/sim_node/ARC2026_env.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/sim_node/ARC2026_env.py) | `ARC2026Env`: field loading, the four robots, sensor setup with a multi-agent fix, camera exposure. |
| [`src/tr-simulation-maniskill/sim_node/infantry_robot.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/sim_node/infantry_robot.py) | `InfantryRobot`: primary robot, joint controllers, camera and lidar configuration, ground truth poses. |
| [`src/tr-simulation-maniskill/sim_node/ellipse_robot.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/sim_node/ellipse_robot.py) | `EllipseRobot`: target built in code, a box with four armor plates on an ellipse and dummy yaw and pitch joints. |
| [`src/tr-simulation-maniskill/sim_node/utils.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/sim_node/utils.py) | `robot_state` class, point cloud conversion, helpers that fill pose and twist messages. |
| [`src/tr-simulation-maniskill/sim_node/constants.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/sim_node/constants.py) | Speed limits (1.0 m/s, 4.5 rad/s) and keyboard speeds (0.6 m/s, 1.0 rad/s). |
| [`src/tr-simulation-maniskill/util_nodes/keyboard_controls.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/util_nodes/keyboard_controls.py) | Keyboard node for all four robots; Shift selects the third robot, Ctrl the fourth. |
| [`src/tr-simulation-maniskill/util_nodes/tf_tree_helper.py`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/util_nodes/tf_tree_helper.py) | Turns ground truth messages into TF frames. |
| [`src/tr-simulation-maniskill/resource/models/infantry/infantry.urdf`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/blob/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/resource/models/infantry/infantry.urdf) | Primary robot model. The code expects links such as `camera_link`, `lidar_link`, `turret_link` and `lightbars_link`. |
| [`src/tr-simulation-maniskill/resource/models/field/`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/tree/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/resource/models/field) | 2026 ARC 3v3 field as separate glTF parts: floor, walls, barriers, ramps, platform. |
| [`src/tr-simulation-maniskill/resource/models/individual_armor_panels/`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/tree/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr-simulation-maniskill/resource/models/individual_armor_panels) | Armor plate models for infantry, hero and sentry, used by `EllipseRobot`. |
| [`src/tr_messages/`](https://github.com/Triton-Robotics/TR-Simulation-ARCTIC-2026/tree/02df00a5c732ac54d1df681df0abdc05f8c91132/src/tr_messages) | Message and service definitions used by the simulator. Their contents were not shown for this tour. |

## To run it on your robot

- Robot: replace `infantry.urdf`; match names in `infantry_robot.py`: joints `root_z_axis_joint`, `root_x_axis_joint`, `root_y_rotation_joint`, `yaw_joint`, `pitch_joint`; links `base_link`, `turret_link`, `camera_link`, `lidar_link`, `lightbars_link`.
- Camera: replace the fixed matrix `cv_camera_intrinsics` in `infantry_robot.py` (fx 3752.16, fy 3764.85, cx 955.06, cy 555.76 pixels) with your calibration, and set `cv_resolution_x` and `cv_resolution_y` to match.
- Armor plates: change `radius` (0.23 m) and `height` (-0.08 m) in `InfantryRobot.get_armor_panel_poses`. For targets, change `major_axis` (0.4 m) and `minor_axis` (0.2 m) in `ARC2026_env.py`.
- Speeds and gains: set the limits in `constants.py`. Gimbal stiffness 1000, damping 100, force limit 100 and chassis damping 1000, force limit 500 are in `_controller_configs` of `infantry_robot.py`.
- Field: replace the glTF files and the names in `floor_gltf` and `field_gltfs` in `ARC2026_env.py`, then update the spawn keyframes in `infantry_robot.py` and `ellipse_robot.py`.
- Topics: names such as `write_chassis`, `write_gimbal`, `/embedded_robot_state`, `/ref_data` and `/odin1/odometry_highfreq` are fixed in `ros_bridge.py`. Remap them or edit them to fit your stack.
- Lidar: `infantry_robot.py` models it as two 90 degree cameras turned +45 and -45 degrees. Change these poses and `lidar_pointcloud_resolution` (default 20, so 20 x 20 pixels each) to resemble your sensor.
- Frames: the infantry model has its y axis up, so `infantry_robot.py` uses fixed rotations in the keyframes and `get_ground_truth_obs`. A z-up model needs these changed.

## Worth reusing

- `EllipseRobot` in `ellipse_robot.py`: spinning auto-aim target with infantry, hero or sentry armor plates. Needs ManiSkill, SAPIEN, `constants.py` and the armor plate glTF files.
- `ARC2026Env._setup_sensors` in `ARC2026_env.py`: workaround so sensors load with ManiSkill's `MultiAgent`. Only the first robot can have sensors.
- `sensor_data_to_pointcloud` in `utils.py`: merges position images into one world-frame point cloud. Only reads cameras with `lidar` in their uid. Needs PyTorch and ManiSkill observations.
- Field glTF files in `resource/models/field/`: 2026 ARC 3v3 field in separate parts, usable in other tools that read glTF.
- `keyboard_controls.py`: drives four robots from one keyboard. Needs `pynput`, `SimTeleopInput` and `constants.py`.
- `tf_tree_helper.py`: small ground-truth-to-TF node for RViz2. Needs only `tf2_ros` and the `SimGroundTruth` message.

## Watch out

- `cv_fov_horizontal` and `cv_fov_vertical` have no effect: `infantry_robot.py` computes focal lengths from them, then uses a hard-coded camera matrix.
- Choosing opponents at launch does not work: `sim_node_launch.py` passes `robot_opponent`, but `ros_bridge.py` reads `robot_opponent_1` to `robot_opponent_3`. You always get infantry, sentry and hero.
- Spawn scenario `navigate_from_spawn` should fail with a key error: it asks for keyframes `blue_spawn` and `out_of_field`, which neither robot class defines. Use `center_1v1`.
- Time stamps differ: images carry the previous step's sim time, ground truth the current step's (its stamp shares the clock object), and `pointcloud` the node clock (wall time by default). Points are already in `map`, not the lidar frame.
- Target robots have visuals but no collision shapes in `ellipse_robot.py`, and move only in x, y and rotation. They can pass through walls and cannot climb ramps.
- `write_chassis_callback` sets yaw and pitch to 0 and does not scale speeds as the keyboard path does. An `angular_vel` of 1.0 probably means 4.5 rad/s. The code comment calls this part "jank".
- The README installs from `src/tr-simulation-maniskill/requirements.txt`, but the file tree lists `requirements.txt` at the top level. Without `cpu_sim:=true`, rendering uses the `sapien_cuda` backend.
- About 4,000 characters of `ros_bridge.py` were cut from this review, including `write_gimbal_callback` and most service code. Check there how gimbal commands, `/ref_data` and odometry are handled.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
