# Lucifer_nav: sentry navigation workspace for ROS 2 Humble and Livox Mid-360

<!-- source: https://github.com/colacondition/Lucifer_nav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble navigation workspace for a sentry with Livox Mid-360: LiDAR-inertial odometry, prior-map localization, A* and MPC, tunnel gimbal lowering, and Gazebo simulation. -->

Autonomous navigation workspace for a RoboMaster sentry, with Gazebo simulation and real-robot launch files. It covers mapping, localization in a prior map, path planning, MPC tracking and the serial link to embedded control. Published by GitHub user colacondition; team not stated.

[Repository](https://github.com/colacondition/Lucifer_nav) · C++ · license: MIT · last change 2026-11-21

## What you need

- ROS 2 Humble and Gazebo Classic 11
- Livox Mid-360 or Mid-360s LiDAR with built-in IMU; a second one is optional
- Onboard computer: thread budget is set for a NUC11PAHi5 (4 cores, 8 threads)
- gcc-13 / g++-13 (C++23, required by small_glim)
- GTSAM 4.3a0 installed in /usr/local
- gtsam_points v1.2.0 built with -DBUILD_WITH_MARCH_NATIVE=OFF
- libasio-dev and ros-humble-asio-cmake-module
- slam_toolbox and nav2_map_server for mapping (installed through rosdep)
- linuxptp, recommended for dual-LiDAR time sync

## Build and run

1. Install gcc-13, asio, GTSAM 4.3a0 and gtsam_points v1.2.0 (README section 3.1), then run `sudo ldconfig`. The README's gcc PPA name looks mistyped; the usual one is `ppa:ubuntu-toolchain-r/test`.
2. Run `source /opt/ros/humble/setup.bash`, then `rosdep install -r --from-paths src --ignore-src --rosdistro humble -y`.
3. Build with `./build.sh`, then `source install/setup.bash`. `./build.sh navigation2 bringup` builds only those packages.
4. Map in simulation: `ros2 launch bringup sim.launch.py world:=RMUL mode:=mapping nav_rviz:=True`. Drive with `teleop_twist_keyboard`, remapping `/cmd_vel` to `/cmd_vel_chassis`.
5. While mapping still runs, save the grid: `ros2 run nav2_map_server map_saver_cli -f src/bringup/map/RMUL`. Then stop with Ctrl-C so the PCD is merged and saved.
6. Convert the grid: `python3 src/bringup/tools/pgm_to_navmap.py src/bringup/map/RMUL.yaml`. Mark tunnels and fences: `ros2 run bringup semantic_map_editor.py src/bringup/map/RMUL.msgpack`.
7. Navigate in simulation: `ros2 launch bringup sim.launch.py world:=RMUL mode:=nav nav_rviz:=True`.
8. Real robot: set the computer's network card to 192.168.1.50/24, matching `host_ip` in `mid360_driver_real.yaml`, then `ros2 launch bringup real.launch.py world:=RMUL mode:=nav`. Add `dual_lidar:=true` for two LiDARs.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/colacondition/Lucifer_nav/blob/master/README.md) | Data flow, topics, build, mapping, calibration and dual-LiDAR instructions (Chinese) |
| [`build.sh`](https://github.com/colacondition/Lucifer_nav/blob/master/build.sh) | Builds packages in dependency order, single-threaded; --list prints the order |
| `src/bringup` | Launch files, configuration, maps, PCD files, URDF and RViz layouts |
| `src/bringup/config` | Shared parameters in common/, with overrides in reality/ and simulation/ |
| `src/bringup/tools` | Map conversion, semantic map editor, LiDAR calibration, LiDAR discovery and PTP scripts |
| `src/navigation/navigation2` | Ten composable nodes: map server, costmaps, A* planner, MINCO smoother, MPC, tunnel posture and others |
| `src/localization/small_glim` | Trimmed GLIM LiDAR-inertial odometry and mapping (GTSAM ISAM2, GICP/iVox) |
| `src/localization/fast_location` | Main localization: matches the live cloud to the prior PCD map |
| `src/driver/mid360_driver` | Own UDP driver for the Mid-360, including two-LiDAR merging |
| `src/serial` | Serial link to embedded control (package serial_driver) |
| `src/decision/decision_node` | Decision node (package decision) |
| `docs/dual_lidar.md` | Details of the dual-LiDAR setup |

## Good to know

- Navigation only sends XY translation in the gimbal frame; `base_link` is the gimbal, not the wheeled chassis. Your embedded control must handle spinning, the gimbal-to-chassis transform, omni wheel kinematics, force control and power limit.
- Tunnels are marked by hand in the semantic map. The gimbal is told to lower within 1.2 m (default) of a tunnel and to rise 0.3 m beyond that distance. The MPC stops the robot until embedded control reports the gimbal is down.
- The robot stops when `/localization_status` reports `LOST`, for example after a distant 2D Pose Estimate in RViz. `OK nis_reject` does not stop it.
- LiDAR mounting must be recalibrated for another robot. Spinning in place gives x/y, the IMU at rest gives roll/pitch, and z and yaw are entered by hand. Example z values are 0.49 m real and 0.175 m simulated.
- The driver only listens: the LiDAR must already send to 192.168.1.50, ports 56301 (points) and 56401 (IMU). Livox Viewer 2 uses the same ports, so close it before starting navigation.
- Dual-LiDAR merging uses a 20 ms window and falls back to the working unit after 1 s of signal loss. Dropping points under 0.3 m cuts a merged frame from 38.7k to 13.7k points. Calibrating the pair needs gitee.com/colacondition/dual_lidar_test.
- Different `-march=native` settings in gtsam_points and small_glim cause runtime ABI faults. After any YAML change, rebuild with `colcon build --packages-select bringup`, because launch reads the installed copy.
- The README gives no localization accuracy, tracking error, top speed or match results, and does not describe the serial protocol or decision logic. It says RMUC and RMUL fields are supported, but all example commands use RMUL.
- MIT license at the top level. The repository also contains the Livox driver, a trimmed GLIM and linefit ground segmentation, so check the license of each package.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
