# Code tour: HWSentryNav26: ROS 2 navigation for a wheel-legged sentry (Hello World, ZJU, 2026)

<!-- source: https://github.com/Polyacetone/HWSentryNav26 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Jazzy navigation stack for a wheel-legged sentry: Mid-360 odometry, map localization, obstacle prediction, step-aware planning and MPC chassis control. -->

ROS 2 Jazzy C++ stack that takes Mid-360 lidar and IMU data, localizes the sentry, plans over steps and slopes, and sends chassis commands. It runs on an onboard computer with Ubuntu 24.04. The code looks complete, but the maps, the custom messages and the serial link are not in this repo.

[Repository](https://github.com/Polyacetone/HWSentryNav26) · Hello World (Zhejiang University) · 2026 · license: MIT · commit `f5f9412` of 2026-08-14 · [README notes](../repos/polyacetone-hwsentrynav26.md)

## How it runs

1. Lidar input: `mid360_driver/src/mid360_driver_node.cpp` receives Mid-360 UDP packets on an Asio thread, drops invalid points, and publishes `/mid360_driver/lidar` every 0.05 s and `/mid360_driver/imu`.
2. Odometry: `small_glim/src/small_glim_node.cpp` takes that cloud plus `/serial_bridge/imu_raw`, runs `CloudPreprocessor` and `AsyncOdometryEstimation`, and publishes `/small_glim/odometry`, `registered_cloud` and `ivox_cloud`.
3. Localization: `odom_localizer/src/odom_localizer_node.cpp` picks a start pose by robot color, aligns clouds to a prior PCD map with GICP every 1 s, rejects poor fits or jumps, and broadcasts the `map` to `odom` TF at 1 Hz.
4. Static map: `map_server/src/map_server_node.cpp` loads a `.msgpack` navigation map by robot color and publishes a cost map and a direction map (angle, magnitude, terrain label 0-6) at 1 Hz.
5. Moving obstacles: the same node compares local cloud points with the global cloud. `object_tracker.cpp` tracks clusters and `prediction_cost_map_renderer.cpp` draws 20 future maps, 0.1 s apart, sent on `/map_server/local_cost_maps`.
6. Control cycle: in `nav_executor/src/nav_executor_node.cpp`, each valid `/serial_bridge/chassis_status` message calls `control_tick()`. It checks that maps and pose exist, updates the route position, then runs the task and executor layers.
7. Tasks: `nav_executor/src/task_manager/task_manager.cpp` takes goals from `/decision/nav_goal`, sends plan requests and discards stale results. `route_monitor.cpp` triggers a replan if the route is lost, blocked, or needs power the robot lacks.
8. Planning: `nav_executor/src/path_planner/path_planner.cpp` works in its own thread: spatial A*, kinodynamic A*, MINCO smoothing, then a speed profile. `validate_path_environment()` rejects paths that hit obstacles or cross steps at a bad angle.
9. Execution: `nav_executor/src/path_executor/path_executor.cpp` runs a state machine (`FOLLOW`, `STEPPING`, `FIXED`, `HAZARD_RECOVERY`, `STUCK_REVERSE` and others) and calls `MPCSolver` in most of the moving states.
10. Output: the executor produces `velocity`, `omega`, `mode` and `step_dist_cm`. `nav_executor_node.cpp` publishes the command on `/nav_executor/chassis_cmd` and diagnostics on `/nav_executor/debug/diag`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Polyacetone/HWSentryNav26/blob/f5f941288197e14c867d711a4c4cd85bfd7a3194/README.md) | Feature list, dependency versions and build commands (Chinese) |
| TUTORIAL.md, DESIGN.md, DEMO.md, DEPLOY.md | Beginner guide, architecture, demo without a robot, and real-robot deployment. Contents were not shown to this tour |
| [`nav_executor/config/node_params.yaml`](https://github.com/Polyacetone/HWSentryNav26/blob/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/config/node_params.yaml) | All topic names of the main node, chassis timeout and debug outputs |
| [`nav_executor/include/nav_executor/nav_executor_node.hpp`](https://github.com/Polyacetone/HWSentryNav26/blob/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/include/nav_executor/nav_executor_node.hpp) | Best overview of the main node: every subscription, publisher, component and cached state |
| [`nav_executor/src/nav_executor_node.cpp`](https://github.com/Polyacetone/HWSentryNav26/blob/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/src/nav_executor_node.cpp) | ROS callbacks and `control_tick()`, the main cycle |
| [`nav_executor/src/task_manager/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/src/task_manager) | `TaskManager` (goals, plan requests, retries) and `run_route_monitor()` (reasons to replan) |
| [`nav_executor/src/common/environment/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/src/common/environment) | `CostMap`, `DirectionMap`, terrain rules, and how static, moving and step costs are merged |
| [`nav_executor/src/path_planner/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/src/path_planner) | `path_planner.cpp` ties together `search/` (A* stages), `trajectory/` (MINCO, speed profile) and `numerics/` |
| [`nav_executor/src/path_executor/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/src/path_executor) | `path_executor.cpp`, state machine and step control in `state/`, MPC and observer in `mpc/`, stuck and safety checks in `monitoring/` |
| [`nav_executor/config/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/nav_executor/config) | Seven YAML files: planner, executor, task, terrain, capability and kinematic settings. Only `node_params.yaml` was shown |
| [`map_server/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/map_server) | Static map loading, moving-obstacle detection, tracking and predicted cost maps |
| [`small_glim/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/small_glim) | Lidar-inertial odometry based on GLIM, plus raw map recording. Five parameter files in `config/` |
| [`odom_localizer/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/odom_localizer) | One source file: GICP alignment to the prior map and the `map` to `odom` TF |
| [`mid360_driver/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/mid360_driver) | Livox Mid-360 UDP driver with its own MIT license |
| [`utils/cpp/offline_mapping_optimizer/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/utils/cpp/offline_mapping_optimizer) | Offline tool that turns recorded frames into a cleaned `optimized_map.pcd` |
| [`utils/py/`](https://github.com/Polyacetone/HWSentryNav26/tree/f5f941288197e14c867d711a4c4cd85bfd7a3194/utils/py) | Scripts for lidar-IMU calibration, cloud and map editing, MPC model identification, test messages and TF |

## To run it on your robot

- Build `HWSentryCommon26` in the same workspace for `interfaces` and `common_libs`. Supply `/serial_bridge/chassis_status`, `comp_stage`, `robot_status` and `imu_raw`, plus goals on `/decision/nav_goal`. No serial or decision node is in this file tree.
- Lidar network: set `host_ip` (192.168.1.50) in `mid360_driver/config/params.yaml` to the onboard computer's address.
- Sensor mounting: replace `T_lidar_imu` (x, y, z in m, then quaternion x, y, z, w) and the IMU noise and saturation limits in `small_glim/config/params_sensors.yaml`. `utils/py/calib/calibrate_lidar_imu.py` is the calibration script.
- IMU source: `imu_sub_topic` in `small_glim/config/params_node.yaml` is `/serial_bridge/imu_raw`, not the Mid-360's own IMU. If you switch, also check `acc_scale`, the frame names and `T_lidar_imu`.
- Maps: supply your own files and set `blue_nav_map_filename`, `red_nav_map_filename`, `default_nav_map_filename` and `cloud_filename` in `map_server/config/params.yaml`, plus `cloud_filename` in `odom_localizer/config/params.yaml`.
- Start poses: `startup.initial_transform` in `odom_localizer/config/params.yaml` holds blue, red and default `map` to `odom` poses for their field map, for example blue at x 24.1 m, y 8.0 m.
- Obstacle height band: `roi_z_min` (-0.55 m) and `roi_z_max` (0.2 m) in `map_server/config/params.yaml` are measured from `pitch_link`. Change them to suit your sensor height and frames.
- Chassis model: the README says the MPC model was fitted to recorded data from their robot and varies with chassis height. Refit it with `rec_identify_data.py` and `identify_lpv_mimo.py` in `utils/py/mpc/`, and review `nav_executor/config/`.

## Worth reusing

- `mid360_driver`: ROS 2 Mid-360 driver with CRC, timestamp and range checks. The files shown need only ROS 2 and Asio. MIT license.
- `small_glim`: lidar-inertial odometry that pauses map updates after impacts. Needs GTSAM 4.3a0, gtsam_points v1.2.0, and `interfaces` and `common_utils` from HWSentryCommon26.
- `odom_localizer`: small GICP relocalizer with overlap, error and jump checks. Needs small_gicp, PCL, `common_utils` and the `RobotStatus` message.
- `object_tracker.cpp` and `prediction_cost_map_renderer.cpp` in `map_server/src/`: Hungarian matching, Kalman filter and predicted cost maps. They need OpenCV, Eigen and `map_server/utils`.
- `utils/cpp/offline_mapping_optimizer`: submap optimization, loop closure and moving-object removal for recorded maps. Needs PCL, GTSAM and gtsam_points. CUDA is optional.
- `nav_executor/src/common/environment/nav_map.cpp`: cost and direction grids with bilinear sampling and gradients, useful for any grid planner. Needs Eigen, OpenCV and ROS map messages.

## Watch out

- No map files are listed: both `maps/` folders hold only `.gitkeep`. The default config names `RMUC202605.msgpack` and `RMUC202608af.pcd`, and `map_server` throws an error at start-up if the PCD cannot be loaded.
- TF gap: `enable_tf_publish` is false in `small_glim/config/params_node.yaml`, so this node does not publish the `odom` to `imu_link` transform. Another node must, or `nav_executor` cannot get the chassis pose.
- Match stage: outside it, diagnostics show the chassis as stopped, and `small_glim` records maps only at stage 4. `nav_executor` starts at stage 4 before any message arrives, so it may drive without referee data.
- Recording is on by default: with `enable_mapping` and `save_raw_mapping_frames` true, raw frames go to `~/mapping` during each match. Watch disk space.
- No chassis status means no control cycle. The config comment says commands stop after 0.10 s without status, so the embedded controller should have its own command timeout.
- `execute_stuck_reverse()` in `path_executor.cpp` sends a fixed reverse speed without the MPC and does not look at the cost map itself. Test it with clear space behind the robot.
- Missing a step's target speed range is only a warning: `path_planner.cpp` still returns the path. Check the log for `soft step-window violation` before trusting a step crossing.
- With `is_topic_name_with_lidar_ip` true, the driver publishes clouds every 100 ms (hard-coded) and ignores `lidar_publish_time_interval`. Topic names also gain an IP suffix, so subscribers must change.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
