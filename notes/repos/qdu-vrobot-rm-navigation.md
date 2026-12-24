# rm_navigation: ROS 2 sentry navigation and perception stack, Qingdao University, 2025

<!-- source: https://github.com/QDU-VRobot/rm_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Qingdao University's 2025 sentry navigation stack on ROS 2 Nav2 with a Livox Mid360, FAST-LIO mapping, Point-LIO odometry and a TEB controller, without working relocalization. -->

ROS 2 mapping, odometry, terrain analysis and Nav2 path following for a RoboMaster sentry with a Livox lidar, by the Weilai team of Qingdao University for the 2025 season. It combines modules from other teams. Global relocalization was not solved, so it runs on odometry alone.

[Repository](https://github.com/QDU-VRobot/rm_navigation) · C++ · WEILAI (Qingdao University) · 2025 · license: not stated · last change 2025-06-05

## What you need

- Livox Mid360 lidar (config files for the Livox HAP and a mixed HAP + Mid360 setup are also listed)
- IMU data for the lidar-inertial odometry
- ROS 2 with Nav2 (distribution not stated)
- TEB (Time Elastic Band) controller for Nav2
- `rosdepc` (or `rosdep`) and `colcon`

## Build and run

1. Install dependencies from the workspace root: `rosdepc install --from-paths src --ignore-src -r -y` (`rosdepc` is a China-oriented variant of `rosdep`; plain `rosdep` should take the same arguments).
2. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release --continue-on-error`, then `source install/setup.bash`.
3. Start the Livox driver and FAST-LIO mapping: `ros2 launch fast_lio mapping.launch.py`.
4. Drive the robot by hand over the area, then press Ctrl+C. The point cloud is saved as `map_[n].pcd`.
5. Convert the `.pcd` file to a 2D `.pgm` map with the `pcd2pgm` plugin.
6. Save the map for Nav2: `ros2 run nav2_map_server map_saver_cli -f map`. The `.pgm` and `.yaml` files go to the current directory.
7. Start navigation with `./nav.sh`. It launches the URDF description, lidar driver, Point-LIO, transforms, terrain analysis, laser scan conversion, ICP registration and Nav2.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-VRobot/rm_navigation/blob/main/README.md) | Architecture, module notes, build and launch commands (Chinese) |
| [`livox_ros_driver2/`](https://github.com/QDU-VRobot/rm_navigation/tree/main/livox_ros_driver2) | Livox lidar driver; the README lists `config/MID360_config.json` for the Mid360 |
| [`nav_plugins/`](https://github.com/QDU-VRobot/rm_navigation/tree/main/nav_plugins) | Holds `pcd2pgm`, which converts point cloud maps to 2D grid maps |
| [`rm_navigation/`](https://github.com/QDU-VRobot/rm_navigation/tree/main/rm_navigation) | Navigation launch nodes and configuration, with `src/` and `third_party/` |
| [`rm_perception/`](https://github.com/QDU-VRobot/rm_navigation/tree/main/rm_perception) | Parent folder of the four perception packages below |
| `rm_perception/fast_lio/` | FAST-LIO, used to build dense point cloud maps |
| `rm_perception/pointlio/` | Point-LIO, used for live pose and undistorted point clouds during navigation |
| `rm_perception/terrain_analysis/` | CMU terrain analysis with changes by the PolarBear (PB) team; publishes `/terrain_map` |
| `rm_perception/pointcloud_to_laserscan/` | Turns the 3D cloud into a 2D laser scan for Nav2 |

## Good to know

- No working relocalization: PolarBear's small_gicp and a modified FYT ICP were both tried and had convergence and stability problems. Odometry error is therefore not corrected during a match.
- The README is inconsistent here: it says odometry is not corrected, yet `nav.sh` is said to start ICP registration and `map -> odom` is assigned to a relocalization module. Check what the script really launches.
- FAST-LIO maps drift along the z axis. Tuning improved stability, but some drift risk remains.
- Two odometry packages split the work: FAST-LIO builds the map beforehand, and Point-LIO supplies pose and obstacle points while navigating.
- The TEB controller comes from the Central South University (CSU) design, with tuned parameters. The authors suggest trying MPPI or PID next.
- The libusb bundled with Hikvision's MVS camera software conflicts with the system version and can crash the lidar odometry. The README links a fix in the qdu-rmcv GitHub discussions.
- `nav.sh` is not in the top-level file list, and the README does not say where it is. The ROS 2 distribution, Ubuntu version and computer model are also not given.
- No license is stated for the repository, and it bundles third-party code. No speed, accuracy or match results are given.
- Projects to compare: baiyeweiguang/CSU-RM-Sentry (main reference) and SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav. The authors also suggest trying Beibu Gulf University's newly released LIO work.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
