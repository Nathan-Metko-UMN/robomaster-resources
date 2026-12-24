# Code tour: SCURM_SentryNavigation: ROS 2 sentry navigation, SCURM (Sichuan University), 2025

<!-- source: https://github.com/PolarisXQ/SCURM_SentryNavigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 sentry navigation with a modified FAST-LIO2, ICP start-up relocalization, terrain analysis, Nav2 MPPI control and a behavior-tree decision package. -->

ROS 2 stack for a sentry with a Livox MID360 LiDAR: mapping, relocalization in a saved map, Nav2 driving and behavior-tree decisions. It runs on an onboard computer (README: about 30% load on a NUC12). Launch files cover the full chain, but the file tree lists no serial driver package.

[Repository](https://github.com/PolarisXQ/SCURM_SentryNavigation) · Hot Pot (Sichuan University) · 2025 · license: not stated · commit `46e6425` of 2025-10-09 · [README notes](../repos/polarisxq-scurm-sentrynavigation.md)

## How it runs

1. Mapping run: `sentry_bringup/launch/mapping.launch.py` starts the MID360 driver, `rot_imu`, the `cmd_chassis` nodes and the URDF, then after 8 s `fastlio_mapping` and `octomap_server_intensity.launch.py`.
2. Map output: `octomap_server_intensity.launch.py` feeds `terrain_analysis_ext` through `exchangeField` and `sensorScanGeneration` into `octomap_server`. Save `/projected_map` with `map_saver_cli` and the point cloud with `/map_save`.
3. Match run: `sentry_bringup/launch/bringup_all_in_one.launch.py` includes `relocalization.launch.py` at once (its ICP and FAST-LIO nodes wait 5 s), `navigation.launch.py` after 10 s and the decision launch file after 15 s.
4. Relocalization: `icp_relocalization/src/icp_node.cpp` aligns `/livox/lidar` scans to `GlobalMap.pcd` from an initial guess. After more than 40 good scans in a row it publishes the pose on `icp_result`.
5. Odometry: `fastlio_mapping` runs with `sentry_bringup/params/fast_lio_relocalization_param.yaml` (`locate_in_prior_map: true`). It reads `/livox/lidar` and `/imu/data`; `/Odometry` is remapped to `/state_estimation`.
6. Terrain: `terrain_analysis.launch`, included by `navigation.launch.py`, reads `/cloud_registered` and rates points by height above local ground. The README says the `costmap_intensity` layers use this intensity instead of height.
7. Driving: `sentry_bringup/params/nav2_params.yaml` sets an omnidirectional MPPI controller at 80 Hz. `navigation.launch.py` routes its output from `cmd_vel_nav` through `velocity_smoother` to `cmd_vel`.
8. Recovery: `behavior_server` in `nav2_params.yaml` loads `nav2_behaviors/BackUpTwzFree` as `backup`. It uses `global_costmap/get_costmap` and moves a stuck robot toward free space.
9. Decisions: `rm_decision_cpp/src/tree_exec_node.cpp` registers 10 custom nodes, loads the XML tree, opens a Groot2 publisher on port 5556 and ticks every 100 ms. Nodes include `Nav2Pose`, `Attack`, `Spin` and `SentryCmd`.
10. Output: per the README, `twist2chassis_cmd` in `cmd_chassis/src/` adds the chassis mode (such as spinning) to the velocity and publishes to the topic read by the serial link.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/README.md) | Package table, mapping, map cleaning and launch commands; points to the technical report, Docker guide and Gazebo tutorial |
| [`sentry_bringup/launch/bringup_all_in_one.launch.py`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/sentry_bringup/launch/bringup_all_in_one.launch.py) | Match entry point; shows start order and delays |
| [`sentry_bringup/launch/relocalization.launch.py`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/sentry_bringup/launch/relocalization.launch.py) | LiDAR driver, `cmd_chassis` nodes, ICP start pose and FAST-LIO in localization mode |
| [`sentry_bringup/launch/navigation.launch.py`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/sentry_bringup/launch/navigation.launch.py) | Nav2 servers, terrain analysis, RViz and velocity remaps |
| [`sentry_bringup/launch/mapping.launch.py`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/sentry_bringup/launch/mapping.launch.py) | Mapping entry point; includes `octomap_server_intensity.launch.py` for the 2D map |
| [`sentry_bringup/params/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/sentry_bringup/params) | `nav2_params.yaml`, FAST-LIO mapping and relocalization settings, ground segmentation settings |
| [`icp_relocalization/src/icp_node.cpp`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/icp_relocalization/src/icp_node.cpp) | Start-up alignment of live scans to the saved map with PCL ICP |
| [`FAST_LIO/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/FAST_LIO) | Modified FAST-LIO2 with mapping and prior-map localization; main code in `src/` |
| [`autonomous_exploration_development_environment/src/terrain_analysis/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/autonomous_exploration_development_environment/src/terrain_analysis) | Ground and obstacle analysis used while driving; its launch file explains many parameters in Chinese |
| [`autonomous_exploration_development_environment/src/terrain_analysis_ext/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/autonomous_exploration_development_environment/src/terrain_analysis_ext) | Extended terrain analysis used for mapping, offline map analysis, PCD tools and `pathNorm` slope and step detection |
| [`nav2_plugins/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/nav2_plugins) | `behavior_ext_plugins` (back up toward free space) and `costmap_intensity` (two costmap layers) |
| [`rm_decision_cpp/src/tree_exec_node.cpp`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/rm_decision_cpp/src/tree_exec_node.cpp) | Decision program: parameters, node registration and tick loop |
| [`rm_decision_cpp/src/behaviors/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/rm_decision_cpp/src/behaviors) | Source of the custom behavior-tree nodes |
| [`rm_decision_cpp/behavior_tree/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/rm_decision_cpp/behavior_tree) | XML trees, including the configured `RMUC_red.xml` and folders `24trees` and `25trees` |
| [`cmd_chassis/src/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/cmd_chassis/src) | `twist2chassis_cmd`, `twist_transformer`, `fake_joint` and `rot_imu` |
| [`rm_interfaces/msg/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/46e6425c692ec98f8e65446fb6fdd360f44ef8e5/rm_interfaces/msg) | Protocol messages, with referee system messages in `referee/` |

## To run it on your robot

- Map and paths: put your own map in `sentry_bringup/maps/`. Change every `/home/sentry_ws/src/...` path in `sentry_bringup/`, `rm_decision_cpp/config/`, `icp_relocalization/launch/` and the `terrain_analysis_ext` launch files.
- Start pose: set `initial_x`, `initial_y`, `initial_z` and `initial_a` (radians) in `relocalization.launch.py` for your map. The red pose (all zero) is active; the blue one (14.16, 5.35, 0.0, 3.14) is commented out.
- LiDAR mounting: set `extrinsic_T` and `extrinsic_R` in `fast_lio_mapping_param.yaml` and `fast_lio_relocalization_param.yaml`. `icp_node.cpp` also hard-codes a 180 degree turn about the x axis, so an upright LiDAR needs a code change.
- Robot size: set `vehicleLength` and `vehicleWidth` (0.7) and `vehicleHeight` (1.5, wheel bottom to sensor) in `terrain_analysis.launch`, plus `robot_radius` (0.35) and `inflation_radius` (0.4) in `nav2_params.yaml`.
- Speed limits in `nav2_params.yaml`: MPPI `vx_max` and `vy_max` are 1.4 m/s and `wz_max` is 0.1 rad/s; `velocity_smoother` caps linear speed at 1.2 m/s and acceleration at 3.0 m/s^2. `motion_model` is `Omni`.
- Frames and topics: Nav2 uses `map`, `chassis_link` and `state_estimation`; FAST-LIO uses `odom`, `imu_link` and `base_link`. Match them in `sentry_description/urdf/` and the files in `sentry_bringup/params/`.
- Decisions: set `tree_xml_file`, `game_state_topic_name` (`/game_state`) and `target_topic_name` (`/tracker/target`) in `rm_decision_cpp/config/node_params.yaml`. Write your own trees for your field and strategy.
- Chassis link: supply a serial node that takes the output of `twist2chassis_cmd`, or adapt that node in `cmd_chassis/src/` to your embedded controller.

## Worth reusing

- `icp_relocalization/src/icp_node.cpp`: one-file start-up localizer. Needs PCL, Eigen and tf2; Livox input is optional through `USE_LIVOX`.
- `nav2_plugins/behavior_ext_plugins`: Nav2 back-up behavior that heads for free space. Needs a costmap service such as `global_costmap/get_costmap`.
- `nav2_plugins/costmap_intensity`: two Nav2 costmap layers that read point intensity. Needs terrain analysis output that stores obstacle height as intensity.
- `octomap_server_intensity.launch.py`: 2D map building that uses terrain cost instead of raw height. Needs `octomap_server` and the terrain packages.
- `tree_exec_node.cpp`: small ROS 2 behavior-tree runner with Groot2 monitoring and node model export. Needs the bundled, modified BehaviorTree.CPP.
- `nav2_params.yaml`: commented MPPI tuning for an omnidirectional sentry. Retune speeds, radii and costmaps for your robot.

## Watch out

- The decision tree starts by itself 15 s after `bringup_all_in_one.launch.py`, so the robot may drive on its own. Comment out `delayed_start_decision` for bench tests.
- Navigation and decisions start on fixed timers. The launch files do not wait for ICP to succeed, so check the pose before letting the robot move.
- Switching sides takes manual edits: the start pose in `relocalization.launch.py` and the tree in `node_params.yaml`, which points to `RMUC_red.xml`.
- `node_params.yaml` sets `attack_distance`, `vehicle_dim` and `min_obs_num` twice with different values. It also sets `msg_timeout_s`, while `tree_exec_node.cpp` declares `tracking_timeout_s`.
- `icp_node.cpp` only logs an error if the map file fails to load, then carries on. `fitness_score_thre` is 0.9 in `relocalization.launch.py` but a stricter 0.1 in `icp.launch.py`.
- `sac_ia_gicp.launch.py` needs a package named `sac_ia_gicp`, which the file tree does not list. `bringup_without_relocalization.py` starts `fake_joint` and `twist_transformer` twice, as `mapping.launch.py` also starts them.
- No repository license is stated. BehaviorTree.CPP and Livox driver files carry MIT terms and several launch files Apache 2.0. Ask the authors before reusing the team's own code.
- This tour saw 73 of 223 text files. The sources of FAST-LIO, `cmd_chassis`, the Nav2 plugins, the decision nodes and the XML trees were not shown, so details about them come from the README and launch files.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
