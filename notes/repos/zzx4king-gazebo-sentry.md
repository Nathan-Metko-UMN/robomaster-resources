# gazebo_sentry: 2026 sentry simulation and navigation on ROS 2 Jazzy, Gazebo Harmonic

<!-- source: https://github.com/zzx4king/gazebo_sentry -->
<!-- section: autonomy/simulation -->
<!-- about: ROS 2 Jazzy and Gazebo Harmonic simulation of a 2026 omni wheel sentry with Mid360, FAST-LIO2, ICP localization and Nav2 single-goal navigation, tested on a flat arena. -->

Simulates an omni wheel RoboMaster 2026 sentry with a 3-axis gimbal and Livox Mid360, and runs mapping, localization and navigation to a single goal. Published by GitHub user zzx4king; team not stated. It runs in simulation, but calibration against the real robot and full closed-loop tests are unfinished.

[Repository](https://github.com/zzx4king/gazebo_sentry) · C++ · 2026 · license: not stated · last change 2026-09-11

## What you need

- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo Sim Harmonic
- colcon
- Nav2 (navigation2)
- Network access on the first KISS-Matcher configure, which pulls the ROBIN dependency from GitHub
- Optional: RGL lidar backend; Gazebo `gpu_lidar` is the alternative

## Build and run

1. Run `source /opt/ros/jazzy/setup.bash`.
2. Build the simulation: `cd rm_sim_26`, then `colcon build --symlink-install`.
3. Build the control workspace: `cd ../rm_control_26`, then `colcon build --symlink-install`.
4. Set `robot_model` and `lidar_mode` (`auto`, `rgl` or `gpu_lidar`) in `rm_sim_26/config/sim_config.yaml`.
5. Start the simulation from `rm_sim_26`: `source install/setup.bash`, then `ros2 launch rm_sim_26 rmuc_2025_sim.launch.py`.
6. Check that the sentry is at its spawn point (-5, 0) with yaw 0. If it has moved, reset it with the `gz service -s /world/default/set_pose` command in the README.
7. From the repository root run `./scripts/start_navigation.sh` (add `--no-rviz` to skip both RViz windows). It starts Nav2 only after localization converges.
8. Send a target with 2D Goal Pose in RViz. If something fails, read the logs in `logs/navigation/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zzx4king/gazebo_sentry/blob/main/README.md) | Setup, topic list, navigation steps and known pitfalls (Chinese) |
| [`rm_sim_26/`](https://github.com/zzx4king/gazebo_sentry/tree/main/rm_sim_26) | Gazebo workspace: robot and field models, sensors, motion plugins |
| `rm_sim_26/config/sim_config.yaml` | Robot model and lidar mode settings |
| `rm_sim_26/models/rmul_2026` | 2026 University League (RMUL) field model, not used by the current world |
| [`rm_control_26/`](https://github.com/zzx4king/gazebo_sentry/tree/main/rm_control_26) | FAST-LIO2, ICP localization, point cloud to laser scan, Nav2, control and map conversion packages |
| `rm_control_26/maps/` | Saved point cloud and grid maps; `world1` is the one navigation uses |
| `rm_control_26/src/KISS-Matcher/` | KISS-Matcher global point cloud registration, ported from ROS 2 Humble to Jazzy |
| [`scripts/`](https://github.com/zzx4king/gazebo_sentry/tree/main/scripts) | Helper scripts to start simulation, mapping and navigation, and to clean up processes |
| `scripts/start_navigation.sh` | One-command start for localization and Nav2; clears leftover navigation processes first |

## Good to know

- Navigation has been run on a flat, enclosed 20 m x 15 m test arena, which is what `rmul_2026_world.world` now contains despite its name. The real RMUL 2026 field model is included, but using it means building a new map, and navigation there is not yet verified.
- The Mid360 sits on the big yaw axis of the gimbal. The navigation script locks big yaw at 0 because turning it changes the lidar extrinsics and makes localization drift, so navigating while that axis rotates is not supported.
- Geometry, mass and inertia come from CAD. Mass, inertia, joint limits and gimbal PID still need calibration with real measurements, and contact at steps and mesh edges still needs better collision bodies.
- The `world1` map predates a lidar frame fix, so the script uses a non-zero initial pose to compensate. After rebuilding the map with the fixed LIO, set `--x/--y/--z/--yaw` to zero.
- Reported KISS-Matcher result: an 80 s driving cloud matched to the `world1` map with 0.2 degree yaw error and under 4 cm translation error in 0.13 s. Use resolution 0.2 to 0.3; 0.5 did not converge in this arena.
- To restart the simulation, stop navigation first with `pkill -f start_navigation.sh`, restart, return the robot to spawn, then rerun the script. If localization drifts, check that `/fastlio2/lio_odom` has exactly 1 publisher.
- Nav2 `transform_tolerance` values were raised on purpose because TF timestamps lag when the simulation runs slower than real time. Do not restore the defaults.
- For another robot, expect to replace the robot model and lidar pose. Main interfaces are `/cmd_vel`, `/livox/lidar`, `/livox/imu` and `/gimbal/big_yaw/cmd_pos`, `/gimbal/small_yaw/cmd_pos`, `/gimbal/pitch/cmd_pos`.
- No license is stated. The README does not explain how to install Nav2 or RGL. It says `scripts/` covers mapping but gives no steps for building a new map. It describes no auto-aim, referee system or real-robot deployment.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
