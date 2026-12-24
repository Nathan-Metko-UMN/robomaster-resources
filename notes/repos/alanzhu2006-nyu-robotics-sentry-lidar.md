# nyu_robotics_sentry_LIDAR: LiDAR SLAM and Nav2 sentry navigation, NYU Shanghai, 2026

<!-- source: https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: NYU Shanghai's ROS 2 Humble sentry navigation stack with Livox Mid-360, FAST-LIO2, Nav2 and a serial link to an STM32 C-board, tested indoors at up to 0.26 m/s. -->

ROS 2 Humble workspace that lets a sentry map a room, plan a path, avoid obstacles and send chassis velocities to an STM32 C-board. By the NYU Shanghai Robotics Club. Tested on a 5 x 5 m indoor area at low speed; the Unitree L2 LiDAR path is experimental.

[Repository](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR) · Makefile · NYUSH Robotics (New York University Shanghai) · 2026 · license: MIT per README badge; no license file · last change 2026-03-26 · **[Code tour](../code-tours/alanzhu2006-nyu-robotics-sentry-lidar.md)**

## What you need

- Livox Mid-360 LiDAR over Ethernet (main), or Unitree L2 over USB serial or Ethernet (experimental)
- Intel NUC 12 Pro, i7-1260P, 16 GB RAM (recommended for the full stack)
- Jetson Orin Nano 8 GB as backup, listed for mapping only
- RoboMaster STM32 C-board on `/dev/ttyACM0`, 115200 baud
- Ubuntu 22.04 with ROS 2 Humble and Nav2
- FAST-LIO2 for the Mid-360; `dfloreaa/point_lio_ros2` for the Unitree L2
- `livox_ros_driver2` 1.1.2 or `unitree_lidar_ros2`
- `pcd2pgm` and `pointcloud_to_laserscan`
- `python3-serial`, `libpcl-dev`, `ros-humble-pcl-ros`, `ros-humble-tf2-tools`

## Build and run

1. Install ROS 2 Humble, then with apt: `ros-humble-navigation2 ros-humble-nav2-bringup ros-humble-pcl-ros ros-humble-tf2-tools ros-humble-pointcloud-to-laserscan python3-serial libpcl-dev`.
2. Put `livox_ros_driver2`, `FAST_LIO` and `pcd2pgm` in `~/nav_ws/src`. In `~/nav_ws`, source ROS and run `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`, then `source install/setup.bash`.
3. Set the computer to 192.168.1.2/24. Put the host and LiDAR addresses (theirs: 192.168.1.182) in `src/livox_ros_driver2/config/MID360_config.json`. Before SLAM, run `export LD_PRELOAD=/lib/x86_64-linux-gnu/libusb-1.0.so.0`.
4. To map, start `ros2 launch livox_ros_driver2 msg_MID360_launch.py`, then `ros2 launch fast_lio mapping.launch.py config_file:=mid360.yaml`. Stopping SLAM saves `src/FAST_LIO/PCD/scans.pcd`.
5. If the LiDAR is tilted, rotate the cloud with `python3 rotate_pcd.py`. Convert it with `ros2 launch pcd2pgm pcd2pgm_launch.py`.
6. Save the 2D map with `ros2 run nav2_map_server map_saver_cli -f <map path>`. Replace the hard-coded `/home/nyu/...` map and parameter paths in the Nav2 launch command with yours.
7. Run `./start_robot.sh` from `~/nav_ws`. It starts the LiDAR driver, SLAM, TF transforms, point cloud to scan conversion, Nav2 and RViz2.
8. The script's listed steps do not include the chassis link. Give access to `/dev/ttyACM0`, then run `python3 serial_sender.py --port /dev/ttyACM0 --ros2`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/README.md) | Main guide in English and Chinese; parts of the development notes (section 10) are only in Chinese |
| [`README_LIDAR.md`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/README_LIDAR.md) | Second README, on the LiDAR by its name; content not reviewed |
| [`start_robot.sh`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/start_robot.sh) | One-command launch of the full stack |
| [`start_robot_unilidar.sh`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/start_robot_unilidar.sh) | Launch script for the Unitree L2, judging by its name |
| [`my_nav2_params.yaml`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/my_nav2_params.yaml) | Main Nav2 parameters: speed and acceleration limits, 10 Hz controller |
| [`my_nav2_params_test.yaml`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/my_nav2_params_test.yaml) | Nav2 parameters for testing |
| [`serial_sender.py`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/serial_sender.py) | Bridge from `/cmd_vel` to the STM32 C-board over serial |
| [`mid360_command.txt`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/blob/main/mid360_command.txt) | Detailed command list for the Mid-360 workflow |
| [`src/`](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR/tree/main/src) | ROS 2 packages: FAST_LIO, point_lio_ros2, LiDAR drivers, pcd2pgm, pointcloud_to_laserscan |
| `src/FAST_LIO/config/mid360.yaml` | FAST-LIO2 settings for the Mid-360 |
| `src/livox_ros_driver2/config/MID360_config.json` | Mid-360 network addresses and ports |
| `src/point_lio_ros2/config/` | Point-LIO settings for the Unitree L2 |

## Good to know

- Reported results on 5 x 5 m indoors: 0.2 to 0.26 m/s, end position error up to 0.2 m, at least 90% success in 20 trials, 5 runs in a row without collision. No full-field or match result is given.
- Nav2 is capped at 0.26 m/s in x and y, and rotation is disabled (`max_vel_theta` 0.0). A faster robot or one that must turn under Nav2 needs new limits and tuning.
- The LiDAR is mounted tilted on the gimbal. A static TF from `body` to `base_link` with -0.873 rad (about -50 deg) pitch corrects it. Change this angle, and the saved cloud's rotation, for another mount.
- Do not correct tilt with the Point-LIO extrinsic rotation matrix: they found it made gravity alignment unstable and the cloud flew away during motion.
- Unitree L2 problems: poor rotor balance and an unstable IMU. Acceleration jumped to about 14 m/s^2 on the robot and the cloud flew away. The team chose the Mid-360 as its main LiDAR.
- Keep `xfer_format = 1` (Livox CustomMsg) for the Mid-360. It carries per-point time offsets; PointCloud2 ran with FAST-LIO but gave missing message errors.
- Fast gimbal rotation can lose localization. Listed causes are IMU saturation, extrinsic error and time drift. `/scan` runs at 7 to 9 Hz against a 10 Hz target, and conversion takes 15 ms per frame against a 5 ms target.
- The serial frame is 15 bytes: 0xA5 0x5A, then vx, vy and wz at 4 bytes each, then CRC8. Your firmware must decode it. Chassis code is in a separate repository, `NYUSH-Robotics-Club/robomaster-control`, branch `alan_sentry_radar`.
- No license is stated for the repository, though the README has a license badge. It lists FAST-LIO as GPLv2 and Nav2 as Apache 2.0. `build/`, `install/` and `log/` are committed; delete them before building. `rotate_pcd.py` is not in the top-level list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
