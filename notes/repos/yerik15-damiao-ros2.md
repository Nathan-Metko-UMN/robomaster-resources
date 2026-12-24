# damiao_ros2: ros2_control hardware interface for Damiao motors (ROS 2 Humble)

<!-- source: https://github.com/Yerik15/damiao_ros2 -->
<!-- section: embedded/drivers -->
<!-- about: ROS 2 Humble ros2_control plugin in C++ that drives Damiao motors such as the DM4310 and DM4340 through Damiao's USB-to-CAN adapter, with MIT mode commands and a standalone test. -->

A C++ SystemInterface plugin by GitHub user Yerik15 that lets ros2_control read and command Damiao motors such as the DM4310 and DM4340 through Damiao's USB-to-CAN adapter. It is a motor driver example, not code for a specific robot. No team or season is named.

[Repository](https://github.com/Yerik15/damiao_ros2) · C++ · license: Apache-2.0 (README badge) · last change 2025-08-18

## What you need

- Damiao motors, for example DM4310 or DM4340
- Damiao USB-to-CAN adapter, usually seen as `/dev/ttyACMx`
- Linux computer with apt
- ROS 2 Humble
- `libserial-dev`
- ROS packages: `ros2_control`, `hardware_interface`, `pluginlib`, `rclcpp`, `xacro`

## Build and run

1. Install the serial library: `sudo apt update && sudo apt install libserial-dev`.
2. Create a workspace and clone into it: `mkdir -p ~/damiao_ws && cd ~/damiao_ws && git clone https://github.com/Yerik15/damiao_ros2.git .`
3. Install ROS dependencies from the workspace root. The README uses `rosdep install --from-paths src -y --ignore-src`; see the note on the missing `src` folder.
4. Build and source: `colcon build`, then `source ~/damiao_ws/install/setup.bash`.
5. Give access to each serial port, for example `sudo chmod 666 /dev/ttyACM0`.
6. In `damiao_description/config/motors.yaml`, set `serial_port`, `baud_rate` (921600 in the example), `can_id`, `mst_id` and `motor_type` for each joint.
7. In `damiao_description/ros2_control/damiao.ros2_control.xacro`, set the plugin to `dm_hw/DmHW` and define each joint with its parameters and interfaces.
8. To test without ros2_control, set the port and CAN ID in `create_dummy_hardware_info()` in `damiao_hw/test/motor_test.cpp`, rebuild, then run `ros2 run damiao_hw motor_test`. It sends sine position commands.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Yerik15/damiao_ros2/blob/master/README.md) | Setup, configuration and test instructions, in Chinese |
| [`damiao/`](https://github.com/Yerik15/damiao_ros2/tree/master/damiao) | The only top-level folder; the package paths below come from the README and probably sit inside it |
| `damiao_hw/src/damiao.cpp` | Core driver: serial communication and protocol parsing |
| `damiao_hw/src/dm_hw.cpp` | SystemInterface implementation for ros2_control |
| `damiao_hw/include/damiao_hw/` | Header files |
| `damiao_hw/test/motor_test.cpp` | Standalone motor test |
| `damiao_description/config/motors.yaml` | Port, baud rate, IDs and motor type per joint |
| `damiao_description/ros2_control/damiao.ros2_control.xacro` | Hardware plugin, joints and interfaces |

## Good to know

- Each joint exposes five command interfaces for the motor's MIT mode: `position_des`, `velocity_des`, `kp`, `kd` and `feedforward`. State interfaces are `position`, `velocity` and `effort`.
- The README says it works with `joint_trajectory_controller`, but the sample command interfaces have custom names rather than the standard `position`, `velocity` and `effort`. Check this pairing before relying on it. No controller configuration is shown.
- Several USB serial ports and motors can be used together. Motors are told apart by CAN ID, and the example reuses CAN ID 1 on two different ports.
- To adapt it to another robot, edit the YAML and XACRO files; the README says no C++ changes are needed. The standalone test is the exception, since its port and CAN ID are set in the source.
- The README's rosdep command expects a `src` folder, but the listed top level has only `README.md` and `damiao/`. You may need to point `--from-paths` at `damiao` instead.
- The README gives no launch file or command for starting the full ros2_control system. Only the standalone test has a run command.
- No control rate, latency or other test results are given, and the README does not describe fault handling or a safe stop.
- The README has an Apache 2.0 badge, but GitHub reports no license and no license file is in the top-level listing. Ask the author to confirm before reuse.
- The repository was created and last changed on the same day, 2025-08-18, so there is no sign of later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
