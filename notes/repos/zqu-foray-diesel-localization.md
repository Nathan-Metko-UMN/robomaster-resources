# diesel_localization: prior-map LiDAR localization (Foray, Zhaoqing University, 2027)

<!-- source: https://github.com/ZQU-Foray/diesel_localization -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Humble localization for sentry and infantry: matches MID360 scans to a prebuilt map with GICP at 5 Hz and flags moving objects; map-building tools are not included. -->

ROS 2 Humble packages from team Foray that locate a sentry or infantry on a prebuilt point cloud map using a Livox MID360, and report moving objects that do not fit the map. The README documents the pipeline in detail but gives no measured field accuracy. Automatic global relocalization is only a skeleton.

[Repository](https://github.com/ZQU-Foray/diesel_localization) · C++ · Foray (Zhaoqing University) · 2027 · license: not stated · last change 2026-12-24

## What you need

- Livox MID360 LiDAR, point cloud on `/livox/lidar` at 10 Hz
- Linux with ROS 2 Humble (CI uses the `ros:humble` container)
- PCL 1.10 or newer (default GICP backend)
- Eigen3 and yaml-cpp
- `point_lio` running as a separate process, odometry on `/aft_mapped_to_init` at 100-200 Hz
- Foray repositories `diesel_interfaces` and `diesel_platform`, listed as upstream dependencies
- A prebuilt map: PCD cloud, PGM 2D grid and `manifest.yaml` with SHA-256 hashes
- Static TF from `base_footprint` to the LiDAR and to the odometry child frame
- ONNX Runtime (optional, off by default)

## Build and run

1. Clone: `git clone git@github.com:ZQU-Foray/diesel_localization.git`, then `cd diesel_localization`. The repository root is the colcon workspace root.
2. Install dependencies: `rosdep install -y -r --from-paths src --ignore-src --rosdistro humble`
3. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`. Without PCL, add `-DDIESEL_WITH_PCL=OFF` to use a less accurate built-in ICP.
4. Make a map with outside tools: PCD and 2D grid from the same mapping run, same frame and origin, described in `manifest.yaml`. The origin is the field center, with +X from red to blue.
5. Start `point_lio` and the LiDAR driver separately, and publish a static TF `base_footprint` to `body` (the child frame hard-coded in `point_lio`).
6. Run `source install/setup.bash`, then `ros2 launch diesel_localization_bringup localization.launch.py config_name:=sentry.yaml map_manifest:=/path/to/map/manifest.yaml`
7. For infantry use `config_name:=infantry.yaml`. To test without a robot, run the same launch and replay a recording with `ros2 bag play <recorded_bag> --clock`.
8. If the pose is lost or the start is not at the map origin, call the `localization/relocalize` service with an initial `map` to `base_footprint` pose.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZQU-Foray/diesel_localization/blob/main/README.md) | Interfaces, full parameter tables, health states, map format, known gaps |
| `src/diesel_localization_core` | ROS-free logic: poses, health state machine, pose source selection, map manifest |
| `src/diesel_localization_map` | ROS-free PCD map loading, 2D grid, GICP and fallback ICP, residual clustering |
| `src/diesel_localization_ros` | Nodes, TF, messages, relocalize service, map server |
| `src/diesel_localization_bringup` | Launch file and per-robot parameter files for sentry, infantry and heavy |
| `src/diesel_localization_relocalization` | Unfinished global relocalization skeleton, not used by any node |
| [`decision.md`](https://github.com/ZQU-Foray/diesel_localization/blob/main/decision.md) | Numbered design decisions (D16, D23 and so on) cited throughout the README |
| [`plan.md`](https://github.com/ZQU-Foray/diesel_localization/blob/main/plan.md) | Open questions and the list of known problems to fix |
| [`tree.md`](https://github.com/ZQU-Foray/diesel_localization/blob/main/tree.md) | Folder layout and naming rules |
| `scripts/ci/` | CI checks, including parameter consistency and test coverage of robot settings |

## Good to know

- No online SLAM during matches. `point_lio` supplies odometry only; GICP against the map runs at up to 5 Hz, `map` to `odom` TF is published at 20 Hz and the state message at 50 Hz.
- Map-building and map-checking tools are not in this repository, and maps are not in git. You must produce your own map in the manifest format.
- If the TF from `base_footprint` to the odometry child frame is missing, every cloud is dropped and the state stays at `INITIALIZING`. Do not publish it in the reverse direction, which breaks the TF tree.
- Consumers must check `pose_valid` before using a pose. States are `INITIALIZING`, `OK`, `DEGRADED` and `LOST`; the TF stops in `LOST`. A missing or invalid map also forces `LOST`.
- Directions the scan cannot constrain are left to odometry instead of being corrected. This and the 6-dimensional EKF are off in the code defaults; `sentry.yaml` turns the direction limit on.
- No field accuracy result is given. The simulation target is state `OK` within 10 s, position error under 0.30 m and heading error under 5 degrees. The README cites about 0.10 m residual on a 0.25 m voxel map.
- Known gaps: `map` to `odom` TF is not usable with an external pose source alone, and the `LOST` reason text can wrongly blame a processing backlog. LiDAR is described as a single point of failure.
- Thresholds are starting values for the 2027 12 m x 8 m field and MID360 noise; the README says to calibrate them from recordings before a match. `heavy.yaml` is reserved and not used in 2027 3v3.
- No license is stated. The README is in Chinese. Windows builds with ROS 2 and PCL have never been verified.

## Known problems and fixes

- **Relocalization settles 0.30 m off but reports state=OK, confidence about 0.90, pose_valid=true** The CAD-made prior map held both faces of the 0.3 m walls, so GICP matched the wrong one. Keep only faces visible from inside the field. Dropping points with no free space 0.12 m along the normal cut the error from 0.426 m to 0.002 m. Closed as fixed. ([issue 15](https://github.com/ZQU-Foray/diesel_localization/issues/15))
- **localization_node dies with exit code -11: "cloud (19) is less than k_correspondences_ (20)"** GICP segfaults when a frame has under 20 valid points, e.g. robot placed inside an obstacle in simulation. The map frame vanishes while point_lio keeps publishing, so it looks like drift. Suggested, not confirmed: skip such frames before align(), and set respawn in the launch file. ([issue 18](https://github.com/ZQU-Foray/diesel_localization/issues/18))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
