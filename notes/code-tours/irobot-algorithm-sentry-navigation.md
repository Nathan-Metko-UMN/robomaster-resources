# Code tour: sentry_navigation: ROS 1 lidar navigation for the IRobot (Xidian) sentry, 2024 season

<!-- source: https://github.com/IRobot-Algorithm/sentry_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS Noetic navigation for IRobot's 2024 sentry: Faster-LIO on a Livox MID360, GICP map matching, FAR Planner, CMU local planner and a USB link to the embedded controller. -->

ROS Noetic workspace for the sentry's onboard computer. It localizes with a Livox MID360, plans with FAR Planner and a CMU-style local planner, and exchanges velocity and referee data with the embedded controller over USB. The decision node that calls its services and the `sentry_msgs` and `sentry_srvs` packages are not in the file tree.

[Repository](https://github.com/IRobot-Algorithm/sentry_navigation) · IRobot (Xidian University) · 2024 · license: not stated · commit `6ac5c46` of 2025-03-19 · [README notes](../repos/irobot-algorithm-sentry-navigation.md)

## How it runs

1. Start: `src/nav_bringup/launch/sentry_nav.launch` includes every active package. `robot_state_publisher.launch` beside it publishes the `base_link` to `lidar_link` transform: 0.16 m forward, 0.7854 rad pitch.
2. Lidar: `src/livox_ros_driver2/launch_ROS1/msg_MID360_c.launch` runs the MID360 driver at 10 Hz in Livox custom format. `src/pointcloud_repub` then crops the cloud (per README); the LIO config reads `/livox/repub`.
3. Odometry: `src/faster-lio/launch/mapping_mid360.launch` runs `run_mapping_online` on `/livox/repub` and `/livox/imu`. Other nodes read the pose on `/Odometry`. The README states about 200 Hz using IMU prediction.
4. Map alignment: `src/fast_gicp/launch/gicp_loop.launch` runs `gicp_node` with a red and a blue PCD map. Per README it maintains `map` to `odom` and restarts the LIO when its pose is far from the referee UWB position.
5. Obstacles: `src/planner/obstacle_generater` turns the known field map into obstacle points (per README). `src/planner/terrain_analysis` and `terrain_analysis_ext` analyze the live cloud; FAR Planner takes `/terrain_map_ext`.
6. Goals: `src/nav_transporter/src/state_processing.cpp` serves `/nav_goal` and `/nav_target`. Its 100 Hz `loop()` runs states `INIT`, `TRACK` and `NAVIGATE`, and publishes `/goal_point` and `/way_point`.
7. Global route: `src/far_planner/far_planner/launch/far_planner.launch` starts the planner and `graph_decoder`, which saves and loads graphs. `state_processing.cpp` publishes the `rmuc2024.vgh` path on `/read_file_dir` and forwards `/far_way_point` to `/way_point`.
8. Local motion: `src/planner/local_planner/launch/local_planner.launch` runs `localPlanner`, which uses precomputed paths, and `pathFollower`, which per README tracks the path proportionally and adds gimbal and spinning commands.
9. Output: `velHandler()` in `src/nav_transporter/src/usb_comm_node.cpp` packs `/cmd_vel` into `NavVelocitySendPackage` (ID 0x4): `vx`, `vy`, `yaw_imu`, chassis mode, spin direction, supercapacitor switch, `sentry_cmd`.
10. Input: `receiveCallback()` in `usb_comm_node.cpp` reads USB packets in its own thread, then publishes `/referee_info`, `/color_info` (false red, true blue) and the UWB position on `/clicked_point`.

## Read in this order

| File | What is there |
|---|---|
| [`src/nav_bringup/launch/sentry_nav.launch`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/nav_bringup/launch/sentry_nav.launch) | Main match launch file. Shows which packages are active and which are commented out. |
| [`src/nav_bringup/launch/sentry_slam.launch`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/nav_bringup/launch/sentry_slam.launch) | Mapping launch: fixed `map` to `odom`, no `gicp_node`, no local planner, and PCD saving enabled through `mapping_mid360_slam.launch`. |
| [`src/nav_bringup/launch/robot_state_publisher.launch`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/nav_bringup/launch/robot_state_publisher.launch) | Static lidar mounting transform, with older mountings left as comments. |
| [`src/nav_transporter/src/state_processing.cpp`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/nav_transporter/src/state_processing.cpp) | Navigation state machine, goal and target services, no-follow polygons in field coordinates. |
| [`src/nav_transporter/src/usb_comm_node.cpp`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/nav_transporter/src/usb_comm_node.cpp) | USB link to the embedded controller: velocity, referee data, UWB, path drawing on the operator map, projectile purchase service `/buy_bullets`. |
| [`src/nav_transporter/include/usb.hpp`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/nav_transporter/include/usb.hpp) | Packed USB structs and packet IDs 0x1 to 0x9. Read this together with the embedded code. |
| [`src/nav_transporter/config/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/6ac5c4681e1926177108da569f2f0b557aa30282/src/nav_transporter/config) | `hardware_settings.yaml` has USB IDs and endpoints; `config.yaml` has left and right gimbal offsets. |
| [`src/planner/local_planner/launch/local_planner.launch`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/planner/local_planner/launch/local_planner.launch) | Speed limits, robot size, obstacle height, path scoring weights and follower gains. |
| [`src/planner/local_planner/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/6ac5c4681e1926177108da569f2f0b557aa30282/src/planner/local_planner) | `localPlanner` and `pathFollower` sources, plus path sets `paths`, `paths0319`, `paths0405`, `paths0530`. Only `paths` is used by the launch file. |
| src/planner/terrain_analysis/ and src/planner/terrain_analysis_ext/ | Terrain nodes that produce the obstacle clouds. Many launch parameters have Chinese comments. |
| [`src/planner/obstacle_generater/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/6ac5c4681e1926177108da569f2f0b557aa30282/src/planner/obstacle_generater) | Static obstacle publisher; its launch file also starts `map_server` with `map/map.yaml`. |
| [`src/faster-lio/config/mid360.yaml`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/faster-lio/config/mid360.yaml) | LIO settings. The `irobot` block holds the lidar to robot transform for each sentry version. |
| [`src/pointcloud_repub/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/6ac5c4681e1926177108da569f2f0b557aa30282/src/pointcloud_repub) | Cloud cropping and transform node; `config/extrinsic.yaml` holds a second copy of the lidar transform. |
| [`src/fast_gicp/launch/gicp_loop.launch`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/6ac5c4681e1926177108da569f2f0b557aa30282/src/fast_gicp/launch/gicp_loop.launch) | Starts the map matching and LIO restart node, and sets the red and blue PCD paths. |
| [`src/far_planner/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/6ac5c4681e1926177108da569f2f0b557aa30282/src/far_planner) | FAR Planner, graph decoder, boundary handler, RViz plugins and saved visibility graphs in `far_planner/data/`. |
| src/FAST_LIO/, src/Point-LIO/, src/global_planner/, src/ego_planner/ | Alternatives not started by `sentry_nav.launch`: two other LIOs, an A* planner, and EGO-Planner with an MPC controller. |

## To run it on your robot

- Build: per README, run `git lfs pull`, unpack and install the archives in `thirdparty`, install the listed ROS Noetic packages, then run `build.sh`.
- Lidar mounting is set in three places: `robot_state_publisher.launch`, the `irobot` block of `src/faster-lio/config/mid360.yaml`, and `src/pointcloud_repub/config/extrinsic.yaml`. Change all three together.
- Links: `MID360_config.json` expects the lidar at 192.168.1.114 and the computer at 192.168.1.50. `hardware_settings.yaml` expects USB ID 0x0483:0x5740, endpoints 0x81 and 0x01. The embedded code must use the packed structs in `usb.hpp`.
- Field maps: replace `rmuc2024.vgh` in `sentry_nav.launch`, `red.pcd` and `blue.pcd` in `gicp_loop.launch`, and `map/map.yaml` in `src/planner/obstacle_generater`.
- Field coordinates: in `state_processing.cpp` edit the two step and four trapezoidal high-ground polygons, the opponent supply zone and the x and y limits; in `usb_comm_node.cpp` edit the 6.5, 7.5 and 21.5 m offsets.
- Robot size and speed: `local_planner.launch` has `vehicleLength` and `vehicleWidth` 0.2 m, `vehicleRadio` 0.35 m, `maxSpeed` 2.5 m/s, `autonomySpeed` 1.0 m/s, `maxAccel` 5.0, `obstacleHeightThre` 0.15 m and `yawRateGain` 5.5.
- Gimbals: `src/nav_transporter/config/config.yaml` places the right and left gimbals at y = -0.15 m and 0.15 m, z = 0.2 m. For a single-gimbal sentry, the README points to the `spare-sentry` branch.
- Decision layer: supply your own node that calls `/nav_goal`, `/nav_target` and `/buy_bullets`, using the `sentry_srvs` service types and `sentry_msgs/RefereeInformation`.

## Worth reusing

- `usb.hpp` and `usb_comm_node.cpp`: a ROS 1 to embedded controller bridge. Needs the USB code in `src/nav_transporter/sdk`, `sentry_msgs` and `sentry_srvs`.
- `vizPathHandler()` in `usb_comm_node.cpp`: converts a path marker into the operator map format, a start point plus up to 27 steps in decimeters.
- `state_processing.cpp`: small state machine that switches between target following and navigation. Needs OpenCV, tf and `sentry_srvs`.
- `src/nav_transporter/src/can.cpp` and `can.hpp`: small non-blocking SocketCAN wrapper for `can0`, with no ROS dependency.
- `src/pcd2pgm/launch/run.launch`: converts a saved PCD map to a 2D grid at 0.1 m resolution, keeping heights from -0.3 to 0.5 m.
- `src/ego_planner/mpc_controller/src/MPC.cpp`: path tracking MPC using qpOASES and Eigen. Outputs forward speed and turn rate only, with no sideways motion.

## Watch out

- `usb_comm_node.cpp` writes velocity only when `/cmd_vel` arrives or `/buy_bullets` is called, which resends the last velocity; the send timer is commented out. If `/cmd_vel` stops, no zero command follows, so the embedded controller needs a timeout.
- If USB fails to open, `LoadParams()` only logs `FAILED!!!` and continues. The packet structs have start and end bytes but no checksum field.
- `sentry_msgs` and `sentry_srvs` are included by `nav_transporter` but do not appear in the file tree shown. Find or recreate them before building.
- Lidar offsets disagree: 0.16 m in the transform launch file and `mid360.yaml`, but 0.14 m in `src/pointcloud_repub/config/extrinsic.yaml`.
- In `src/faster-lio/launch/mapping_mid360.launch`, `icp/blue_map_pcd_path` points to `red_map.pcd`. The separate `gicp_loop.launch` does use different red and blue files.
- The z value of `/way_point` is a mode code, not a height: -0.1 left gimbal, -0.2 right gimbal, and 0.2 lower for static targets. A `/far_way_point` z below -9 triggers a FAR Planner map reset.
- `velHandler()` forces chassis mode 3 (`KEEP`) while the sentry's own outpost has HP or the sentry is in the supply zone. Spinning mode requests are ignored then.
- No overall license is stated. Bundled packages have their own terms, for example BSD in `global_planner` and MIT in the Livox driver. The README also says CAN communication has long been unmaintained.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
