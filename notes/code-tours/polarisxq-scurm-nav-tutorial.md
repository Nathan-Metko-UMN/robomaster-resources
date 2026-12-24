# Code tour: SCURM_Nav_Tutorial: ROS 2 sentry navigation, Hot Pot (Sichuan University), 2024

<!-- source: https://github.com/PolarisXQ/SCURM_Nav_Tutorial -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 sentry navigation workspace with FAST-LIO mapping, ICP relocalization, terrain analysis, Nav2, behavior tree decisions and a Gazebo simulation of the 2024 RMUC and RMUL fields. -->

ROS 2 workspace that maps a field with a Livox lidar, relocalizes on the saved map, plans with Nav2 and picks sentry actions with a behavior tree. It runs on a Linux PC or in the team's Docker image, against Gazebo or a real lidar. The simulation path is documented; the link to a real chassis is not in the file tree.

[Repository](https://github.com/PolarisXQ/SCURM_Nav_Tutorial) · Hot Pot (Sichuan University) · 2024 · license: Apache-2.0 for original code; third-party parts keep their own licenses · commit `c1285bd` of 2026-12-11

## How it runs

1. Simulation: `rm_simulation/pb_rm_simulation/launch/rm_simulation.launch.py` starts Gazebo, spawns the robot from `simulation_waking_robot.xacro` and opens RViz. Argument `world` is `RMUL` (default) or `RMUC`.
2. Mapping: `sentry_bringup/launch/mapping.launch.py` opens RViz, waits 8 s, then starts `fastlio_mapping` with `fast_lio_mapping_param.yaml`. It reads `/livox/lidar` and `/livox/imu`; its odometry is remapped to `/state_estimation`.
3. 2D map: `octomap_server_intensity.launch.py` chains `terrainAnalysisExt`, `exchangeField` (swaps intensity and height), `sensorScanGeneration` and `octomap_server_node` at 0.1 m resolution. The README saves `/projected_map` and calls `/map_save`.
4. Match start: `bringup_all_in_one.launch.py` includes `relocalization.launch.py` at once and `navigation.launch.py` after a fixed 8 s. Start the simulation first, or on a robot `rm_real.launch.py` (transforms) and the `livox_ros_driver2` driver.
5. Relocalization: `icp_relocalization/src/icp_node.cpp` aligns each lidar frame to the prior PCD map. After about 20 good frames in a row (default) it publishes `icp_result`. `transform_publisher` should supply the map to odom link (source not shown).
6. Terrain: `terrain_analysis.launch` runs `terrainAnalysis` on `/cloud_registered` in the `odom` frame. Height above local ground becomes the traversal cost, so slopes stay passable while obstacles do not.
7. Planning: `navigation.launch.py` starts the Nav2 servers with `nav2_params.yaml`. `ThetaStarPlanner` makes the path and `DWBLocalPlanner` follows it at 10 Hz, publishing `cmd_vel_nav`.
8. Output: `velocity_smoother`, started in `navigation.launch.py`, turns `cmd_vel_nav` into `cmd_vel`, the final chassis velocity command.
9. Decisions: `rm_decision_cpp/src/tree_exec_node.cpp` registers eight custom nodes, loads the XML tree named in `node_params.yaml` and ticks it every 100 ms. It publishes live state to Groot2 on port 5556.
10. Decision inputs: `node_params.yaml` sets `/game_state` for match state and `/tracker/target` for the auto-aim target. In simulation, the `control_panel` Qt window stands in for the referee system.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/blob/c1285bda3cdd1feb906fcadec5b575a30fc687a6/README.md) | Package table and the eight-step quick start: Docker, simulation, mapping, localization, decisions |
| [`sentry_bringup/launch/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/sentry_bringup/launch) | Top-level launch files: `mapping`, `relocalization`, `navigation`, `bringup_all_in_one`, `octomap_server_intensity` |
| [`sentry_bringup/params/nav2_params.yaml`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/blob/c1285bda3cdd1feb906fcadec5b575a30fc687a6/sentry_bringup/params/nav2_params.yaml) | All Nav2 settings: planner, controller, costmaps, recovery behaviors, velocity limits |
| [`sentry_bringup/params/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/sentry_bringup/params) | Also the two FAST-LIO parameter files (mapping and relocalization) and `segmentation_params.yaml` |
| [`sentry_bringup/behavior_tree/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/sentry_bringup/behavior_tree) | Two XML trees used by the Nav2 `bt_navigator`; separate from the match decision trees |
| [`rm_simulation/pb_rm_simulation/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/rm_simulation/pb_rm_simulation) | Gazebo worlds for RMUC and RMUL 2024, robot xacro files, moving obstacles, launch files |
| [`rm_simulation/livox_laser_simulation_RO2/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/rm_simulation/livox_laser_simulation_RO2) | Gazebo plugin package that simulates a Livox lidar |
| [`FAST_LIO/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/FAST_LIO) | Lidar-inertial odometry and mapping; node `fastlio_mapping` |
| [`icp_relocalization/src/icp_node.cpp`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/blob/c1285bda3cdd1feb906fcadec5b575a30fc687a6/icp_relocalization/src/icp_node.cpp) | Finds the start pose on the prior map with PCL ICP |
| [`autonomous_exploration_development_environment/src/terrain_analysis/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/autonomous_exploration_development_environment/src/terrain_analysis) | Local terrain cost near the robot; `terrain_analysis.launch` explains most parameters in Chinese comments |
| [`autonomous_exploration_development_environment/src/terrain_analysis_ext/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/autonomous_exploration_development_environment/src/terrain_analysis_ext) | Wider terrain map, offline PCD analysis, and `pathNorm` for slope handling along the path |
| [`nav2_plugins/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/nav2_plugins) | Custom plugins: `behavior_ext_plugins` (back up toward free space), `costmap_intensity` (two layers), `velocity_smoother_ext` |
| [`rm_decision_cpp/src/tree_exec_node.cpp`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/blob/c1285bda3cdd1feb906fcadec5b575a30fc687a6/rm_decision_cpp/src/tree_exec_node.cpp) | Decision program entry: parameters, node registration, tick loop |
| [`rm_decision_cpp/behavior_tree/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/rm_decision_cpp/behavior_tree) | Match decision trees in XML and the exported node list `tree_nodes.xml` |
| [`control_panel/`](https://github.com/PolarisXQ/SCURM_Nav_Tutorial/tree/c1285bda3cdd1feb906fcadec5b575a30fc687a6/control_panel) | Python Qt window that simulates the referee system |
| rm_interfaces/msg/ and auto_aim_interfaces/msg/ | Custom ROS messages, including 13 files under `referee/` |

## To run it on your robot

- Paths: replace `/home/sentry_ws/src/...` in `nav2_params.yaml`, `fast_lio_relocalization_param.yaml`, `mapping.launch.py`, `relocalization.launch.py`, `node_params.yaml` and the terrain launch files, or keep the same workspace path.
- Lidar mounting: set `extrinsic_T` and `extrinsic_R` (lidar and IMU) in both FAST-LIO parameter files. Check the `imu_link` to `base_link` transform in `real_waking_robot.xacro`, which `rm_real.launch.py` loads. Also check `blind` (0.5).
- Lidar model: `lidar_type: 1` and `scan_line: 4` are for Livox. For another lidar, change them and set `pcl_type` in `icp_node`, which then reads `/pointcloud2` and rotates the cloud 180 degrees about x; remove that if your lidar is upright.
- Robot size: `terrain_analysis.launch` uses `vehicleLength` and `vehicleWidth` 0.7 m and `vehicleHeight` 1.5 m; `nav2_params.yaml` uses `robot_radius` 0.3 m for the back-up behavior. Also check the costmap footprint.
- Speed: in `nav2_params.yaml` DWB allows 1.0 m/s per axis and 5.0 rad/s, with 3.0 m/s^2 acceleration. The smoother allows 2.5 m/s and 12.0 rad/s. Set both for your chassis.
- Start pose: set `initial_x`, `initial_y`, `initial_z` (m) and `initial_a` (yaw, rad) in `relocalization.launch.py` for your start zone, or send a pose on `initialpose` from RViz.
- Chassis link: write a node that sends `cmd_vel` to your embedded controller and publishes `/game_state`. The README names `cmd_chassis` for the command side, but that package is not in the file tree.
- Tactics: choose `tree_xml_file` in `rm_decision_cpp/config/node_params.yaml` (now `test_nav_att.xml`) and set `attack_distance`, `cut_radius` and `stop_spin_slope_degree_thre` (12.0 degrees).

## Worth reusing

- `icp_relocalization`: finds the start pose on a saved PCD map. Needs PCL, Eigen, tf2 and, for Livox messages, `livox_ros_driver2` with `USE_LIVOX` defined.
- `terrain_analysis` with `costmap_intensity`: puts terrain cost, not raw height, into a Nav2 costmap so ramps stay drivable. Needs a registered cloud and odometry.
- `behavior_ext_plugins`: Nav2 recovery `nav2_behaviors/BackUpTwzFree`, which backs up toward free space. Needs the `local_costmap/get_costmap` service.
- `tree_exec_node.cpp`: compact example of a ROS 2 node that registers custom BehaviorTree.CPP nodes and streams to Groot2.
- `octomap_server_intensity.launch.py`: recipe for a 2D map built from terrain cost. Needs `octomap_server`, `terrain_analysis`, `terrain_analysis_ext` and `sensor_scan_generation`.
- `pb_rm_simulation`: RMUC and RMUL 2024 Gazebo fields with a Livox lidar model. Needs `gazebo_ros` and `livox_laser_simulation_RO2`; upstream license is MIT.

## Watch out

- The README's custom MPPI controller is not usable here: `nav2_mppi_controller_ext` is not in the file tree and DWB is active. `navigation.launch.py` starts the stock smoother, not `velocity_smoother_ext`, and never starts `pathNorm`.
- Navigation starts 8 s after launch even if ICP has not converged. `icp_node` only logs an error when the PCD file is missing. Check the pose in RViz before sending a goal.
- `navigation.launch.py` defaults `use_sim_time` to false and rewrites every `use_sim_time: True` in `nav2_params.yaml`. `bringup_all_in_one.launch.py` does not override it, while the simulation launch uses the Gazebo clock.
- The velocity smoother runs `CLOSED_LOOP` on topic `Odometry`, but the launch files remap FAST-LIO odometry to `/state_estimation`. Fix `odom_topic` or confirm that something publishes `Odometry`.
- Mapping sets the PCD path to `./test.pcd`, relative to where it was launched. Relocalization loads `/home/sentry_ws/src/sentry_bringup/maps/test.pcd`. Copy the new file there or you will localize on an old map.
- `node_params.yaml` defines `attack_distance`, `vehicle_dim` and `min_obs_num` twice with different values. It also sets `msg_timeout_s`, while `tree_exec_node.cpp` declares `tracking_timeout_s`.
- Some launch files need packages that are not in the file tree: `control.launch.py` (`local_planner`), `sac_ia_gicp.launch.py` (`sac_ia_gicp`). `pathNorm.launch` loads a PCD from a `maps` folder that is also not listed.
- This tour saw only part of the code: the sources of the eight decision nodes, the Nav2 plugins, `terrainAnalysis` and FAST-LIO were not shown, nor most costmap settings. Third-party packages keep their own licenses.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
