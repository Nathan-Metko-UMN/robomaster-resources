# SCURM_SentryNavigation: ROS 2 sentry navigation stack, Sichuan University, 2025 season

<!-- source: https://github.com/PolarisXQ/SCURM_SentryNavigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 sentry navigation stack from Sichuan University (2025) with FAST-LIO2 mapping and relocalization, custom Nav2 plugins and a behavior-tree decision package. -->

A ROS 2 navigation workspace for the sentry by Sichuan University's SCURM Huoguo team, 2024-25 season. It covers lidar mapping, relocalization, terrain analysis, Nav2 planning with custom plugins, chassis commands and a behavior-tree decision package.

[Repository](https://github.com/PolarisXQ/SCURM_SentryNavigation) · C++ · Hot Pot (Sichuan University) · 2025 · license: not stated · last change 2025-10-09 · **[Code tour](../code-tours/polarisxq-scurm-sentrynavigation.md)**

## What you need

- Livox lidar (driver `livox_ros_driver2` is included; the README does not name the model)
- Onboard computer: the team used a NUC12
- ROS 2 with Nav2 (navigation2); distribution not stated in the README
- Docker, optional: a `Dockerfile` and `.devcontainer/` are provided
- CloudCompare, optional, for cleaning the point cloud map

## Build and run

1. Set up the environment with the Docker image; steps are in `DevcontainterGuide.md`. The README gives no native build commands.
2. Start mapping: `ros2 launch sentry_bringup mapping.launch.py`
3. Save the 2D occupancy grid: `ros2 run nav2_map_server map_saver_cli -t /projected_map -f test_map --fmt png`
4. Save the point cloud: `ros2 service call /map_save std_srvs/srv/Trigger`, then stop all nodes. The README gives the output as `/PCD/scans.pcd`.
5. Optional cleanup in CloudCompare: run the SOR filter (25, 1 as a baseline), then Label Connected Components, and keep the main component, usually CC#0.
6. Still in CloudCompare: remove duplicate points, keeping 1 point per 0.01 to 0.1 m, and save as `.pcd`.
7. Search the whole workspace for `/home/sentry_ws/src/sentry_bringup/maps/GlobalMap.pcd` and replace it with the path to your map.
8. Start the full stack: `ros2 launch sentry_bringup bringup_all_in_one.launch.py`

## Where things are

| Path | What is there |
|---|---|
| [`DevcontainterGuide.md`](https://github.com/PolarisXQ/SCURM_SentryNavigation/blob/master/DevcontainterGuide.md) | How to use the Docker image (file name is misspelled in the repository) |
| [`sentry_bringup/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/sentry_bringup) | Launch files for mapping and the full stack; the default map path also points here |
| [`FAST_LIO/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/FAST_LIO) | Modified FAST-LIO2 with mapping and relocalization modes |
| [`icp_relocalization/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/icp_relocalization) | ICP-based relocalization, used together with the modified FAST_LIO |
| [`nav2_plugins/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/nav2_plugins) | Back-up recovery action that moves toward free space, and two costmap layers that use point cloud intensity |
| [`autonomous_exploration_development_environment/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/autonomous_exploration_development_environment) | Third-party package; `terrain_analysis` and `terrain_analysis_ext` are the parts that matter |
| [`cmd_chassis/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/cmd_chassis) | Adds the chassis mode, such as spinning, to velocity commands for the serial link; handles the chassis-to-gimbal velocity transform |
| [`rm_decision_cpp/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/rm_decision_cpp) | Sentry decision package |
| [`control_panel/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/control_panel) | Publishes messages that imitate the referee system |
| [`rm_interfaces/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/rm_interfaces) | Communication protocol message definitions |
| [`sentry_description/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/sentry_description) | Sentry URDF |
| [`BehaviorTree.CPP/`](https://github.com/PolarisXQ/SCURM_SentryNavigation/tree/master/BehaviorTree.CPP) | Modified copy of the BehaviorTree.CPP library |

## Good to know

- Relocalization runs inside the modified FAST-LIO2, so no separate relocalization algorithm has to keep running. `icp_relocalization` and the modified `FAST_LIO` must be used together.
- The team reports about 30% resource use on a NUC12 for the whole framework, and memory use that does not grow over time. It claims low localization error, but the README gives no figure.
- When the robot gets stuck, the changed Nav2 recovery action drives it toward collision-free space.
- The two custom costmap layers read the point cloud intensity field instead of height, so they are meant to be used with the included terrain analysis packages.
- The map path is hard-coded as an absolute path under `/home/sentry_ws`. Change it before running with your own map.
- For another robot, expect to review the URDF in `sentry_description/`, the message definitions in `rm_interfaces/` and the chassis command code in `cmd_chassis/`. The README has no porting guide.
- The README does not state the ROS 2 distribution, Ubuntu version, lidar model or native build steps. Check `Dockerfile` and `DevcontainterGuide.md` first.
- The algorithm design is explained in a PDF technical report in the top-level folder. Gazebo simulation is in a separate repository, `PolarisXQ/SCURM_Nav_Tutorial`.
- No license is stated for the repository as a whole. Bundled third-party code such as `BehaviorTree.CPP/` has its own license files. Ask the authors before reusing their code.

## Known problems and fixes

- **controller_server fails: libmppi_critics.so undefined symbol _ZTIN15nav2_costmap_2d14InflationLayerE (Humble)** Likely a package version mismatch. Fix confirmed by the user: remove the apt nav2 packages and build nav2 from source. Author's versions: nav2-mppi-controller 1.1.18-1jammy.20250326.061350 and nav2-costmap-2d 1.1.18-1jammy.20250325.225750. ([issue 7](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/7))
- **After ICP converges, goals fail with 'Goal was rejected by server'; map and base_link not in the same TF tree** User traced it to a broken TF tree: odom to base_link was not published. Author: if your robot has no chassis_link, replace that name in the nav2 config with your real link name. Final fix not confirmed. One 'No point, skip this scan!' at startup did not worry the author. ([issue 15](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/15))
- **Switching imu_topic to /livox/imu breaks mapping: "livox_frame" passed to lookupTransform does not exist** Author: sensor_frame_id probably has to change too, from "imu_link" to "livox_frame". Suggested, not confirmed. ([issue 13](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/13))
- **Hesai 40-line lidar: 'Failed to find match for field reflectivity/tag/line', then 'No point, skip this scan!'** Author: the code expects a Livox lidar by default, so this is most likely a point cloud message format mismatch. No worked fix for other lidar brands was posted. ([issue 3](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/3))
- **How to use plain cmd_vel, which point cloud topic to give nav2, and how to get relocalization only** In the launch file comment out ld.add_action for twist2chassis_cmd_node, fake_joint_node and twist_transformer_node. FAST_LIO publishes /cloud_registered and /cloud_registered_body as pointcloud. For relocalization only, see the author's repo PolarisXQ/Fast-LIO2-Localization. ([issue 2](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/2))
- **Mapping works, but during navigation RViz shows localization as 'unknown'** A user reply says the fix was to take map_server out and start it as its own separate node. The author also advised checking that TF from map to the base frame named in the nav2 config is published. ([issue 14](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/14))
- **base_link shows below the ground when the URDF uses the real lidar mounting position** Author: the shipped config assumes the IMU is mounted upside down. If yours is upright, change the related parameters. The user did so, but a separate fault, the local costmap going blank after the robot drives away, stayed unsolved. ([issue 9](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/9))
- **Moving objects leave trails in the octree point cloud map during mapping** Author confirms this limit. Map with the area as empty as possible. Otherwise clean the point cloud in CloudCompare and the 2D grid map in Photoshop. ([issue 4](https://github.com/PolarisXQ/SCURM_SentryNavigation/issues/4))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
