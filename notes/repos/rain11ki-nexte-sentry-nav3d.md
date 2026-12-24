# NEXTE_Sentry_Nav3D: ROS 1 sentry navigation with a 3D motion planner

<!-- source: https://github.com/rain11ki/NEXTE_Sentry_Nav3D -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 1 sentry navigation combining FAST-LIO localization on an upright Livox Mid-360 with the MoveBase3D planner; needs a dense prior map, and live obstacle avoidance is disabled. -->

ROS 1 workspace by GitHub user rain11ki that joins the NEXTE_Sentry_Nav localization flow (FAST-LIO, Livox Mid-360) with the MoveBase3D planner, so a ground sentry can plan paths on a 3D point cloud map. Real-time obstacle avoidance is switched off.

[Repository](https://github.com/rain11ki/NEXTE_Sentry_Nav3D) · C++ · license: not stated · last change 2025-04-20

## What you need

- Ground robot (UGV); the README says the approach suits only this type
- Livox Mid-360 lidar, mounted upright
- Fast computer; no model or minimum specification given
- ROS 1 (launch files use roslaunch); distribution not stated here
- Environment set up as in the NEXTE_Sentry_Nav README
- Prior 3D map as a PCD file with dense ground points

## Build and run

1. Get the original NEXTE_Sentry_Nav (github.com/66Lau/NEXTE_Sentry_Nav) working first; its README covers the environment setup. Then clone this repository.
2. Map the field and save the PCD under `src/FAST_LIO/PCD`. Scan longer than usual so the ground points are dense. `FAST_LIO/launch/mapping_mid360.launch` is the Mid-360 mapping launch file.
3. Start the lidar driver: `roslaunch livox_ros_driver2 msg_MID360.launch`
4. Start localization: `roslaunch fast_lio_localization localization_avia.launch`
5. Give the initial pose in RViz and wait until localization succeeds before going on.
6. Start the planner: `roslaunch rover_launch move_base_3d.launch`
7. In the planner's RViz window, tick `Allmap` on the left to show the map, then set a target with the `3D goal` tool at the top.
8. Check the goal shown in the right panel and press the start navigation button there.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/blob/main/README.md) | Short Chinese usage guide: requirements, launch order, obstacle avoidance note |
| [`MoveBase3D/README.md`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/blob/main/MoveBase3D/README.md) | Documentation bundled with the 3D planner |
| [`MoveBase3D/rover_launch/launch/move_base_3d.launch`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/blob/main/MoveBase3D/rover_launch/launch/move_base_3d.launch) | Main launch file for the planner |
| [`MoveBase3D/global_planner_3d/config/move_base_3d/`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/tree/main/MoveBase3D/global_planner_3d/config/move_base_3d) | YAML settings for the global, global obstacle and local parts |
| [`MoveBase3D/global_planner_3d/src/`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/tree/main/MoveBase3D/global_planner_3d/src) | Global planner C++ code, including `global_planning_obs.cpp`, where obstacle input is disabled |
| [`MoveBase3D/local_planner_3d/scripts/local_planner_node.py`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/blob/main/MoveBase3D/local_planner_3d/scripts/local_planner_node.py) | Local planner node in Python |
| [`MoveBase3D/rviz_plugins/`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/tree/main/MoveBase3D/rviz_plugins) | RViz plugins for 3D goals, multiple goals and waypoints |
| [`FAST_LIO/launch/mapping_mid360.launch`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/blob/main/FAST_LIO/launch/mapping_mid360.launch) | Mapping launch file for the Mid-360 |
| [`FAST_LIO/config/mid360.yaml`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/blob/main/FAST_LIO/config/mid360.yaml) | FAST-LIO settings for the Mid-360 |
| [`FAST_LIO_LOCALIZATION/launch/localization_avia.launch`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/blob/main/FAST_LIO_LOCALIZATION/launch/localization_avia.launch) | Localization launch file used in the README |
| [`FAST_LIO_LOCALIZATION/scripts/`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/tree/main/FAST_LIO_LOCALIZATION/scripts) | Python scripts for global localization, initial pose and transform fusion |
| [`livox_ros_driver2/`](https://github.com/rain11ki/NEXTE_Sentry_Nav3D/tree/main/livox_ros_driver2) | Bundled Livox lidar driver |

## Good to know

- Real-time obstacle avoidance is off. The author found it so heavy that it disrupted planning, and commented out the `/cloud_registered_body` subscriber at line 214 of `global_planning_obs.cpp`. As shipped, do not expect it to avoid other robots.
- The planner depends on ground points in the map. Sparse ground coverage is a problem; the author scans for longer to get usable poses. Detailed map requirements are in the upstream MoveBase3D README (github.com/WilsonGuo/MoveBase3D).
- Only an upright Mid-360 is supported. Inverted or tilted mounting was planned for later; the README does not describe it as done.
- Changes from NEXTE_Sentry_Nav are in FAST_LIO_LOCALIZATION: an added `base_link` frame, and the 3D map is used when setting the initial pose. If the computer is too slow, a 2D map can be used for that step, as in NEXTE_Sentry_Nav.
- The localization launch file is named for the Livox Avia, but the README uses it with the Mid-360. FAST_LIO_LOCALIZATION has no Mid-360 config file in the list, so check its settings against your lidar.
- The README gives no build commands, dependency versions, test results, planning times or speeds. It also does not explain how velocity commands reach the chassis.
- No license is stated for the repository as a whole. FAST_LIO, FAST_LIO_LOCALIZATION and livox_ros_driver2 include their own license files; no license file is listed for MoveBase3D.
- The repository was created on 2025-04-16 and last changed on 2025-04-20. Team and season are not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
