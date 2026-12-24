# Hero Assistant: LiDAR lob-shot ranging and return-to-spot navigation, NUAA, 2026

<!-- source: https://github.com/nuaa-rm/hero_assistant -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 hero lob-shot aid: LiDAR x/y/z offset to the enemy base armor plate, plus saving a spot and driving back to it; run on a sentry, not yet on a hero. -->

ROS 2 onboard-computer code by ChangKongYuFeng (NUAA) for the hero. It streams the x/y/z offset to the enemy base armor plate for lob shots, saves a spot on command and drives back to it. The full flow has run on a sentry; the README lists hero installation as still pending.

[Repository](https://github.com/nuaa-rm/hero_assistant) · C++ · Changkong Yufeng (Nanjing University of Aeronautics and Astronautics) · 2026 · license: not stated · last change 2026-07-18

## What you need

- Ubuntu 22.04
- ROS 2 Humble (recommended)
- Nav2 (Navigation2)
- livox_ros_driver2 and a Livox LiDAR (model not stated)
- PCL (Point Cloud Library)
- tf2 / tf2_ros
- Onboard computer (model not stated)
- C board as embedded controller, connected by serial

## Build and run

1. Create `~/hero_assistant_ws/src` and clone the repository there. The README omits `cd src` and clones `git@github.com:cmyhj/hero_assistant.git`, a different address from the nuaa-rm repository.
2. From the workspace root run `colcon build`, then `source install/setup.bash`.
3. Record a map: set `if_map` to `True` in `sentry.launch.py` and `pcd_save_en` to `true`, then run `ros2 launch robot_bring_up sentry.launch.py`. Search the code for `map1` to find the related settings.
4. If the scan produced several PCD files, put them in `Point-LIO/PCD/merge`, rebuild, and run `ros2 launch merge_pcd merge_pcd.launch.py`.
5. Convert the point cloud to a 2D grid map: search for `map2`, set path and name, then run `ros2 launch robot_bring_up pcd2pgm.launch.py`.
6. Search for `map3` and set `yaml_filename` to the new map. Set `if_map` back to `False` and `use_pcd_map_` to `true`.
7. In `robot_bring_up/config/sentry.yaml`, set `target_point.x/y/z` under `navigation_manager` to the enemy base armor plate, and check `is_we_are_blue`, `global_frame` (`map`) and `robot_base_frame` (`base_link`).
8. Start the main system with `ros2 launch robot_bring_up sentry.launch.py` and the serial node with `ros2 launch robot_bring_up serial.launch.py`.

## Where things are

| Path | What is there |
|---|---|
| `robot_bring_up/config/sentry.yaml` | Main parameter file: localization, Nav2, TEB, obstacle segmentation, target point |
| `robot_bring_up/launch/sentry.launch.py` | Main launch file with the `if_rviz`, `if_sim` and `if_map` switches |
| `robot_navigation/src/navigation_manager.cpp` | Distance calculation and handling of save-spot and drive commands |
| [`robot_serial/`](https://github.com/nuaa-rm/hero_assistant/tree/main/robot_serial) | Serial node between the onboard computer and the C board, with protocol headers |
| [`rm_interfaces/`](https://github.com/nuaa-rm/hero_assistant/tree/main/rm_interfaces) | ROS 2 messages and service, including NavigationCommand, DistanceInfo and Velocity |
| [`Point-LIO/`](https://github.com/nuaa-rm/hero_assistant/tree/main/Point-LIO) | LiDAR-inertial odometry for localization and mapping; saved point clouds go in `PCD/` |
| [`robot_mapping/`](https://github.com/nuaa-rm/hero_assistant/tree/main/robot_mapping) | Tools to merge PCD files and convert them to a 2D grid map |
| [`mapping.md`](https://github.com/nuaa-rm/hero_assistant/blob/main/mapping.md) | Separate file, by its name about mapping; its content was not reviewed for this note |
| [`obstacle_segmentation_tc/`](https://github.com/nuaa-rm/hero_assistant/tree/main/obstacle_segmentation_tc) | Finds obstacles from point cloud normals and feeds the costmap |
| [`robot_bt_navigator/`](https://github.com/nuaa-rm/hero_assistant/tree/main/robot_bt_navigator) | Behavior tree navigation with custom nodes and XML trees |
| [`teb_local_planner/`](https://github.com/nuaa-rm/hero_assistant/tree/main/teb_local_planner) | TEB (timed elastic band) local path planner |
| [`config_dynamic_modifier/`](https://github.com/nuaa-rm/hero_assistant/tree/main/config_dynamic_modifier) | Changes costmap settings at runtime; tunnels and removal zones are marked in RViz |

## Good to know

- Reported accuracy near walls and other strong features: position within 1 cm, distance about 1 cm. Accuracy on an open field is described as slightly lower and is not fully tested.
- Driving back to a saved spot has a roughly estimated error of 10-20 cm. It was used mainly on a sentry, with loose arrival checks and no heading constraint, so it needs tuning for a hero.
- The target point is marked by hand after the field is mapped, so any marking error goes straight into the reported distance.
- For lob shots it sends only the x/y/z offset. The README describes no trajectory solver, gimbal angle calculation or muzzle speed compensation. A separate `SelfPosition.msg` carries the robot position for auto-aim.
- Serial IDs: `0x0501` chassis velocity and `0x0606` distance go to the embedded controller; `0x0607` returns the robot position from the referee system. The embedded firmware must support these.
- Navigation commands from the embedded controller: 1 saves the spot, 2 drives to the saved spot, 3 drives to the target point. The README gives no protocol ID for them.
- Changing between red and blue requires editing `is_we_are_blue` and the map file path. The README places this setting in `sentry.yaml` in one section and `pointlio.yaml` in another, so check both.
- The README gives no LiDAR model, mounting position, computer specification, baud rate or dependency install commands.
- No repository-wide license is stated. The README points to the `package.xml` in each package, so check those before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
