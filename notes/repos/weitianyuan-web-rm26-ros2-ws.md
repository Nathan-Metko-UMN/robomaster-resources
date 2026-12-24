# rm26_ros2_ws: ROS 2 Foxy robot workspace for Jetson, RMUL 2026 (team not named)

<!-- source: https://github.com/WeitianYuan-web/rm26_ros2_ws -->
<!-- section: embedded/robot-code -->
<!-- about: ROS 2 Foxy workspace for an RMUL 2026 robot on a Jetson, with nodes for auto-aim, chassis, gimbal, feeder motor and video-link remote input. -->

C++ ROS 2 workspace that runs a RoboMaster University League 2026 robot from a Jetson: auto-aim, chassis, gimbal, feeder wheel motor and video-link remote input. The robot type and team are not stated. Five of the six packages have a described function; the generic serial package is a placeholder.

[Repository](https://github.com/WeitianYuan-web/rm26_ros2_ws) · C++ · 2026 · license: not stated · last change 2026-03-20

## What you need

- NVIDIA Jetson (aarch64); exact model not stated
- Ubuntu 20.04
- ROS 2 Foxy Fitzroy with colcon and rosdep
- C++17 compiler
- Hikvision camera with the MVS SDK, default path `/opt/MVS`
- OpenCV
- Three CAN interfaces, `can0` to `can2`, at 1 Mbps
- Two USB serial ports, `/dev/ttyUSB0` (chassis) and `/dev/ttyUSB1` (video-link remote), 921600 baud in the examples

## Build and run

1. Place the workspace at `~/RMUL2026/rm26_ros2_ws`, the path used by the README commands, and run `source /opt/ros/foxy/setup.bash`.
2. Install the MVS SDK and OpenCV, then run `rosdep update` and `rosdep install --from-paths src --ignore-src -r -y`.
3. Run `chmod +x setup.sh` and `./setup.sh` to configure the three CAN buses and set permissions on the two serial ports.
4. Build with `colcon build --symlink-install`, then `source install/setup.bash`. For one package, add `--packages-select <package>`.
5. Start the remote input first: `ros2 run vt_remote_control vt_remote_node --ros-args -p serial_port:=/dev/ttyUSB1 -p baud_rate:=921600`.
6. Start the chassis: `ros2 run rm_if_chassis_control chassis_control_node --ros-args -p serial_port:=/dev/ttyUSB0 -p baud_rate:=921600`.
7. Start the feeder and gimbal: `ros2 run ammo_booster_control ammo_booster_node --ros-args -p can_interface:=can2` and `ros2 run rm_gimbal_control gimbal_control_node`.
8. If needed, start `hk_camera_node` and `auto_aim_node` from the `rm26_auto_aim` package. Check the system with `ros2 node list` and `ros2 topic hz /chassis/feedback`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WeitianYuan-web/rm26_ros2_ws/blob/master/README.md) | Setup, build, node start order, topic tables and troubleshooting (Chinese) |
| `src/rm26_auto_aim/` | Auto-aim logic and Hikvision camera capture nodes |
| `src/rm_if_chassis_control/` | Chassis speed control and feedback over serial |
| `src/rm_gimbal_control/` | Gimbal pitch and yaw control |
| `src/ammo_booster_control/` | Feeder motor control over CAN; also publishes gimbal gyro Z rate |
| `src/vt_remote_control/` | Parses video-link remote serial data into stick, mouse, keyboard and switch topics |
| `src/rm_serial_cm/` | Basic serial node, marked as a placeholder |
| [`setup.sh`](https://github.com/WeitianYuan-web/rm26_ros2_ws/blob/master/setup.sh) | CAN configuration and serial port permissions |
| [`start_all.py`](https://github.com/WeitianYuan-web/rm26_ros2_ws/blob/master/start_all.py) | By its name, starts all nodes; `stop_all.py` is its counterpart. Not in the README; a top-level startup guide with a Chinese file name may cover it |
| [`enable_start_all_autostart.sh`](https://github.com/WeitianYuan-web/rm26_ros2_ws/blob/master/enable_start_all_autostart.sh) | By its name, enables start at boot; a matching disable script and `rm26-start-all.service` sit beside it |
| [`robot_monitor_web/`](https://github.com/WeitianYuan-web/rm26_ros2_ws/tree/master/robot_monitor_web) | By its name, a web monitor for the robot, with `run_monitor_web.sh` beside it. Not covered in the README |
| [`Top_Mode.md`](https://github.com/WeitianYuan-web/rm26_ros2_ws/blob/master/Top_Mode.md) | Separate document not described in the README; the name may refer to spinning mode |

## Good to know

- No license is stated, so reuse terms are unknown. Ask the author before copying code.
- The README gives no auto-aim method, detection model, accuracy, frame rate or latency, and no test or match results.
- The README does not name the robot type, chassis wheel type, motor models or camera model. Check the source before planning a port.
- Chassis control goes through a serial link, so a separate embedded controller probably sits on the other end. The README does not mention its firmware or link to it.
- Nodes exchange mostly plain array messages. `/vt_remote/channels` is an Int16MultiArray ordered ch0, ch1, ch2, ch3, wheel, so other code must match the index order.
- The gimbal gyro topic `/gimbal/gyro_z` is published by `ammo_booster_node`, not by the gimbal node. Keep that node running if other code needs the topic.
- For another robot, check the serial port names, baud rate and CAN interface first. The README shows these as launch parameters.
- If a serial port fails to open, rerun `./setup.sh` or add the user to the `dialout` group and log in again. If the camera node fails, check the `/opt/MVS` path and the camera network port.
- The repository was created 2026-02-15 and last changed 2026-03-20. This note is based on the README and top-level file list only; the source code was not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
