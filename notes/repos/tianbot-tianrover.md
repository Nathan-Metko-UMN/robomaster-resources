# TianRover ROS 2 stack: bringup, 2D/3D mapping and Nav2 navigation for Tianbot's rover

<!-- source: https://github.com/tianbot/tianrover -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Humble packages for Tianbot's TianRover on a Jetson NX: device startup, 2D and 3D mapping, and Nav2 navigation; simulation covers motion only, and it is not a RoboMaster robot. -->

ROS 2 Humble packages from Tianbot that start its TianRover vehicle, show its model, build 2D or 3D maps and drive to goals on them. It targets a rover with the drivers already installed, not a RoboMaster robot. The README covers daily use; a Gazebo simulation covers motion only.

[Repository](https://github.com/tianbot/tianrover) · Python · license: BSD-3-Clause, with Apache-2.0 also listed · last change 2026-10-15

## What you need

- Ubuntu 22.04 with ROS 2 Humble
- Jetson NX on the vehicle
- TianRover chassis on a serial port (example `/dev/tianbot_base`) and its driver workspace `~/tianbot_ws`
- Lidar; the README's scan-height notes refer to a Helios 16
- ZED2i camera (optional, can be turned off)
- SLAM Toolbox, Gmapping or Cartographer for 2D mapping
- FAST-LIO2 or KISS-ICP with RTAB-Map for 3D
- Nav2 for navigation
- Gazebo Classic 11 on a development PC for simulation

## Build and run

1. Install drivers and build from source by following `docs/development/DEPLOYMENT.md`; the README itself has no build commands.
2. If it does not exist yet, copy `my_tianrover.sh.example` from the `config` folder of `tianrover_bringup` to `~/.config/tianrover/my_tianrover.sh`. Edit it for the vehicle, then open a new terminal.
3. Start chassis, lidar, 2D scan, model and camera: `ros2 launch tianrover_bringup bringup.launch.py` (add `use_zed:=false` to skip the camera).
4. Start 2D mapping with `ros2 launch tianrover_slam slam.launch.py`, open `ros2 launch tianrover_rviz rviz.launch.py`, and drive slowly with the vehicle's remote.
5. Stop the vehicle, keep bringup and mapping running, then save: `ros2 launch tianrover_slam map_save.launch.py slam_methods:=slam_toolbox map_path:=$HOME/maps map_file:=site_01`. Copy the `.yaml` and `.pgm` together.
6. Stop mapping, then run `ros2 launch tianrover_navigation navigation.launch.py map:=$HOME/maps/site_01.yaml`. In RViz set 2D Pose Estimate, check scan alignment, then set 2D Goal Pose.
7. 3D navigation: exit 3D mapping, keep the 3D driver running, then run `ros2 launch tianrover_navigation localize_and_navigate_3d.launch.py frontend:=fastlio use_rgbd:=true database:=$HOME/maps/mars3d_v1_saved.db`.
8. Simulation: `ROS_DOMAIN_ID=88 ROS_LOCALHOST_ONLY=1 ros2 launch tianrover_gazebo gazebo.launch.py namespace:=sim_mars`.

## Where things are

| Path | What is there |
|---|---|
| `docs/development/DEPLOYMENT.md` | First installation, driver adaptation and source build |
| `docs/README.md` | Index of the documentation |
| `docs/guides/SLAM_2D.md` | Gmapping and Cartographer mapping, and how to save their maps |
| `docs/guides/THREED.md` | 3D mapping and map saving |
| `docs/guides/FASTLIO.md` | FAST-LIO2 front end |
| `docs/guides/EKF.md` | Optional fusion of wheel odometry and IMU |
| [`tianrover_bringup/`](https://github.com/tianbot/tianrover/tree/main/tianrover_bringup) | Device launch package and example vehicle configuration |
| [`tianrover_slam/`](https://github.com/tianbot/tianrover/tree/main/tianrover_slam) | Mapping and map-saving launch files |
| [`tianrover_navigation/`](https://github.com/tianbot/tianrover/tree/main/tianrover_navigation) | Navigation launch files for 2D and 3D maps |
| `tianrover_gazebo/README.md` | Simulation parameters, control interface and motion limits |
| [`tianrover_description/`](https://github.com/tianbot/tianrover/tree/main/tianrover_description) | Vehicle model and meshes |
| [`tianrover_teleop/`](https://github.com/tianbot/tianrover/tree/main/tianrover_teleop) | Keyboard remote control |

## Good to know

- Not a RoboMaster project: the README describes no referee system link, gimbal, shooter or auto-aim. The likely use for a team is as a reference for sentry mapping and navigation.
- The simulation has a six-wheel Mini model and obstacle field ported from ROS 1. It gives chassis motion, odometry and joint feedback, but no lidar, camera or full mapping and navigation chain.
- Speeds are low: the example navigation limits are 0.20 m/s and 0.40 rad/s, and the 3D example sets 0.10 m/s. Keyboard control defaults to 0.2 m/s and is capped at 0.5 m/s and 1.0 rad/s.
- The 2D scan is a height slice of the lidar cloud, ±0.35 m by default with a 20 m range limit. With ±0.10 m, near-horizontal Helios 16 beams are cut at about 5.7 m. The README says the 20 m range is not confirmed by a field test.
- Run mapping and navigation separately, and only one mapping program at a time. Keyboard control publishes straight to the chassis speed topic, so exit navigation before using it.
- Topics and frames use the `TIANBOT_NAME` prefix, `mars` in the examples. Another robot would need at least its own chassis driver, vehicle model, lidar height band and speed limits.
- Displayed joints sit at zero by default and do not show motor feedback. Check sensor directions and data before enabling wheel odometry and IMU fusion.
- The README gives no measured mapping accuracy, localization error or computer load.
- GitHub lists the license as BSD-3-Clause. The repository also has `LICENSE.nav2` and `NOTICE`, so read those before reusing code. Created 2026-10-09, last changed 2026-10-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
