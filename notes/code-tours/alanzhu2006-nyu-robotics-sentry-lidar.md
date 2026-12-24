# Code tour: NYU Shanghai sentry LiDAR navigation: SLAM, Nav2 and serial chassis link, 2026

<!-- source: https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation from NYU Shanghai: Livox or Unitree LiDAR SLAM, Nav2 settings, a dual-LiDAR merge node and a serial link to an STM32 chassis. -->

ROS 2 Humble workspace that drives a sentry chassis from LiDAR SLAM through Nav2 to an STM32 C-board over UART. The README names a NUC 12 Pro as the main computer. The team's own code is small: configs, launch files, a LiDAR merge node and a serial sender. The STM32 firmware is not among the files shown.

[Repository](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR) · NYUSH Robotics (New York University Shanghai) · 2026 · license: MIT per README badge; no license file · commit `e2a8c2d` of 2026-03-27 · [README notes](../repos/alanzhu2006-nyu-robotics-sentry-lidar.md)

## How it runs

1. `src/livox_dual_merge/launch/dual_lidar_merge_launch.py` starts two `livox_ros_driver2_node` drivers at 10 Hz. They publish `/livox/lidar_1`, `/livox/imu_1`, `/livox/lidar_2` and `/livox/imu_2`.
2. `merge_node.py` (`LivoxDualMergeNode`) joins the latest `CustomMsg` from each LiDAR into one `PointCloud2` on `/livox/lidar`, and forwards both IMUs to `/livox/imu`.
3. FAST-LIO2 or Point-LIO turns the cloud and IMU into `/Odometry` and `/cloud_registered`. This step is from `README.md`; the SLAM source was not in the files read.
4. `pointcloud_to_laserscan` flattens the 3D cloud to `/scan` at 10 Hz, per `README.md`. The only settings file shown for it is `configs/unitree_l2_complete/pointcloud_to_laserscan_params.yaml`.
5. `my_nav2_params.yaml` sets up `amcl`: it matches `/scan` to the saved 2D map with `nav2_amcl::OmniMotionModel` and 1000 to 5000 particles, and links `map` to `odom`.
6. In `my_nav2_params.yaml`, `NavfnPlanner` plans the global path (expected 5 Hz) and `MPPIController` follows it at 40 Hz with the `Omni` model, up to 1.30 m/s in x and y and no rotation.
7. `velocity_smoother` in `my_nav2_params.yaml` runs at 45 Hz with a 3.6 m/s^2 acceleration limit. The chassis command is a `Twist` on `/cmd_vel`.
8. `serial_sender.py --ros2` subscribes to `/cmd_vel` in `ros2_run()` and sends each message at 115200 baud: `0xA5 0x5A`, three little-endian floats (vx, vy, wz), then a CRC-8 byte. 15 bytes total.
9. Experimental route: `configs/unitree_l2_complete/launch_complete_system.launch.py` starts a Unitree L2 driver, static transforms, Point-LIO, `pointcloud_to_laserscan` and Nav2 from one file.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/README.md) | Bilingual overview: system diagram, TF tree, hardware, install, quick start, troubleshooting. Only its first part was read for this tour. |
| [`my_nav2_params.yaml`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/my_nav2_params.yaml) | Nav2 settings for the real robot: AMCL, MPPI controller, costmaps, planner, velocity smoother. |
| [`serial_sender.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/serial_sender.py) | UART link to the STM32 with three modes: `--ros2`, `--keyboard`, and one-shot `--vx`. See `encode_radar_cmd()` and `SerialForwarder`. |
| [`src/livox_dual_merge/launch/dual_lidar_merge_launch.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/src/livox_dual_merge/launch/dual_lidar_merge_launch.py) | Starts two Livox Mid-360 drivers and the merge node. |
| [`src/livox_dual_merge/livox_dual_merge/merge_node.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/src/livox_dual_merge/livox_dual_merge/merge_node.py) | Merges two Livox clouds into one `PointCloud2` for FAST-LIO. |
| [`my_nav2_params_test.yaml`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/my_nav2_params_test.yaml) | Simulation settings: `use_sim_time` true, DWB controller at 0.26 m/s, start pose x -2.0, y -0.5 to match Gazebo. |
| [`configs/unitree_l2_complete/launch_complete_system.launch.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/configs/unitree_l2_complete/launch_complete_system.launch.py) | Single launch file for the Unitree L2 version. |
| [`configs/unitree_l2_complete/nav2_params.yaml`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/configs/unitree_l2_complete/nav2_params.yaml) | Nav2 settings for the L2 version: DWB, differential drive model, 0.26 m/s. |
| [`configs/unitree_l2_complete/point_lio_config.yaml`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/configs/unitree_l2_complete/point_lio_config.yaml) | Point-LIO settings for the L2: topics, noise values, IMU to LiDAR extrinsics. |
| [`configs/unitree_l2_complete/pointcloud_to_laserscan_params.yaml`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/configs/unitree_l2_complete/pointcloud_to_laserscan_params.yaml) | Height band -0.4 to 1.0 m and range 0.1 to 20 m used to build `/scan`. |
| [`configs/unitree_l2_complete/dual_unilidar_drivers.launch.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/configs/unitree_l2_complete/dual_unilidar_drivers.launch.py) | Starts two Unitree LiDARs on separate topics, with a static transform for the second. |
| [`clicked_point_logger.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/clicked_point_logger.py) | Prints map coordinates of points clicked in RViz. |
| [`map_point_picker.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/map_point_picker.py) | Click on a saved Nav2 map to read map coordinates, without ROS running. |
| [`install/`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/tree/e2a8c2d908ae0f5d2ecfe188e35b32c3bd169240/install) | Committed colcon build output, including `fast_lio`, `point_lio`, `icp_registration`, `pcd2pgm`, `rm_nav_bringup` and `pb_rm_simulation`. |

## To run it on your robot

- Livox addresses: `dual_lidar_merge_launch.py` loads `MID360_single_182.json` and `MID360_usb_config.json` from the `livox_ros_driver2` config folder. Edit both for your LiDAR and host IPs.
- Robot size: `robot_radius` is 0.22 m in both costmaps of `my_nav2_params.yaml`. Change `collision_margin_distance` (0.22) in `CostCritic` with it.
- Speed: the 1.30 m/s limit is set twice in `my_nav2_params.yaml`, in `FollowPath` and in `velocity_smoother`. Change both.
- Rotation is off in `my_nav2_params.yaml`: `wz_max`, `max_rotational_vel`, `rotational_acc_lim` and the third value of every `velocity_smoother` speed and acceleration limit are 0.0. A chassis that must turn needs all of them set.
- Serial: pass your device with `--port` to `serial_sender.py`. Your firmware must parse the 15-byte frame. A code comment says the STM32 swaps vx and vy internally, so check axis directions first.
- Mounting: the README TF tree shows a static -50 degree pitch, while `launch_complete_system.launch.py` publishes only zero transforms. Enter your own LiDAR pose.
- L2 extrinsics: `extrinsic_T` and `extrinsic_R` in `point_lio_config.yaml` are zero and identity, and a comment says to calibrate them.
- L2 paths: `launch_complete_system.launch.py` expects `~/nav_ws/configs/unitree_l2_complete`, `/dev/ttyACM0` and LiDAR IP 192.168.1.62. It also preloads an x86_64 `libusb`, so change that path on a Jetson.

## Worth reusing

- `encode_radar_cmd()` and `crc8()` in `serial_sender.py`: a small velocity frame encoder (polynomial 0x07, initial value 0). Standard Python only.
- `serial_sender.py` keyboard and one-shot modes: chassis bench test without ROS. Needs `pyserial`, plus `pynput` for the keyboard.
- `map_point_picker.py`: reads goal coordinates from a saved map. Needs `matplotlib`, `numpy`, `yaml` and `PIL`. It ignores the map origin's yaw.
- The `FollowPath` block in `my_nav2_params.yaml`: a starting MPPI setup for an omnidirectional chassis. Needs `nav2_mppi_controller`.
- `clicked_point_logger.py`: logs RViz `/clicked_point` positions. Needs `rclpy` and `geometry_msgs`.

## Watch out

- README and config disagree: the README describes DWB at 0.2 to 0.26 m/s, but `my_nav2_params.yaml` uses MPPI at up to 1.30 m/s. The reported 90% success rate is for the slower speed.
- `ros2_run()` has no speed clamp and no timeout. If `/cmd_vel` stops, it sends nothing more, so stopping depends on STM32 firmware that is not among the files shown.
- `merge_node.py` applies no transform between the two LiDARs, drops per-point time, and publishes on every arrival, so each scan is sent again with the other's next one. Both IMUs share one topic.
- `launch_complete_system.launch.py` starts `bringup_launch.py` as a `Node` executable. It is a launch file, so expect this to fail and use `IncludeLaunchDescription` instead.
- In the L2 launch the node is named `pointcloud_to_laserscan`, but its YAML key is `pointcloud_to_laserscan_node`. The names do not match, so the height and range limits probably never load.
- `my_nav2_params.yaml` has `set_initial_pose: true` with no pose given, so set the start pose yourself. `yaw_goal_tolerance` is 6.30 rad, so final heading is not checked.
- Most Chinese comments in `my_nav2_params.yaml` have broken encoding. One says `CostCritic` `inflation_radius` matches the local costmap, but the values are 1.0 and 0.65 m.
- License is unclear: the README badge says MIT, no license file exists, and `src/livox_dual_merge/setup.py` says Apache-2.0. Third-party packages have their own terms.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
