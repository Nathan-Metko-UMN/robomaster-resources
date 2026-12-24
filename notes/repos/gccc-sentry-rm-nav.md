# rm_nav: ROS 2 Nav2 sentry navigation with stuck recovery, GCCC-Sentry, 2026

<!-- source: https://github.com/GCCC-Sentry/rm_nav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Nav2 workspace for a 2026 sentry, based on pb2025_sentry_nav, with notes on a recovery that backs the robot into free space after navigation failures. -->

A Nav2 workspace for a sentry robot, published by the GCCC-Sentry group and built on the pb2025_sentry_nav packages. The README covers only stuck recovery: how the robot backs into free space after a navigation failure. It gives no test results and no overall completeness status.

[Repository](https://github.com/GCCC-Sentry/rm_nav) · C++ · 2026 · license: not stated · last change 2026-09-15

## What you need

- ROS 2 with Nav2 (distribution not stated)
- A container that `start_nav_host.sh` launches the stack in (image not described in the README)
- `pb2025_sentry_nav` packages, including `pb2025_nav_bringup` and `pb_nav2_plugins`, under `ros_ws/src`
- `colcon` for building the workspace

## Build and run

1. Build the workspace in `ros_ws/`. The README mentions `colcon build --symlink-install` but gives no full build procedure.
2. Run `start_nav_host.sh`, which starts the navigation launch inside the container.
3. The command it runs is `ros2 launch pb2025_nav_bringup rm_navigation_reality_launch.py world:=qian1 slam:=False use_robot_state_pub:=False`.
4. Send a goal to `navigate_to_pose` or `navigate_through_poses`. Both use the modified recovery trees by default.
5. After editing a behavior tree XML file, restart navigation and send a new goal. With a symlink install, a rebuild is usually not needed.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GCCC-Sentry/rm_nav/blob/main/README.md) | Stuck recovery: how it triggers, why it can seem to do nothing, and the retry changes made |
| [`RECOVERY_BEHAVIOR_README.md`](https://github.com/GCCC-Sentry/rm_nav/blob/main/RECOVERY_BEHAVIOR_README.md) | Separate document on recovery behavior, by its file name |
| [`start_nav_host.sh`](https://github.com/GCCC-Sentry/rm_nav/blob/main/start_nav_host.sh) | Main start script; launches navigation in the container |
| [`recreate_ros_nav_container.sh`](https://github.com/GCCC-Sentry/rm_nav/blob/main/recreate_ros_nav_container.sh) | Script to recreate the ROS navigation container, by its file name |
| [`match_nav_config.env`](https://github.com/GCCC-Sentry/rm_nav/blob/main/match_nav_config.env) | Navigation settings for matches, by its file name |
| [`ros_ws/`](https://github.com/GCCC-Sentry/rm_nav/tree/main/ros_ws) | ROS 2 workspace; the pb2025_sentry_nav source is nested several folders down in `src` |
| [`launch_save_map_desktop.sh`](https://github.com/GCCC-Sentry/rm_nav/blob/main/launch_save_map_desktop.sh) | Desktop launcher for saving the current map |
| [`launch_nav_point_recorder_desktop.sh`](https://github.com/GCCC-Sentry/rm_nav/blob/main/launch_nav_point_recorder_desktop.sh) | Desktop launcher for recording navigation points |
| [`scripts/`](https://github.com/GCCC-Sentry/rm_nav/tree/main/scripts) | Helper scripts; contents not described in the README |

## Good to know

- Recovery replaces the Nav2 default backup with the plugin `pb_nav2_behaviors/BackUpFreeSpace`. It scans the global costmap around the robot, picks the middle angle of a continuous free sector, and moves 0.3 m that way (`backup_speed` 0.5).
- Recovery does not start the moment the robot is stuck. The tree has no `IsStuck` condition, so it waits until `FollowPath` or `ComputePath` reports failure.
- Retries changed in both navigation trees: `FollowPath` from 10 to 1, outer `NavigateRecovery` from 10 to 2147483647. If one local costmap clear does not help, the robot alternates between clearing and backing up, and effectively never gives up.
- Known weakness: the free direction comes from the global costmap only, so nearby temporary obstacles can be missed and the chosen direction can be poor. The 0.3 m move may also be too short to free the robot.
- The authors suggest three next steps: add an `IsStuck` condition, raise the backup distance to 0.5 or 0.8 m, and use the local costmap or a mix of local and global.
- README file links are absolute paths on the author's computer (`/home/asus/...`), so they do not work on GitHub. The launch command also sets a specific world, `qian1`, which you would likely need to change for your own site.
- The README does not state the ROS 2 distribution, container image, lidar, onboard computer, chassis type or full build steps.
- Other Chinese documents at the top level cover, by file name, behavior tree strategy and usage, serial communication, omnidirectional sensing and the match navigation workflow. They were not read for this note.
- No license is stated. Ask the authors before reusing the code, and check the license of the upstream pb2025_sentry_nav packages separately.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
