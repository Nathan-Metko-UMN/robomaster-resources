# robomaster-sentry-nav: ROS 2 Humble sentry navigation and debugging notes, 2027

<!-- source: https://github.com/qbb233zs/robomaster-sentry-nav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation with Mid-360, Point-LIO, small-GICP, Nav2 and a behavior tree; notes on deadlock and timestamp fixes, with source in a v3.0 release zip. -->

Navigation and integration record for a RoboMaster sentry: Mid-360 mapping, localization, Nav2 planning, serial link to an STM32 chassis, behavior tree and Gazebo simulation. Team not stated; one document title mentions CCUTVision. The Git tree holds documents and a lab map; the v3.0 source is described as a release zip.

[Repository](https://github.com/qbb233zs/robomaster-sentry-nav) · 2027 · license: not stated · last change 2026-10-22

## What you need

- Ubuntu 22.04
- ROS 2 Humble with Nav2 (Theta* global planner, omnidirectional PID/MPC controller)
- Livox Mid-360 lidar with IMU
- Point-LIO, slam_toolbox, small-GICP
- PCL and Eigen
- Ignition Gazebo 6 for simulation (RMUL 2027 3V3 field)
- STM32 embedded controller on a 115200 baud serial link with CRC16
- Omnidirectional chassis with gimbal

## Build and run

1. Get `robomaster-sentry-nav-v3.0-public.zip` and its `.sha256` file from the GitHub Releases page; cloning the repository does not give you the source.
2. Check the zip against the checksum, then follow the robot operation guide in `docs/operations/` (Chinese). The README itself gives no build or launch commands.
3. For mapping and sending goal points with the Mid-360, follow the guide in `docs/bringup/` (Chinese).
4. Replace the `192.0.2.x` placeholder addresses in the documents with those of your own network before using a real robot.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qbb233zs/robomaster-sentry-nav/blob/main/README.md) | Overview, data flow diagram, main fixes and version history |
| `docs/operations/` | Guide to running the sentry robot |
| `docs/bringup/` | Mid-360 mapping and goal point guide |
| `docs/integration/` | How the serial driver and navigation connect |
| `docs/bugfixes/` | Root cause of the tf2 deadlock, the fix and how to roll it back |
| `docs/verification/` | Offline behavior tree verification report |
| `docs/versions/` | Differences between v1.0 and v3.1 |
| [`maps/`](https://github.com/qbb233zs/robomaster-sentry-nav/tree/main/maps) | Lab map `lab9`: 2D grid, metadata and preview, covering the lab and the corridor outside |
| [`RELEASE_UPLOAD.md`](https://github.com/qbb233zs/robomaster-sentry-nav/blob/main/RELEASE_UPLOAD.md) | The author's steps for publishing the release files |

## Good to know

- No open-source license. The README says that lack of explicit authorization does not mean commercial reuse or redistribution is allowed. Ask the author before reusing code.
- Mapping deadlock: `obstacle_scan` sometimes fell to 0 Hz and `/map` froze. The cause was a lock-order deadlock between `MessageFilter::waitForTransform` and the TF listener thread. The fix does the TF lookup in the cloud callback and drops frames when TF is too old.
- Timestamp fixes: `map -> odom` is published with the current node time, the controller restamps its input pose, and a local plan older than 0.5 s bypasses the sync wait that could stop velocity output.
- small-GICP publishes TF from its own thread, guards results with a mutex, and limits translation and rotation corrections to reduce localization jumps.
- Behavior tree: the sentry goes home at the low-health threshold of 300 and resumes patrol at 580. Goals have inner and outer 45 s timeouts with retries, and count as reached after 1 s within 0.20 m.
- For another robot, check `cmd_vel_yaw_offset_deg: 90.0` on the serial side, the velocity topic `/red_standard_robot1/cmd_vel`, the patrol points and the map. ROS axes are x forward, y left, z up.
- Velocity frame handling changed between versions: v1.1 compensated with the chassis angle from `odom -> base_footprint`; v2.0 returned the gimbal-to-chassis conversion to embedded control.
- v3.0 is the only source version offered publicly. v3.1 is file-for-file identical, so it adds nothing. The full vision algorithms are excluded, but the zip is said to include `rm_serial_driver` and `auto_aim_interfaces`.
- The demo video is still marked as to be added. The README reports stable bench and robot mapping after the deadlock fix but gives no figures for localization accuracy or speed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
