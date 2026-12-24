# Navigation-2027-Jazzy: sentry navigation stack on ROS 2 Jazzy, Navigator Vision Team, 2027

<!-- source: https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Jazzy navigation workspace for a 2027 sentry with a gimbal-mounted MID-360S, using Point-LIO, small_gicp and Nav2; the serial link program and point cloud maps are not included. -->

Autonomous navigation workspace for the Navigator Vision Team's 2027 sentry. A MID-360S lidar on the gimbal feeds Point-LIO odometry, small_gicp relocalizes against a saved point cloud, and Nav2 plans on 2D costmaps. It has reached goals on the real robot, but recovery and fault stop are not yet accepted.

[Repository](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy) · C++ · Navigator (Beijing Normal-Hong Kong Baptist University) · 2027 · license: not stated · last change 2026-11-18

## What you need

- Onboard computer: the team uses one it calls MIX-NUC
- Livox MID-360S lidar, mounted so it rotates with the gimbal
- Ubuntu 24.04
- ROS 2 Jazzy with Nav2
- Livox SDK2 for MID-360S, v1.3.1 by folder name (source included)
- small_gicp (source included)
- Separate auto-aim communication program that owns the serial port (not included)
- Gimbal joint feedback as `sensor_msgs/msg/JointState`, in radians
- Map files for the site: YAML, PGM and PCD with the same base name

## Build and run

1. Install dependencies and compile `ros_ws/` following `docs/DEPLOYMENT.md`. The source has no `build/` or `install/` folders, and the README itself gives no build command.
2. Load the environment from `ros_ws/`: `source /opt/ros/jazzy/setup.bash`, then `source install/setup.bash`.
3. Start your auto-aim communication program first. It must accept navigation velocity and publish gimbal joint feedback. Run only one program on the serial port.
4. To map, fix the lidar in place, check its mounting extrinsics, and stop any separate lidar or Point-LIO instance.
5. Start mapping: `ros2 launch pb2025_nav_bringup rm_navigation_reality_launch.py slam:=True use_robot_state_pub:=True`. Use `False` for the second option if another program already publishes the robot model.
6. To navigate, supply the map's YAML, PGM and PCD files and use `slam:=False`. The full manual command is in section 7 of the mapping and navigation guide in `docs/`.
7. To view a running robot: `export ROS_DOMAIN_ID=0`, then `ros2 launch pb2025_nav_bringup rviz_launch.py namespace:=red_standard_robot1`.
8. Check Nav2: `ros2 lifecycle get /red_standard_robot1/bt_navigator` should return `active [3]`, and `ros2 action info /red_standard_robot1/navigate_to_pose` should show one server.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/blob/main/README.md) | Current robot configuration, launch commands and links to the other documents |
| [`TODO.md`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/blob/main/TODO.md) | Current progress and next tasks |
| `docs/DEPLOYMENT.md` | Dependencies, build, map folders and optional features |
| [`docs/`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/tree/main/docs) | Also holds the mapping and navigation guide, robot operation and troubleshooting notes, and a parameter index |
| [`ros_ws/`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/tree/main/ros_ws) | ROS 2 workspace: navigation, mapping, simulation and dependency packages |
| `ros_ws/src/pb2025_sentry_nav/pb2025_nav_bringup/` | Main launch files, parameters, and map and point cloud locations |
| `ros_ws/src/pb2025_sentry_nav/pb_nav_goal_decision/` | Optional automatic goal selection, off by default |
| [`Livox-SDK2_mid360s_v1_3_1/`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/tree/main/Livox-SDK2_mid360s_v1_3_1) | MID-360S SDK source for rebuilding the dependency |
| [`small_gicp/`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/tree/main/small_gicp) | Source of the relocalization dependency |
| [`standard_robot_pp_ros2-main/`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/tree/main/standard_robot_pp_ros2-main) | Standalone component outside `ros_ws/src` with its own README; an optional choice for communication |
| [`nav_run.sh`](https://github.com/Navigator-Vision-Algorithm-Team/Navigation-2027-Jazzy/blob/main/nav_run.sh) | Older start script; check paths, environment and map name before use |

## Good to know

- Not a complete robot stack: the serial and auto-aim program used on the robot (`sentry_multithread`) is in another project. The older `rm_serial_driver` package is also missing. You must write or adapt this link.
- Two top-level documents in Chinese define the link to auto-aim: a detailed send/receive interface description and a short reference for topics, goal actions and decision inputs.
- Velocity output is `/red_standard_robot1/cmd_vel` (`geometry_msgs/msg/Twist`). `use_chassis_velocity` selects chassis frame (True) or gimbal frame (False); the default real-robot YAML uses chassis frame.
- ROS uses Y left, but the team's embedded controller uses Y right, so `vy` is negated once when the packet is built. Check this sign, the direction of motion and stopping on your own robot.
- Measured on 2026-11-14: point cloud about 20 Hz, IMU about 200 Hz, odometry about 20 Hz. Logs show successful RViz goals, but also duplicate node names and TF timeouts caused by starting the stack twice.
- Still awaiting acceptance: sustained localization, recovery when the whole robot is blocked, and stopping on a fault.
- Back-off settings when blocked: 0.50 m target, 1.00 m/s requested speed, 3 s limit per attempt, then 3 s of settling before replanning.
- Point cloud maps (PCD) are not in the repository, so the team's `room_202611013` map is incomplete without its site assets. Make your own map. The robot's `rm.service` can show active while Nav2 is still inactive.
- No license is stated. The README describes the top-level Python and shell scripts as older helpers; their serial format and array messages do not fit the new interface.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
