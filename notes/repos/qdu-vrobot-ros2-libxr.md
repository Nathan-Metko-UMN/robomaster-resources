# ROS2_LIBXR: ROS 2 to LibXR two-way serial bridge, QDU VRobot (Qingdao University), 2026

<!-- source: https://github.com/QDU-VRobot/ROS2_LIBXR -->
<!-- section: electrical/communication -->
<!-- about: ROS 2 workspace that bridges a sentry's onboard computer and its LibXR control board over UART, carrying referee data, gimbal angles, chassis velocity and pose commands. -->

Colcon workspace from VRobot (Qingdao University) that links a ROS 2 onboard computer to an embedded controller over UART in both directions. The topics are for a sentry: referee data and gimbal angles come up, chassis velocity and sentry pose go down. It covers the computer side only.

[Repository](https://github.com/QDU-VRobot/ROS2_LIBXR) · C++ · WEILAI (Qingdao University) · 2026 · license: Apache-2.0 · last change 2026-06-02

## What you need

- Linux onboard computer with ROS 2 and colcon (ROS 2 distribution not stated)
- LibXR main library, git submodule, CMake target `xr`
- SharedTopic, git submodule: receives and parses multiple topics over UART
- SharedTopicClient, git submodule: packs and sends multiple topics over UART
- Embedded controller whose firmware uses the same LibXR topic names and data layouts
- USB serial device; the default in code is VID `16d0`, PID `1492`, alias `navigation`

## Build and run

1. Clone the repository, enter it, then run `git submodule update --init --recursive` to fetch LibXR, SharedTopic and SharedTopicClient.
2. In `src/ros2_libxr/src/ros2libxr.cpp`, edit the `LibXR::LinuxUART` call in the `RMSerialDriver` constructor to match your device VID, PID, alias and baud rate.
3. From the workspace root, run `colcon build`. Build everything the first time because the bridge depends on the two message packages.
4. Run `source install/setup.bash` after each build; without it the node may fail to find its `.so` files.
5. Start the node with `ros2 run ros2_libxr ros2_libxr_node` or `ros2 launch ros2_libxr ros2_libxr_launch.py`.
6. For later changes to the bridge only, rebuild with `colcon build --packages-select ros2_libxr`.
7. To check serial throughput, use the `monitor` subcommand of `shared_topic:<uart_name>` in the LibXR terminal. It shows receive bandwidth in Mbps.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/QDU-VRobot/ROS2_LIBXR/blob/main/readme.md) | Data flow, topic tables, steps for adding a topic, and debugging notes (Chinese) |
| [`src/ros2_libxr/src/ros2libxr.cpp`](https://github.com/QDU-VRobot/ROS2_LIBXR/blob/main/src/ros2_libxr/src/ros2libxr.cpp) | Bridge node: serial port setup and conversion between LibXR and ROS 2 topics |
| [`src/ros2_libxr/include/ros2_libxr/ros2libxr.hpp`](https://github.com/QDU-VRobot/ROS2_LIBXR/blob/main/src/ros2_libxr/include/ros2_libxr/ros2libxr.hpp) | Interfaces, data structures and the lists of topics to receive and send (`XRobotMain`) |
| [`src/ros2_libxr/launch/ros2_libxr_launch.py`](https://github.com/QDU-VRobot/ROS2_LIBXR/blob/main/src/ros2_libxr/launch/ros2_libxr_launch.py) | Launch file for the bridge node |
| [`src/referee_interfaces/msg/referee/`](https://github.com/QDU-VRobot/ROS2_LIBXR/tree/main/src/referee_interfaces/msg/referee) | Referee system messages: robot status, game status, robot HP, buffs, RFID, events, ground robot positions |
| [`src/referee_interfaces/msg/`](https://github.com/QDU-VRobot/ROS2_LIBXR/tree/main/src/referee_interfaces/msg) | Other messages, including SentryState, SetPose, GimbalCmd and OperatingMode |
| [`src/auto_aim_interfaces/msg/`](https://github.com/QDU-VRobot/ROS2_LIBXR/tree/main/src/auto_aim_interfaces/msg) | Auto-aim messages: Armor, Target, Send, Velocity, TrackerInfo and debug types |
| [`.gitmodules`](https://github.com/QDU-VRobot/ROS2_LIBXR/blob/main/.gitmodules) | Submodule definitions for the three external dependencies |

## Good to know

- Board to ROS 2: `ahrs_quaternion` and `yawmotor_angle` become `serial/gimbal_joint_state`. Pitch comes from the AHRS (attitude estimate) and yaw from the last yaw motor angle.
- Board to ROS 2: the `sentry_ref` pack is split into robot status, game status, RFID status and sentry state under `referee/`, plus `/our_outpost_hp`.
- ROS 2 to board: `/cmd_vel` is sent as `chassis_data` and `/referee/set_pose` as `sentry_state`. These are the only two outgoing topics listed.
- The `/cmd_vel` conversion swaps axes: `vx = -linear.y` and `vy = linear.x`. Check this against your own chassis frame before driving.
- Auto-aim message types are included, but the README topic tables list no auto-aim topic going through the bridge. You would have to add one.
- Serial settings are fixed in C++ at 115200 baud, no parity, 8 data bits, 1 stop bit. The README describes changing them only by editing the source.
- To add a topic, edit both the topic list in `ros2libxr.hpp` and the publish or callback code. Names must match the firmware. New message types also need registering in CMake.
- No embedded controller firmware is in the file list. The README names no ROS 2 distribution, board model, tests or measured latency.
- License is Apache-2.0 for the repository; `referee_interfaces` has its own LICENSE file. Creation and last change are both dated 2026-06-02.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
