# Hbut_LC_sentry: RMUC 2023 field model for simulation, Lichuang (HBUT), season 2023

<!-- source: https://github.com/HBUTHUANGPX/Hbut_LC_sentry -->
<!-- section: autonomy/simulation -->
<!-- about: 2023 University Championship field as SolidWorks, URDF/STL, Gazebo and Webots models for LiDAR SLAM simulation, without the outpost or visual tags. -->

SolidWorks, URDF/STL, Gazebo and Webots versions of the 2023 University Championship field, made by the Lichuang team at Hubei University of Technology to test sentry LiDAR SLAM and navigation. Mostly complete, but the outpost is not modeled. It contains no sentry robot code or design.

[Repository](https://github.com/HBUTHUANGPX/Hbut_LC_sentry) · CMake · Lichuang (Hubei University of Technology) · 2023 · license: Apache-2.0 · last change 2023-02-19

## What you need

- SolidWorks 2022 SP5 to open the CAD files
- ROS with Gazebo for the launch and world files (versions not stated)
- Webots R2020a for the Webots world
- Optional: the official open-source simulator that contains `livox_rm.launch`

## Build and run

1. Put the package `rmus_map_gazebo` in a ROS workspace and build it. The README gives no build commands.
2. Edit lines 108 and 129 of `rmus_map_gazebo/world/2023_v_4_1.world` so the model file paths match your computer. Gazebo reports an error otherwise.
3. Start the field with the launch file `rmus_map_gazebo/launch/gazebo_show.launch`.
4. To use it in the official simulator, copy `2023_v_4_1.world` into that project's `src/vechicle_simulator/world` folder (spelled this way in the README).
5. In the official `livox_rm.launch`, set the defaults: `world_name` to `2023_v_4_1`, `vehicleX` to `7.5`, `vehicleY` to `4`, `terrainZ` to `0.1`.
6. For Webots, open `webots/webots_1/worlds/world_1.wbt` in R2020a.

## Where things are

| Path | What is there |
|---|---|
| [`rmus_map_gazebo/world/2023_v_4_1.world`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/blob/main/rmus_map_gazebo/world/2023_v_4_1.world) | Gazebo world of the field; model paths on lines 108 and 129 need editing |
| [`rmus_map_gazebo/launch/gazebo_show.launch`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/blob/main/rmus_map_gazebo/launch/gazebo_show.launch) | Launch file that shows the field in Gazebo |
| [`RMUS_map_ws/src/rmus_map_2/urdf/rmus_map_2.urdf`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/blob/main/RMUS_map_ws/src/rmus_map_2/urdf/rmus_map_2.urdf) | Field URDF made with the SolidWorks to URDF Exporter |
| [`RMUS_map_ws/src/rmus_map_2/meshes/base_link.stl`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/blob/main/RMUS_map_ws/src/rmus_map_2/meshes/base_link.stl) | Field mesh, the only STL file in the repository |
| [`RMUS_map_ws/src/rmus_map_2/launch/`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/tree/main/RMUS_map_ws/src/rmus_map_2/launch) | Launch files `display.launch` and `gazebo.launch` for the URDF package |
| [`webots/webots_1/worlds/world_1.wbt`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/blob/main/webots/webots_1/worlds/world_1.wbt) | Webots world file |
| [`webots/webots_1/protos/`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/tree/main/webots/webots_1/protos) | Two PROTO files, `Simplebb.proto` and `Zz.proto` |
| [`webots/webots_1/controllers/simple_bb_controller_c/simple_bb_controller_c.c`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/blob/main/webots/webots_1/controllers/simple_bb_controller_c/simple_bb_controller_c.c) | Controller in C |
| [`webots/webots_1/controllers/keyboard/keyboard.cpp`](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/blob/main/webots/webots_1/controllers/keyboard/keyboard.cpp) | C++ controller named keyboard |

## Good to know

- The SolidWorks source is in the top-level folder with a Chinese name that starts with 23. It has separate parts for areas such as the resource island, bumpy road, highway, ore exchange station and supply station, plus assemblies.
- SolidWorks files whose names start with `~$` are leftover lock files, not models. Ignore them.
- The red and blue decoration strips and the visual localization tags were left out on purpose to keep simulation fast. The model therefore does not suit tests of tag-based visual localization.
- Folders and files named RMUS actually mean RMUC. The authors noticed the typo and kept it.
- The authors report that the robot in the official simulator cannot climb slopes in Gazebo. They believe that simulator does not use Gazebo physics, so slopes need its localization function, which sets the pose by point cloud matching.
- The official simulator also loads its own point cloud, `downsampled_rm_pt.pcd`, mapped from a real field. It is the colored cloud seen in RViz and is not part of this repository.
- The Webots part includes a simplified mecanum chassis with configured wheels and a C control program. The authors list the Webots environment as unfinished.
- A simplified sentry chassis, simulator improvements and a DAE map with surface features were planned. None is in the file list, and the last change was on 2023-02-19.
- License: Apache-2.0. The field is the 2023 version, so compare it with the current rules before using it for a later season.

## Known problems and fixes

- **gazebo.launch and display.launch point to urdf/rmus_map_2.urdf but the file is RMUS_map_2.urdf** Owner renamed the file to rmus_map_2.urdf. In an older copy, rename the file the same way or correct the path in both launch files. ([issue 1](https://github.com/HBUTHUANGPX/Hbut_LC_sentry/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
