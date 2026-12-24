# RM2027 engineer arm: vision-guided planning with ROS 2 Humble and MoveIt 2

<!-- source: https://github.com/Daisy2048/RM2027-Engineering-Vision-MoveIt2 -->
<!-- section: vision/engineer-vision -->
<!-- about: ROS 2 Humble and MoveIt 2 software linking BIT exchange-station detection to a Panthera engineer arm; parts work in simulation, but the full chain and real hardware are untested. -->

Onboard computer software that links Beijing Institute of Technology (BIT) YOLO-Pose and PnP detection of the exchange station to a Panthera arm in MoveIt 2, for an engineer robot. Vision, planning and Gazebo motion work separately in simulation; the full chain, real camera and real arm are not validated. Team not stated.

[Repository](https://github.com/Daisy2048/RM2027-Engineering-Vision-MoveIt2) · Java · 2027 · license: not stated · last change 2026-11-06

## What you need

- Ubuntu 22.04
- ROS 2 Humble with colcon, tf2_ros, rclpy
- MoveIt 2 (OMPL planner, KDL kinematics)
- OpenVINO, the BIT vision model and its Python dependencies
- Gazebo Classic 11 with gazebo_ros2_control for the six-joint simulation
- Panthera arm model and MoveIt configuration (folder in the repository)
- Recorded test video `3.mp4`; no camera, embedded controller or motors needed for the demo

## Build and run

1. Install MoveIt 2 and the other dependencies from each `package.xml`. Check that the OpenVINO model and `3.mp4` are present; the README says they may not ship with the repository.
2. Source `/opt/ros/humble/setup.bash`, then run `colcon build --symlink-install` in `BIT_RM_eng_vision`, `Panthera-HT_ROS2` and `engineer_moveit_ws`, in that order, sourcing each `install/setup.bash` before the next build.
3. RViz demo with simulated hardware: `ros2 launch panthera_ht_config demo.launch.py`.
4. Vision on recorded video: `ros2 launch ~/rm2027/engineer_moveit_ws/demos/bit_moveit_pipeline.launch.py`, then check `/pnp/pose_1` and `/vision/reference_pose_base`.
5. Approach points: run `python3 demos/pillar_target_generator.py` from `engineer_moveit_ws`; show `/vision/pillar_markers` in RViz.
6. Planner: `ros2 launch engineer_vision_moveit_bridge bridge.launch.py`, then `ros2 param set /planner_bridge simulation_execute false` to plan without moving.
7. Gazebo alternative, one terminal each, in order: `ros2 launch rm2027_robot_description` with `rm2027_gazebo_moveit_compat.launch.py`, `rm2027_move_group_gazebo.launch.py`, `rm2027_planner_bridge_gazebo.launch.py`.
8. Test the Gazebo setup by publishing one `PoseStamped` in frame `base_link` to `/vision/target_pose_base`. The README pose is x 0.184, y 0.077, z 0.279 m with identity orientation; it is not reachable from every start pose.

## Where things are

| Path | What is there |
|---|---|
| `docs/PROJECT_STATUS.md` | Progress, open problems and acceptance plan |
| `BIT_RM_eng_vision/src/pose_detect_pkg/` | YOLO-Pose keypoint detection of the exchange station |
| `BIT_RM_eng_vision/src/pnp_solver_pkg/config/world_points.yaml` | 3D target points used by the PnP solver |
| `engineer_moveit_ws/demos/bit_moveit_pipeline.launch.py` | Starts video, detection, PnP and coordinate conversion |
| `engineer_moveit_ws/demos/pillar_target_generator.py` | Computes the pillar face center and two approach points |
| `engineer_moveit_ws/src/engineer_vision_tf_bridge/src/tf_bridge.cpp` | Converts the camera-frame pose in mm to `base_link` in m |
| `engineer_moveit_ws/src/engineer_vision_moveit_bridge/src/planner_bridge.cpp` | Sends target poses to MoveIt 2 for planning and optional simulated execution |
| `engineer_moveit_ws/src/engineer_vision_moveit_bridge/config/bridge.yaml` | Arm group, tip link and execution switch |
| `Panthera-HT_ROS2/src/rm2027_robot_description/` | Gazebo-compatible six-joint model, controller configuration and launch files |
| `Panthera-HT_ROS2/src/panthera_ht_config/` | MoveIt 2 configuration and `demo.launch.py` |
| `tools/publish_candidate_once.py` | Sends one live vision approach point to the planner |

## Good to know

- Planning to a simulated target worked: about 0.022 s, 5 trajectory points, largest joint movement about 0.022 rad. That is a very small move, so it says little about full-reach planning.
- Gazebo ran a six-joint trajectory sent directly to `arm_controller`. MoveIt trajectories have not yet driven Gazebo; execution is deliberately disabled with `simulation_execute=false` and `allow_trajectory_execution=false`.
- The correct gripper orientation is unsolved. Inverse kinematics failed with the raw vision orientation and succeeded for both approach points only with an identity placeholder. Target selection and trigger logic are also unfinished.
- The camera pose is a simulation alignment value, not a calibration. A real robot needs camera and tool-center calibration, a checked arm model, and embedded controller protocol and safety interlock tests.
- The static `base_link` to `bit_camera_optical` transform has failed to start from the launch file. If `/vision/reference_pose_base` is silent, publish it by hand with the README command, but never run two publishers.
- Known warnings: the CHOMP planner library is missing (OMPL still plans), several `/move_group` nodes share one name, and `base_link` has inertia that KDL warns about. Gazebo collision shapes and inertias are approximate.
- The build order has not been verified on a clean machine. The Gazebo commands use `/home/daisy/rm2027`, so change those paths, and check the Panthera launch files for absolute paths.
- The README's older sections call the Panthera folder not yet copied and `dm_mc02_comm` external. The top level now lists `Panthera-HT_ROS2/` and an unexplained `cboard_comm_ws/`. MoveIt Servo files in `demos/` are old experiments.
- No license is stated for the whole repository. The BIT code has its own `LICENSE`, and the README asks users to keep upstream notices and check the terms of the model, video and Panthera files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
