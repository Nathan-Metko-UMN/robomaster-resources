# ICBK sentry navigation: ROS 2 Nav2 workspace, Guangzhou Maritime University, RM2026

<!-- source: https://github.com/Juice-cpu/ICBK_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation for RM2026 with FAST-LIO or Point-LIO, Nav2 with TEB, Gazebo simulation and a match behavior tree that needs referee serial data. -->

ROS 2 Humble workspace that takes a RoboMaster 2026 sentry from Livox Mid-360 data to chassis velocity commands, with a match behavior tree. Made by the ICBK Icebreaker lab at Guangzhou Maritime University. It has launch files for Gazebo simulation and the real robot.

[Repository](https://github.com/Juice-cpu/ICBK_navigation) · C++ · IceBreaker (Guangzhou Maritime University) · 2026 · license: MIT · last change 2026-10-11

## What you need

- Ubuntu 22.04
- ROS 2 Humble with Nav2
- Gazebo Classic 11 for simulation
- colcon, rosdep and RViz2
- Livox Mid-360 lidar and Livox SDK2 for the real robot
- Serial link that supplies referee data, default port `/dev/stm32_serial`; the README example uses 115200 baud
- Optional: VS Code Dev Container, using `.devcontainer/devcontainer.json` and `dockerfile`

## Build and run

1. Clone with submodules: `git clone --recursive https://github.com/Juice-cpu/ICBK_navigation.git`, then `cd ICBK_navigation` and `source /opt/ros/humble/setup.bash`.
2. Install dependencies: `rosdep update`, then `rosdep install -r --from-paths src --ignore-src --rosdistro humble -y`.
3. Build: `colcon build --symlink-install`, then `source install/setup.bash`.
4. Simulate: `ros2 launch rm_nav_bringup bringup_sim.launch.py world:=RMUL mode:=nav lio:=pointlio localization:=slam_toolbox lio_rviz:=False nav_rviz:=True`. Use `mode:=mapping` to build a map while driving.
5. Once the `navigate_to_pose` action server is up, publish a `geometry_msgs/msg/PoseStamped` in the `map` frame to `/goal_pose` to send the robot to a point.
6. Real robot: set the lidar IP and extrinsics, lidar position, lidar height and Nav2 limits in `src/rm_nav_bringup/config/reality/`. Put same-named map files in `map` and `PCD` under `src/rm_nav_bringup`.
7. Start the real robot with `ros2 launch rm_nav_bringup bringup_real.launch.py world:=YOUR_WORLD_NAME mode:=nav lio:=pointlio localization:=slam_toolbox`, and run `real_vel_transform` to pass velocity to the chassis.
8. Start the behavior tree: `ros2 launch icbk_sentry_bt sentry_behavior_launch.py serial_port:=/dev/stm32_serial baud_rate:=115200 bt_tick_hz:=100`. Start target chasing: `ros2 launch armor_chaser chase_state_machine.launch.py`.

## Where things are

| Path | What is there |
|---|---|
| `src/rm_nav_bringup` | Main launch files for simulation and real robot, plus maps, point clouds, parameters, RViz setups and robot model |
| `src/rm_nav_bringup/config/reality` | Real-robot settings: `MID360_config.json`, `measurement_params_real.yaml`, `segmentation_real.yaml`, `nav2_params_real.yaml` |
| `src/icbk_sentry_bt/icbk_sentry_bt` | Behavior tree program, referee serial receiver, patrol and go-home logic |
| `src/icbk_sentry_bt/icbk_sentry_bt/behavior_trees/sentry_behavior.xml` | Default match behavior tree |
| `src/armor_chaser` | State machine that chases a tracked armor plate target |
| `src/goal_approach_controller` | Nav2 controller wrapper that limits speed near the goal for better final positioning |
| `src/multi_point_navigation` | Forwards `/goal_pose` to the Nav2 `NavigateToPose` action |
| `src/serpentine_patrol` | S-shaped patrol through several waypoints |
| `src/rm_simulation/pb_rm_simulation` | Gazebo Classic fields, robot model and obstacle plugin |
| `src/rm_navigation/real_vel_transform` | Converts Nav2 velocity output to the chassis communication interface |
| [`.devcontainer/`](https://github.com/Juice-cpu/ICBK_navigation/tree/main/.devcontainer) | VS Code Dev Container setup, used with the root `dockerfile` |

## Good to know

- Launch arguments select FAST-LIO or Point-LIO for odometry and, in `nav` mode, SLAM Toolbox, AMCL or ICP for localization. The simulation supports two fields, `RMUL` and `RMUC`.
- 3D points go through linefit ground segmentation and are flattened to a 2D `/scan`. Nav2 plans on costmaps, with Navfn listed as the global planner and TEB as the local planner.
- The behavior tree rechecks priorities every tick: match stage, then retreat on low HP or an embedded-control request, then stop when a target is visible, then patrol. Patrol routes change at an HP threshold.
- Plain Gazebo has no referee data. The README says patrol and target stop can still be tested there, but its flowchart gates both on match stage, and patrol also on go-out permission. Expect to add a simulated source or edit the XML.
- To save a point cloud map, turn on `pcd_save_en` in the LIO parameters, then run `ros2 service call /map_save std_srvs/srv/Trigger`.
- Target input is `rm_interfaces/msg/Target` on `/auto_aim_target_pos`. The default tree stops the robot on a visible target; chasing is a separate node, `armor_chaser`, with `follow_distance:=0.5` in the example.
- For another robot, change lidar pose and height, `robot_radius`, TEB speed, acceleration and obstacle distance, maps, and chassis communication. The README does not document the serial frame layout.
- The README gives no measured localization error, speed, CPU load or onboard computer model. It links one match video on Bilibili.
- The repository is MIT licensed, but bundled third-party packages keep their upstream licenses. Check each one before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
