# RCS Sentry Vision 2026: ROS 2 sentry navigation, auto-aim, decisions (Xiamen University)

<!-- source: https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry workspace from Xiamen University's RCS team (2026) with Nav2 navigation, auto-aim, scripted patrols and a behavior tree. -->

Onboard computer workspace for a RoboMaster sentry by RCS, Xiamen University (XMU), 2026 season. It joins Nav2 navigation, armor plate auto-aim, a behavior tree and a serial bridge to the embedded controller. The full launch chain is documented; referee system actions still depend on separate embedded code.

[Repository](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026) · C++ · RCS (Xiamen University) · 2026 · license: not stated · last change 2026-06-29 · **[Code tour](../code-tours/rcs-sentry-rcs-sentry-vision2026.md)**

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Nav2, slam_toolbox, tf2, PCL, Eigen
- OpenVINO (version not stated)
- Hikvision camera with the MVS SDK (camera model not stated)
- Livox MID-360 lidar and Livox SDK2; a second MID-360 is optional
- Wired network at 192.168.1.2; lidars at 192.168.1.173 and 192.168.1.166
- Embedded controller on serial port `/dev/rm_serial` at 460800 baud

## Build and run

1. In the workspace root: `source /opt/ros/humble/setup.bash`, then `rosdep install -r --from-paths src --ignore-src --rosdistro humble -y`.
2. Build with `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`, then `source install/setup.bash`.
3. Map: `ros2 launch rm_bringup sentry_bringup.launch.py navigation_only:=true debug_no_serial:=true slam:=True use_rviz:=true`. Check that `/map` is publishing.
4. Save the map: `ros2 run nav2_map_server map_saver_cli -f <map path>`. Stopping the launch also writes `scans.pcd` in the Point-LIO `PCD` folder.
5. Relaunch with `slam:=False map:=<map>.yaml`, set the start pose in RViz, move the robot to each point and read `ros2 run tf2_ros tf2_echo map gimbal_yaw_fake`. Enter x, y, yaw in `sentry_goals.yaml`.
6. Test scripted patrols from `sentry_mission.yaml`: launch with `enable_sentry_command_mux:=true enable_sentry_goal_executor:=true enable_sentry_mission_runner:=true enable_sentry_decision:=false`.
7. For matches, use the full launch command in README section 6 (`sentry_bt` on, `mission_runner` off, second lidar on). Replace its map and PCD paths and `initial_pose_yaw:=2.15` with values for your field.
8. Optional start at boot: copy `tools/sentry.service` to `/etc/systemd/system/`, make `tools/start_sentry_watchdog_systemd.sh` executable, run `sudo systemctl daemon-reload`, then `sudo systemctl enable --now sentry.service`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/blob/main/README.md) | Field guide in Chinese: mapping, point measurement, launch commands, parameters, debugging |
| `docs/sentry_decision_integration.md` | Decision layer boundaries, posture codes, referee field limits, debug commands |
| `docs/debugging_low_bandwidth.md` | More detail on low-load remote debugging |
| `src/rm_bringup/` | Main launch file, navigation parameters, lidar configs, velocity-to-`/nav_cmd` bridge |
| `src/rm_sentry_decision/config/` | `sentry_goals.yaml` (tactical points) and `sentry_mission.yaml` (scripted patrol) |
| `src/sentry_bt/` | Behavior tree node; thresholds and RFID bits are in `config/sentry_bt_params.yaml` |
| `src/rm_autoaim/` | Aim solution and gimbal commands; settings in `config/params.yaml` |
| `src/rm_vision/` | Armor plate detection |
| `src/rm_hw_bridge/` | Serial bridge to the embedded controller |
| `src/rm_interfaces/` | Custom ROS messages, including `NavCmd` |
| `src/third_party/pb2025_sentry_nav/` | SMBU navigation source, with `XMU_ADAPTATION.md` listing the changes made here |
| [`tools/`](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026/tree/main/tools) | Boot service, watchdog script and tmux launcher for the two-lidar setup |

## Good to know

- The coordinates in `sentry_goals.yaml` are placeholders. Every point must be measured again in the current map before the robot runs.
- The onboard computer only requests remote healing, remote ammo, revival and power rune actions. The embedded controller must convert them to referee system commands `0x0301` / `0x0120`; that work is described as still to be done.
- Arrival does not rely on Nav2 reporting success, because the robot could oscillate near a goal. By default a point counts as reached after 0.30 s within 0.45 m. A goal can also have its own radius and candidate points. Normal goals not reached in 10 s are marked failed.
- `mission_runner` (scripted) and `sentry_bt` (behavior tree) both publish `/sentry/intent`, so run only one. With the command mux on, `sentry_command_mux` publishes the final `/gimbal_cmd`.
- Default resupply starts at 35% health or 80 projectiles; the exit levels are 60% health and 120 projectiles. Arrival at supply is confirmed by RFID. If the RFID bits differ at the venue, change them in a copy of `sentry_bt_params.yaml`.
- The second lidar only limits speed for safety. It is not used for localization, mapping or costmaps. Relocalization with `small_gicp` is off by default.
- For another robot, change the lidar mounting pose (default z 0.35 m, pitch 0.3115 rad, yaw 1.5708 rad), body size (0.50 x 0.50 x 0.55 m), lidar IPs, serial device, `target_color` and the hard-coded `/home/rm/Desktop/SENTRY_FULL` paths.
- No license is stated for the repository as a whole. The bundled SMBU navigation code is Apache-2.0. The README also credits CSU's FYT2024_vision.
- The README gives no measured accuracy, speed or match results, and does not name the computer or camera model. `SENTRY_BT_HOTFIX_PLAN.md` in the root suggests the behavior tree was still being patched.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
