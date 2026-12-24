# rm_navigation: ROS 2 Humble lidar navigation stack with Gazebo simulation (2025)

<!-- source: https://github.com/Xiancaijiang/rm_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble navigation stack with FAST_LIO or Point-LIO odometry, three localization options, A* and TEB planning, and Gazebo simulation of RMUL and RMUC maps. -->

A ROS 2 navigation system for RoboMaster robots covering mapping, localization and path planning, in simulation on RMUL and RMUC maps or on a real robot. Published by GitHub user Xiancaijiang; no team or robot type is named. It credits pb_rm_simulation by LihanChen2004.

[Repository](https://github.com/Xiancaijiang/rm_navigation) · C++ · 2025 · license: MIT · last change 2025-01-28

## What you need

- ROS 2 Humble (`ros-humble-desktop`)
- Nav2 (`ros-humble-navigation2`)
- tf2 packages (`ros-humble-tf2-*`)
- `rosdep` and `colcon`
- Gazebo and RViz for simulation and display
- Lidar and IMU on a real robot (models not stated)

## Build and run

1. Install dependencies: `sudo apt install ros-humble-desktop ros-humble-navigation2 ros-humble-tf2-*`
2. Clone this repository. The README clone command points to a different one, `Xiancaijiang/RM_SIMULATION`. A `.gitmodules` file is present, so check whether submodules must be fetched.
3. From the repository root: `rosdep install --from-paths src --ignore-src -r -y`
4. Build and source: `colcon build`, then `source install/setup.bash`
5. Map in simulation: `ros2 launch rm_nav_bringup bringup_sim.launch.py world:=RMUL mode:=mapping lio:=fastlio lio_rviz:=False nav_rviz:=True`
6. Navigate in simulation: `ros2 launch rm_nav_bringup bringup_sim.launch.py world:=RMUL mode:=nav lio:=fastlio localization:=slam_toolbox lio_rviz:=False nav_rviz:=True`
7. Map with a real robot: `ros2 launch rm_nav_bringup bringup_real.launch.py world:=YOUR_WORLD_NAME mode:=mapping lio:=fastlio lio_rviz:=False nav_rviz:=True`
8. Navigate with a real robot: use the same real launch file with `mode:=nav localization:=slam_toolbox`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Xiancaijiang/rm_navigation/blob/main/README.md) | Modules, launch commands, parameter table and tuning advice (Chinese) |
| [`src/`](https://github.com/Xiancaijiang/rm_navigation/tree/main/src) | ROS 2 source packages |
| [`dockerfile`](https://github.com/Xiancaijiang/rm_navigation/blob/main/dockerfile) | Container image definition |
| [`.devcontainer/`](https://github.com/Xiancaijiang/rm_navigation/tree/main/.devcontainer) | Development container configuration |
| [`build.sh`](https://github.com/Xiancaijiang/rm_navigation/blob/main/build.sh) | Build script, not explained in the README |
| [`save_grid_map.sh`](https://github.com/Xiancaijiang/rm_navigation/blob/main/save_grid_map.sh) | By its name, saves the 2D grid map; not explained in the README |
| [`save_pcd.sh`](https://github.com/Xiancaijiang/rm_navigation/blob/main/save_pcd.sh) | By its name, saves the point cloud map; not explained in the README |
| [`.gitmodules`](https://github.com/Xiancaijiang/rm_navigation/blob/main/.gitmodules) | Git submodule list |

## Good to know

- `lio` selects the lidar-inertial odometry: `fastlio` (default) is described as cheaper to compute, `pointlio` as more accurate. No measurements are given for either.
- `localization` selects the method in `nav` mode: `icp` (default) needs a point cloud map built beforehand, `amcl` uses a 2D grid map at low compute cost, `slam_toolbox` maps and localizes together at higher compute cost.
- Planning uses A* for the global path and the TEB local planner with dynamic obstacle avoidance on layered costmaps. Perception adds ground segmentation, point cloud filtering and a complementary IMU filter.
- FAST_LIO tuning is in `config/fastlio_params.yaml`: lower `filter_size_surf` and `filter_size_map` for accuracy at more compute, and turn off `runtime_pos_log_enable` and `pcd_save.pcd_save_en` to cut disk writes.
- ICP tuning is in `config/icp_registration_sim.yaml`: `rough_leaf_size`, `refine_leaf_size`, `thresh`, `yaw_offset` and `yaw_resolution`.
- The first simulation command in the README has comments after its backslashes and will fail if pasted; remove them first. The README code tree does not show `src/`, so its paths may not match the repository.
- `use_sim_time` is listed with a default of `True`. Check its value in the real-robot launch file before running on hardware.
- The README does not state the lidar model, onboard computer, chassis type, how commands reach the embedded controller, or any test results. It also does not explain how to save a map or use the dockerfile.
- MIT license. Last change was 2025-01-28. Submodules and bundled third-party packages may carry their own licenses.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
