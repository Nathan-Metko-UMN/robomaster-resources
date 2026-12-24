# rm_navigation: ROS 2 sentry navigation stack, Qingdao University Future team, 2025

<!-- source: https://github.com/Jquarker/rm_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Qingdao University's 2025 ROS 2 sentry navigation stack for a Livox Mid-360, with Point-LIO odometry, ICP relocalization, terrain analysis and PCD-to-grid map conversion. -->

ROS 2 localization, mapping, path planning and obstacle avoidance for the 2025 sentry of the Future team, Qingdao University. It uses a Livox Mid-360 lidar with Point-LIO and ICP relocalization. The README still lists stable navigation in scan mode as unfinished.

[Repository](https://github.com/Jquarker/rm_navigation) · C++ · WEILAI (Qingdao University) · 2025 · license: not stated · last change 2025-05-04

## What you need

- ROS 2 (distribution not stated)
- Livox Mid-360 lidar
- `livox_ros_driver2` (folder included in the repository)
- Nav2 map server, used to save the 2D map
- `rosdepc` (a rosdep variant) and `colcon`

## Build and run

1. Place the packages under `src/` in a ROS 2 workspace, as the README's directory tree shows.
2. Install dependencies: `rosdepc install --from-paths src --ignore-src -r -y`. `rosdepc` is a rosdep variant; the README does not explain how to install it.
3. Build from the workspace root: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release --continue-on-error`
4. Load the workspace: `source install/setup.bash`
5. Map the field: manually start the Livox driver and FAST-LIO or Point-LIO, then press Ctrl+C when finished. A PCD file is written.
6. Run `pcd2pgm` to make a 2D map, then `ros2 run nav2_map_server map_saver_cli -f map`. The `.pgm` and `.yaml` files are saved in the current directory; move them to where navigation loads maps.
7. Start the full stack with `./nav.sh`: robot description, lidar driver, Point-LIO, cloud transforms, terrain analysis, laser scan conversion, ICP and navigation.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Jquarker/rm_navigation/blob/main/README.md) | Package overview, build commands, mapping steps and to-do list (Chinese) |
| [`rm_navigation/`](https://github.com/Jquarker/rm_navigation/tree/main/rm_navigation) | Navigation launch package |
| [`rm_perception/`](https://github.com/Jquarker/rm_navigation/tree/main/rm_perception) | Per the README: Point-LIO, FAST-LIO, ICP registration, terrain analysis, point cloud to laser scan, and odometry interface packages |
| [`nav_plugins/`](https://github.com/Jquarker/rm_navigation/tree/main/nav_plugins) | Probably the README's `plugins` folder: `fake_cel_transform` (velocity conversion for scan mode) and `pcd2pgm` (PCD to 2D map) |
| [`livox_ros_driver2/`](https://github.com/Jquarker/rm_navigation/tree/main/livox_ros_driver2) | Livox lidar driver |
| [`lidarscan/`](https://github.com/Jquarker/rm_navigation/tree/main/lidarscan) | Not described in the README |

## Good to know

- `nav.sh` and the `rm_description` robot model package appear in the README but not in the top-level file list. Check for them first; without them the one-script start may not work as described.
- The team moved to Point-LIO to suit its new robot, and the README describes it as suitable for omnidirectional vehicles. FAST-LIO is also listed.
- `fake_cel_transform` converts velocity commands to avoid path tracking problems while the sentry is in scan mode. Stable navigation in that mode is still an open to-do item.
- Other open items: a bringup launch with a parameter to choose Point-LIO or FAST-LIO, feeding laser scan data into a voxel layer, and the IMU complementary filter.
- The README warns that a Hikvision MVS camera interferes with lidar-inertial odometry and links to a discussion in the `qdu-rmcv` GitHub organization for details.
- For another robot, expect to replace the robot description, lidar mounting transforms, navigation parameters and field map. The README gives no tuning or porting guide.
- The README does not state the ROS 2 distribution, Ubuntu version, onboard computer or exact map file location, and it reports no accuracy or speed results.
- No license is stated, so reuse terms are unclear. Ask the authors before copying code. The repository was created and last changed on 2025-05-04.
- The README credits sentry projects from Shenzhen MSU-BIT University (`pb2025_sentry_nav`), Central South University (`CSU-RM-Sentry`) and South China Agricultural University. Compare these before choosing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
