# navi_minco_bit: ROS 2 sentry navigation stack, Zhuimeng (Beijing Inst. of Tech.), 2026

<!-- source: https://github.com/Walker152/navi_minco_bit -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation stack from BIT's Zhuimeng team (2026) with two MID-360 lidars, Point-LIO, ROGMap, MINCO planning, 100 Hz MPC and behavior tree decisions. -->

Full ROS 2 Humble autonomy stack for an omnidirectional sentry: dual-lidar odometry, 3D mapping, MINCO trajectory planning, MPC control, behavior tree decisions and referee/chassis communication. It is the team's 2026 robot code, with values set for that one vehicle.

[Repository](https://github.com/Walker152/navi_minco_bit) · C++ · DreamChaser (Beijing Institute of Technology) · 2026 · license: Apache-2.0 · last change 2026-09-05 · **[Code tour](../code-tours/walker152-navi-minco-bit.md)**

## What you need

- Ubuntu 22.04 with ROS 2 Humble Desktop, C++17 compiler
- Onboard computer used by the team: Intel NUC 13, Core i5-1340P, 32 GB RAM
- 2 x Livox MID-360 lidar (a single-lidar launch file is also provided)
- Omnidirectional chassis whose embedded controller accepts world-frame velocity commands
- Livox-SDK2, small_gicp and Sophus (C++ versions), installed from source
- Nav2, spatio-temporal voxel layer (STVL), BehaviorTree.CPP v3
- PCL, Eigen3, OpenMP, yaml-cpp, glog, fmt; OpenCV optional for map tools
- qpOASES (fallback copy included in the repository)
- GNOME desktop, only for the one-command script `start.bash`

## Build and run

1. Clone into the path `start.bash` expects: `git clone --branch rog_map_work --single-branch https://github.com/Walker152/navi_minco_bit.git ~/2025-sentry-navi`
2. In the workspace, install the README's apt package list, then run `rosdep update` and `rosdep install --from-paths src --ignore-src -r -y`. Some system libraries may still need manual installation.
3. Install Livox-SDK2, small_gicp and Sophus from source, following each project's own instructions.
4. In the workspace, source ROS 2 Humble, run `./build.bash`, then `source install/setup.bash`. To fit your RAM: `MEM_LIMIT_GB=24 MEM_PER_WORKER_GB=2 ./build.bash`
5. Set IPs and the rear-to-front extrinsic in `mixed_MID360_config.json` and `mixed_MID360_component.yaml`. Then set `mid360.yaml`, the offsets in `sentry1.yaml`, and the static TF in `navigation2.launch.py`.
6. Start lidars and odometry: `ros2 launch point_lio mixed_livox_pointlio_intra_process.launch.py`. For one lidar use `single_livox_pointlio_intra_process.launch.py`.
7. Start navigation: `ros2 launch navi2 navigation2.launch.py map:=/absolute/path/to/map.yaml`. ROGMap loads its own prior map, so also set `projection.prior_map.yaml_path` in `sentry1.yaml`.
8. Start decisions and communication: `ros2 launch bt_manager bt_manager.launch.py` and `ros2 launch communication com.launch.py`. After calibration, `bash start.bash` starts everything; lift the wheels or have an emergency stop ready.

## Where things are

| Path | What is there |
|---|---|
| `src/navigation/navi2_bringup/params/sentry1.yaml` | Main parameters for planner, controller and ROGMap |
| `src/navigation/navi2_bringup/launch/navigation2.launch.py` | Navigation launch: default map, static transforms, red/blue minimap transforms |
| `src/navigation/minco_planner/` | Path search, MINCO optimization, state machine, safety checks and recovery; has its own README |
| `src/navigation/minco_controller/` | Nav2 controller plugin with the SE(2) MPC; has its own README |
| `src/navigation/communication/` | Referee system and chassis link; has its own README |
| `src/decision/bt_manager/` | Behavior tree, match strategy and blackboard; has its own README |
| `src/perception/livox_ros_driver2/` | Lidar driver with two-lidar merging; IPs and extrinsics are in `config/` |
| `src/perception/Point-LIO/` | Lidar-inertial odometry; see `config/mid360.yaml` and `src/laserMapping.cpp` |
| `src/perception/rog_map/` | 3D occupancy map, terrain projection and signed distance field (ESDF) |
| `src/utils/` | Point cloud, PGM map, distance field and elevation tools, including a map editor in `pcd_trans` |
| [`start.bash`](https://github.com/Walker152/navi_minco_bit/blob/master/start.bash) | Starts the whole robot stack, PTP time sync and rosbag recording |
| [`AGENTS.md`](https://github.com/Walker152/navi_minco_bit/blob/master/AGENTS.md) | Read with `CONTRIBUTING.md` before changing the code |

## Good to know

- Two planning modes: PRIORMAP uses a prior Nav2 map for global guidance and ROGMap for local obstacles; EXPLORATION searches ROGMap alone. PRIORMAP is the configured mode.
- Configured values, not measured results: 0.05 m map resolution, 10 x 10 x 1.5 m sliding window, 20 Hz planning, 100 Hz control, 0.5 s MPC horizon, limits of 3.0 m/s, 2.0 m/s^2 and 5.0 rad/s. The README gives no benchmark figures.
- For another robot, change IPs, extrinsics, map paths, map origin and minimap transforms. The lidar-to-center y offset is +0.20 m in Point-LIO and ROGMap but -0.20 m in planner and controller. Keep them consistent; `laserMapping.cpp` hard-codes one copy.
- The configured height scan spans 1.70 m but the map window is only 1.50 m tall, so the scan is clipped. Recalculate both for your lidar height. The README also disagrees with itself on the Point-LIO blind radius (0.35 m and 0.45 m); check `mid360.yaml`.
- Obstacle clearance and motion limits are soft costs with no safe-corridor hard constraint. Sampled checks before publishing can reject a bad trajectory but cannot prevent the optimizer from producing one.
- The authors say reaction to moving obstacles is still not quick enough. The planner also forces warm-start velocity and acceleration to offset chassis tracking error, which makes its boundary states inconsistent.
- Terrain classes come from height differences in each map column. Slopes are not segmented, so telling the fortress from an ordinary slope still depends on the prior map and tuned parameters.
- `start.bash` assumes `~/2025-sentry-navi`, GNOME Terminal and sudo, so use the separate launch files over SSH. `simlation.bash` and simulation packages are listed, but the README has no simulation steps.
- Root license is Apache-2.0; bundled third-party code may differ, so check each folder. The authors ask for credit to this project and its sources. They name USTC's 2025 sentry technical report as a key reference for the overall architecture.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
