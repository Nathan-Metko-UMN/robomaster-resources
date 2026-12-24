# RM_NAV: ROS Noetic sentry navigation workspace, Xiamen University RCS, 2024 season

<!-- source: https://github.com/David23B/RCS_Sentry -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS Noetic navigation workspace for Xiamen University RCS's 2024 sentry, using FAST-LIO, move_base and CMU's local planner with an inverted Livox lidar. -->

A ROS 1 workspace that lets a 2024 sentry map a field, localize in the saved map and drive to goals. Xiamen University's RCS team combined FAST-LIO, move_base and the CMU Autonomous Navigation System. The code is public, but setup documentation is partial.

[Repository](https://github.com/David23B/RCS_Sentry) · C++ · RCS (Xiamen University) · 2024 · license: MIT · last change 2024-04-15

## What you need

- Ubuntu 20.04
- ROS Noetic
- Livox lidar (indexed as a Mid-360), mounted inverted on the team's robot
- Livox-SDK2
- livox_ros_driver2
- apt packages `libusb-dev` and `libpcl-ros-dev`

## Build and run

1. Install Livox-SDK2 and build livox_ros_driver2 in its own workspace.
2. Install dependencies: `sudo apt update`, then `sudo apt install libusb-dev libpcl-ros-dev -y`.
3. Clone the repository and source the driver workspace, which FAST-LIO needs: `source your/livox_ros_driver2/devel/setup.bash` (replace `your` with your path).
4. Run `catkin_make` in the repository root. If it reports that `fastlio/Pose6D.h` is missing, source this workspace and compile again.
5. Build a map: `roslaunch rm_launch mapping.launch`.
6. Start navigation: `roslaunch rm_launch navigation.launch`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/David23B/RCS_Sentry/blob/main/README.md) | Build steps, node graph, TF tree and topic list; topic explanations are in Chinese |
| `src/rm_launch` | Launch package used for mapping and navigation |
| `src/local_module/autonomous_exploration_development_environment` | CMU-based terrain analysis, local planner and path follower |
| `src/global_module/rm_global_planner` | Global path planning |
| `src/state_estimation_module/FAST_LIO` | Lidar-inertial state estimation |
| `src/state_estimation_module/FAST_LIO_LOCALIZATION` | Localization module |
| `src/serial_module/rm_serial` | Serial module |
| [`mapping.sh`](https://github.com/David23B/RCS_Sentry/blob/main/mapping.sh) | Script named for mapping; not described in the README |
| `navigation_part1.sh, navigation_part2.sh` | Two scripts named for navigation; not described in the README |
| [`nav_without_map.sh`](https://github.com/David23B/RCS_Sentry/blob/main/nav_without_map.sh) | Script named for navigation without a map; not described in the README |
| [`save_map.txt`](https://github.com/David23B/RCS_Sentry/blob/main/save_map.txt) | By its name, notes on saving a map; not described in the README |

## Good to know

- The TF chain is `pcdmap` -> `camera_init` -> `body`, equivalent to map -> odom -> baselink. `pcdmap` and a static transform exist because the lidar is inverted while the map is upright. Check this first if your lidar is mounted differently.
- The local planner assumes the sensor and vehicle frames are rigidly fixed and share the same orientation, differing only in position. A lidar on a rotating or tilted mount breaks that assumption.
- The local planner takes a 2D goal on `/way_point`, plus `/state_estimation`, `/registered_scan` and `/terrain_map`. It selects from paths computed offline and publishes `/path`.
- The path follower publishes `/cmd_vel` as `geometry_msgs::TwistStamped` in the `vehicle` frame. An existing base driver that expects plain `Twist` needs an adapter.
- Obstacle tuning uses `useTerrainAnalysis`, `adjacentRange` and `obstacleHeightThre`. `useInclToStop` and `useInclRateToSlow` enable reactions to excessive tilt angle and angular rate.
- Not documented: the serial protocol, embedded controller side, onboard computer model, parameter values, and the topics of the global planner and waypoint nodes.
- The README gives no test results, such as localization error, driving speed or CPU load. Simplifying the TF tree is still an open to-do item.
- MIT license at the top level. FAST-LIO and the CMU code are third-party projects, so check their own license files before reuse.
- The last change was in April 2024. The library index mentions a later ROS 2 version with A* and ICP; this README does not link to it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
