# Foray diesel_simulation: RMUL 2027 3v3 field in Gazebo (Zhaoqing University, 2027)

<!-- source: https://github.com/ZQU-Foray/diesel_simulation -->
<!-- section: autonomy/simulation -->
<!-- about: Gazebo Fortress and ROS 2 Humble simulation of the RMUL 2027 3v3 field, with maps and launch scripts for testing LiDAR localization and Nav2. -->

Simulates the RMUL 2027 3v3 field in Gazebo Fortress and feeds LiDAR and IMU data through odometry, localization and Nav2 path planning. Made by team Foray of Zhaoqing University as a test environment for its real robot. The README sets acceptance targets but does not say which are met.

[Repository](https://github.com/ZQU-Foray/diesel_simulation) · Python · Foray (Zhaoqing University) · 2027 · license: not stated · last change 2026-12-10

## What you need

- ROS 2 Humble
- Ignition Gazebo Fortress (gz-sim 6.18)
- `ros_gz_bridge` and `ros_gz_sim`
- `ign_sim_pointcloud_tool`, which adds the `time` field that `point_lio` needs to the simulated point cloud
- `point_lio` (upstream version) for odometry
- `foray_localization`, a separate repository, for localization
- `nav2_bringup` and `pb_omni_pid_pursuit_controller` for navigation
- Python 3 for the map scripts
- GPU passthrough for the full 10 Hz LiDAR rate; software rendering is slower

## Build and run

1. Optional, rebuild the prior point cloud: `python3 src/foray_simulation_bringup/scripts/make_pcd.py --field-package src/foray_rmul_2027_field --out src/foray_simulation_bringup/map/rmul_2027/rmul_2027.pcd`
2. After any map change, rebuild the manifest: `python3 src/foray_simulation_bringup/scripts/make_manifest.py --map-dir src/foray_simulation_bringup/map/rmul_2027 --out src/foray_simulation_bringup/map/rmul_2027/manifest.yaml`
3. Run the map and field asset tests: `colcon test --packages-select foray_rmul_2027_field foray_simulation_bringup`
4. Start the whole chain: `src/foray_simulation_bringup/scripts/sim_up.sh`. The target is a full start within 300 s.

## Where things are

| Path | What is there |
|---|---|
| `src/foray_rmul_2027_field/worlds/rmul_2027.sdf` | The Gazebo world of the field, the only one delivered |
| `src/foray_rmul_2027_field/models/rmul_2027/` | Field meshes split into parts (DAE) with textures |
| `src/foray_rmul_2027_field/maps/rmul_2027/` | Official PGM/YAML grid map and parameters checked against the STEP model |
| `src/foray_rmul_2027_field/docs/` | Field specification and STEP audit |
| `src/foray_simulation_bringup/` | Launch files, configuration, maps and scripts |
| `src/foray_simulation_bringup/map/rmul_2027/` | PCD, PGM and `manifest.yaml` used by localization |
| `src/foray_simulation_bringup/scripts/` | `make_pcd.py`, `make_manifest.py` and `sim_up.sh` |
| `src/foray_simulation_bringup/test/` | Regression tests for manifest hashes and map agreement |
| [`docker/`](https://github.com/ZQU-Foray/diesel_simulation/tree/main/docker) | Docker files; the README does not describe them |
| [`plan.md`](https://github.com/ZQU-Foray/diesel_simulation/blob/main/plan.md) | Progress and project phases |
| [`decision.md`](https://github.com/ZQU-Foray/diesel_simulation/blob/main/decision.md) | Main design decisions, including the simulator choice (D1) |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/ZQU-Foray/diesel_simulation/blob/main/THIRD_PARTY_NOTICES.md) | Sources and licenses of third-party material |

## Good to know

- The README gives no install or `colcon build` steps and does not explain `docker/`. Check that folder and `plan.md` first.
- Localization, navigation algorithms and interfaces are not included. They belong to `foray_localization`, `foray_navigation` and `foray_interfaces`, so the full chain needs code from outside this repository.
- Simulated LiDAR: 32 lines, 1875 points per line, nominal 10 Hz on `/livox/lidar`, modeled on the MID-360 rate. The README reports at least 6.5 Hz with software rendering and 10 Hz with GPU passthrough. IMU: 200 Hz on `/livox/imu`.
- Targets, not reported results: localization OK within 10 s, with error under 0.30 m and 5 degrees, and Nav2 reaching the far side of the tunnel (0.2495 m clearance).
- Topic names match the team's real robot workspace, so one algorithm configuration serves both. Another robot needs the same topic names or remapping, and its own Nav2 tuning.
- The point cloud map is sampled from the field meshes at 8 cm (102433 points). It must overlap the official grid map with an occupancy IoU of at least 0.90.
- Points higher than 2 cm count as obstacles. The 10 mm central zone and 3 mm supply pad are drivable; the 200 mm high ground and 420 mm walls are not.
- Localization must refuse to start if a map file differs from its hash in `manifest.yaml`. Regenerate the manifest with the script, do not edit hashes by hand, and keep the map files at their paths relative to it.
- No license is stated for the repository. Field geometry follows the RMUL 2027 rules V1.0.0, and meshes and maps come from a third-party transfer package. Read `THIRD_PARTY_NOTICES.md` before reuse.

## Known problems and fixes

- **rmul_2027 simulation: localization differs from Gazebo ground truth by up to 43 cm, changing with heading** Still open. After localization PR #27 the worst error fell to 19.8 cm, still above the 7.35 cm clearance per side in the tunnel. Do not use simulated localization to judge tunnel passage or wall contact. Gazebo's own pose is accurate to under 1 mm, so compare against that. ([issue 26](https://github.com/ZQU-Foray/diesel_simulation/issues/26))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
