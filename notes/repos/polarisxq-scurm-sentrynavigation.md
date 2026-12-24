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

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
