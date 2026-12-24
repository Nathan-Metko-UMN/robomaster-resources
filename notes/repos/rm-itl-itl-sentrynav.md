# ITL_SentryNav: ROS 2 sentry navigation and decision workspace, Team ITL, season 2027

<!-- source: https://github.com/RM-ITL/ITL_SentryNav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation and decision stack from Team ITL for a MID360 lidar, with a 2027 referee system driver and a 3v3 RMUL simulation; detailed docs are private. -->

Team ITL's ROS 2 Humble workspace for a sentry with a MID360 lidar. It covers localization, terrain analysis, Nav2 planning, the serial link to the robot, a 2027 referee system driver and a decision engine, plus a 3v3 RMUL 2027 simulation. Detailed docs are kept private.

[Repository](https://github.com/RM-ITL/ITL_SentryNav) · Python · ITL (Civil Aviation University of China) · 2027 · license: not stated · last change 2026-12-14

## What you need

- ROS 2 Humble, with `colcon` to build
- MID360 lidar with IMU data for Point-LIO
- Nav2 with the MPPI controller and Smac2D planner
- `point_lio` and `small_gicp_relocalization` packages
- Serial device at `/dev/gimbal` for the robot link (wire protocol v4)
- Serial connection to the referee system (2027 protocol)
- Onboard computer: the default deployment target is named `nuc13`

## Build and run

1. Load ROS: `source /opt/ros/humble/setup.bash`
2. Build from the repository root: `colcon build --base-paths src`, then `source install/local_setup.bash`
3. List the robot, development and verification commands: `./nav.sh help`
4. Try the full simulation first: `./nav.sh sim --policy utility --gui --rviz`. For the auto-aim bench alone, with no navigation and firing disabled: `./nav.sh sim autoaim`
5. Run the regression checks: `./nav.sh test` for software and configuration, `./nav.sh sim verify --scenario all` for the two full-stack simulation scenarios
6. Edit settings only in the root `config/` folder, which is the single hand-maintained source of runtime configuration
7. Preview the source sync and build plan for the robot computer: `./nav.sh migrate --dry-run`
8. On the robot, start mapping or navigation with `./nav.sh first-trial`. Use `./nav.sh debug-session` for multi-window debugging and `./nav.sh status` to check serial ports, disk and core nodes

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-ITL/ITL_SentryNav/blob/main/README.md) | Pipeline summary, folder overview and main commands (Chinese) |
| [`nav.sh`](https://github.com/RM-ITL/ITL_SentryNav/blob/main/nav.sh) | Single entry point for simulation, tests, robot start, status, cleanup and deployment |
| [`src/`](https://github.com/RM-ITL/ITL_SentryNav/tree/main/src) | ROS 2 package sources |
| [`config/`](https://github.com/RM-ITL/ITL_SentryNav/tree/main/config) | Runtime settings, grouped into sensors, localization, perception, planning, control, communication, robot, profiles and machines |
| [`scripts/`](https://github.com/RM-ITL/ITL_SentryNav/tree/main/scripts) | Configuration generation and checks, recording and replay, safety chain verification |
| [`tools/`](https://github.com/RM-ITL/ITL_SentryNav/tree/main/tools) | Helper scripts for direct serial access and bench calibration; not part of the normal runtime |
| [`SOURCE_LOCK.json`](https://github.com/RM-ITL/ITL_SentryNav/blob/main/SOURCE_LOCK.json) | Content lock for third-party upstream source, checked by `scripts/check_source_lock.py` |
| [`assets/`](https://github.com/RM-ITL/ITL_SentryNav/tree/main/assets) | Present in the file list; contents not described |

## Good to know

- Data flow: MID360, `sentry_sensor_pipeline`, `point_lio` with `small_gicp_relocalization`, `terrain_analysis(_ext)`, Nav2, `sentry_frame_adapter`, then `sentry_bridge`. `referee_driver` and `sentry_brain` sit on top.
- Localization safeguards: Point-LIO pauses map insertion when the IMU saturates. Relocalization has a degeneracy gate based on `H_tt` and smooths the pose with an SE(3) exponential moving average.
- `sentry_frame_adapter` adapts velocity commands and contains a `safety_gate`. `sentry_bridge` is event-driven and takes exclusive use of `/dev/gimbal`, so another program cannot share that port.
- `sentry_brain` supports scripted and utility-based decisions. The Nav2 behavior tree reuses stable paths.
- The serial protocol v4 specification, embedded control handover, launch parameter table, package list, configuration notes and operating guide are in a private `docs/` repository. Expect to work these out from the source.
- To use another robot, plan to match your embedded controller to wire protocol v4 or rewrite `sentry_bridge`, and to review the settings in `config/`. The README gives no porting guide.
- `sentry_diagnostics` and `sentry_odin_overlay` are skipped by default through `COLCON_IGNORE`.
- The README lists no dependency installation steps, simulator name, robot dimensions or measured results. `./nav.sh test` includes a docs check, which may depend on the private `docs/` folder.
- No license is stated for the repository, so ask the team before reusing its code. Third-party packages in the workspace keep their own upstream documentation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
