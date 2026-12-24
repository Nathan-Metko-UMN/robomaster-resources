# MyGo: ROS 2 Jazzy control stack for a tracked robot with a 5-DOF arm (MyGo Team, 2026)

<!-- source: https://github.com/AndyYang12345/mygo_ros -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 2 Jazzy workspace for a gamepad-driven tracked robot with a 5-DOF arm, using MoveIt2 on a Raspberry Pi 4B, STM32 boards and a MaixCam2 camera. -->

Onboard computer software for a semi-autonomous tracked robot that picks up and delivers objects, driven with an Xbox gamepad. It covers input parsing, a state machine, MoveIt2 arm planning, serial drivers and a Qt5 menu UI. By the MyGo Team; no university or RoboMaster robot class is stated.

[Repository](https://github.com/AndyYang12345/mygo_ros) · C++ · 2026 · license: Apache-2.0 · last change 2026-05-30

## What you need

- Onboard computer: Raspberry Pi 4B
- Chassis board: STM32F407ZET6; arm and on-vehicle board: STM32F103C8T6
- 5-DOF arm with bus servos and a two-finger gripper
- Tracked differential-drive chassis
- Camera module: Sipeed MaixCam2
- Xbox-compatible gamepad over USB or Bluetooth (README calls it optional for simulation debugging)
- Ubuntu 24.04 or compatible Linux, ROS 2 Jazzy
- GCC 11 or newer (C++17), colcon
- MoveIt2, ros2_control, xacro, Qt5 Widgets, libserial-dev

## Build and run

1. Install ROS 2 Jazzy, then use apt to add the `ros-jazzy-*` packages listed in the README (moveit, ros2-control, ros2-controllers, joy, xacro, rviz2 and others) plus `qtbase5-dev libqt5widgets5 libserial-dev`.
2. Clone: `git clone https://github.com/AndyYang12345/mygo_ros.git ~/mygo_ws`, then `cd ~/mygo_ws`.
3. Install dependencies: `rosdep install --from-paths src --ignore-src -r -y`.
4. Build: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`, then `source install/setup.bash`.
5. On a PC, without MoveIt2 for the arm: `ros2 launch mygo_bringup bringup.launch.xml`. This also starts the chassis, pole and collector serial nodes.
6. On the Raspberry Pi, full system with arm: `ros2 launch mygo_bringup bringup_on_raspi.launch.xml`.
7. Start at boot: copy `scripts/raspi/mygo_ros2_launch.service` to `/etc/systemd/system/`, then run `sudo systemctl enable mygo_ros2_launch.service`.
8. Operator UI, on a PC on the same LAN as the Pi: `ros2 run state_machine menu_ui_node`. Left trigger opens the menu, right trigger confirms, START is the emergency stop.

## Where things are

| Path | What is there |
|---|---|
| `src/mygo_bringup/` | Launch files for PC and Raspberry Pi, controller settings, RViz settings |
| `src/state_machine/` | State machine with 8 main modes and sub-modes, plus the Qt5 menu UI |
| `src/joystick_parser/` | Turns raw /joy data into named stick, button, trigger and combo intents |
| `src/robot_hardware_interfaces/` | Serial nodes for the chassis, arm, recovery pole, collector and camera |
| `src/custom_interfaces/` | 11 custom messages and 1 service, such as ArmPoseTarget and GripperCommand |
| `src/mygo_moveit_config/` | MoveIt2 setup: IK solver, collision matrix, planning groups |
| `src/mygo_robot_description/` | Robot model in Xacro/URDF with STL collision meshes |
| `src/mygo_car_description/` | Full-vehicle URDF and textures |
| `scripts/raspi/mygo_ros2_launch.service` | systemd service that starts the system at boot |
| [`presentation.html`](https://github.com/AndyYang12345/mygo_ros/blob/main/presentation.html) | Presentation file in the repository root; contents not described in the README |

## Good to know

- The STM32 boards connect to the Pi as USB virtual serial ports. The README gives no firmware source, flashing steps or serial protocol, so ask the authors or read the serial nodes before using other boards.
- The vision code is in separate repositories: `mygo_via_maixcdk` for the MaixCam2 and `MygoVison` for OpenCV simulation on a PC. It uses color-blob detection, a Kalman-filtered region of interest and two-axis PID gimbal control.
- The architecture diagram shows the vision module linked over TCP, while the package list includes a camera serial node. Check the code to see which link is used.
- The arm does not use the ros2_control JointTrajectoryController, so there is no system-level closed loop. The angle loop is closed only inside the bus servos.
- The full-vehicle URDF has too many mesh faces and takes 1 to 2 minutes to load on the Raspberry Pi. The authors currently keep only the arm and base in the model.
- Known vision limit: recognition is not yet robust in complex lighting. PID tuning by genetic algorithm applies only to simulation; the real robot still needs manual tuning.
- For another robot, expect to replace the URDF, MoveIt2 settings and serial drivers. The README describes no auto-aim, shooter or referee system support and gives no measured performance results.
- The repository root also has two Chinese Markdown files whose names indicate a script and an outline for an open-source presentation. The README does not describe them.
- License: Apache-2.0. The repository was created 2026-03-01 and last changed 2026-05-30.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
