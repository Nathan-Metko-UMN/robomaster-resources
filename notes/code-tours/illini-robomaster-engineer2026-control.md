# Code tour: Illini RoboMaster 2026 engineer arm: MoveIt 2 and AprilTag cube teleoperation

<!-- source: https://github.com/illini-robomaster/Engineer2026_Control -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 2 Humble and MoveIt 2 control for a 6-axis engineer arm, steered by moving an AprilTag cube in front of a webcam, with a UART bridge and a main controller emulator. -->

ROS 2 Humble stack for a 6-axis engineer arm on an OrangePi, plus a ROS-free Python webcam client. The operator moves an AprilTag cube and the arm follows through MoveIt Servo and a UART link to the main controller. Simulation, homing and test tools are included; the main controller firmware is not.

[Repository](https://github.com/illini-robomaster/Engineer2026_Control) · Illini RoboMaster (University of Illinois Urbana-Champaign) · 2026 · license: not stated · commit `2984164` of 2026-03-13

## How it runs

1. `arm_bringup/launch/arm_bringup.launch.py` kills old ROS nodes, then starts MoveIt, teleoperation and, with `use_real_robot:=true`, the UART bridge.
2. `robotic_arm_v4_urdf/launch/moveit_control.launch.py` starts `move_group` and RViz at 2 s and `servo_node` at 4 s, then calls `/servo_node/start_servo` at 6 s.
3. On the operator's PC, `arm_vision/main.py run` reads the webcam. `CubeDetector.detect` in `detector.py` turns each visible tag into a cube pose and averages them.
4. `WorkspaceMapper.map` in `workspace.py` converts the cube pose from the camera frame to an end-effector target in `base_link`, using `config/workspace.yaml`.
5. `PoseSocketClient` in `socket_client.py` sends the newest pose as one JSON line (`x y z qx qy qz qw`) over TCP port 9999 and reconnects after 1 s if the link drops.
6. `socket_teleop_node.py` compares the target with the TF pose at 30 Hz and publishes a clamped proportional `TwistStamped` on `/servo_node/delta_twist_cmds`. It sends zero after 0.4 s without data.
7. MoveIt Servo, set by `servo_params.yaml`, turns the twist into `/arm_controller/joint_trajectory` about every 34 ms. With `teleop_mode:=ik_direct`, `ik_teleop_node.py` calls `/compute_ik` instead.
8. In simulation, `control.launch.py` spawns `arm_controller` in ros2_control. On the real robot it spawns no controllers, and `uart_bridge_node.py` takes over that topic and the `follow_joint_trajectory` action.
9. `_tx_loop` in `uart_bridge_node.py` applies sign and gear ratio and writes a 16-byte frame at 20 Hz: `0xA5`, `0x0C`, six int16 values in 0.01 degree, CRC16-MODBUS.
10. `_rx_loop` in the same file reads frames of the same format from the main controller and publishes `/real_joint_states` and `/joint_states`, which MoveIt and TF use as the real arm position.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/README.md) | Architecture diagram, build steps and launch commands for each mode |
| [`arm_bringup/launch/arm_bringup.launch.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_bringup/launch/arm_bringup.launch.py) | Top-level launch file with all arguments; `view.launch.py` beside it shows encoder angles in RViz |
| [`arm_vision/main.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_vision/main.py) | Client commands: `calibrate-camera`, `calibrate-cube`, `run` |
| [`arm_vision/arm_vision/detector.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_vision/arm_vision/detector.py) | `CubeDetector`: tag detection and cube pose averaging |
| [`arm_vision/arm_vision/workspace.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_vision/arm_vision/workspace.py) | `WorkspaceMapper`: camera frame to robot frame; values are in `arm_vision/config/workspace.yaml` |
| [`arm_vision/arm_vision/cube_cal.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_vision/arm_vision/cube_cal.py) | Measures where each tag sits on the cube; writes `arm_vision/data/cube_config.yaml` |
| [`arm_teleop/arm_teleop/socket_teleop_node.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_teleop/arm_teleop/socket_teleop_node.py) | Default teleoperation node: TCP server and proportional controller |
| [`arm_teleop/arm_teleop/ik_teleop_node.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_teleop/arm_teleop/ik_teleop_node.py) | Alternative node that solves IK directly and skips MoveIt Servo |
| [`arm_teleop/config/teleop_params.yaml`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_teleop/config/teleop_params.yaml) | Gains, speed limits, deadbands and timeouts for the teleoperation nodes |
| [`arm_hardware/arm_hardware/uart_bridge_node.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_hardware/arm_hardware/uart_bridge_node.py) | Serial protocol, trajectory playback, position hold and encoder feedback |
| [`arm_hardware/config/hardware_params.yaml`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_hardware/config/hardware_params.yaml) | Joint signs, gear ratios, send rate and a description of the serial frame |
| [`arm_hardware/arm_hardware/homing_node.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_hardware/arm_hardware/homing_node.py) | Moves joint groups to 0 rad in an order chosen from the `Joint2` angle |
| [`robotic_arm_v4_urdf/config/`](https://github.com/illini-robomaster/Engineer2026_Control/tree/29841646c9312d84c727cb9c7b02720ef4b467fb/robotic_arm_v4_urdf/config) | MoveIt, IK, Servo, joint limit and controller settings |
| [`robotic_arm_v4_urdf/launch/`](https://github.com/illini-robomaster/Engineer2026_Control/tree/29841646c9312d84c727cb9c7b02720ef4b467fb/robotic_arm_v4_urdf/launch) | Launch files for MoveIt, ros2_control, RViz display and Gazebo |
| [`scripts/`](https://github.com/illini-robomaster/Engineer2026_Control/tree/29841646c9312d84c727cb9c7b02720ef4b467fb/scripts) | `mcu_emulator.py` fakes the main controller, `test_pose_sender.py` fakes the vision client; the rest are shell helpers |
| [`arm_teleop/arm_teleop/apriltag_teleop_node.py`](https://github.com/illini-robomaster/Engineer2026_Control/blob/29841646c9312d84c727cb9c7b02720ef4b467fb/arm_teleop/arm_teleop/apriltag_teleop_node.py) | ROS-based tag node with its own `cube_geometry.yaml`; not registered in `setup.py`, so `ros2 run` cannot start it |

## To run it on your robot

- Arm model: replace the URDF and `robotic_arm_v4.srdf` in `robotic_arm_v4_urdf/`. Keep the names `Joint1` to `Joint6`, `base_link`, `End_Effector` and group `arm`, or change them in every config file, `homing_node.py` and `joint_monitor_node.py`.
- `hardware_params.yaml`: set `joint_sign_flip` (now -1, -1, 1, -1, -1, 1) and `joint_gear_ratio` (now 2.0 for `Joint1`, 1.0 for the others) for your motors.
- Serial port: pass `uart_port:=/dev/yourdevice` at launch. Editing `port` in `hardware_params.yaml` has no effect through the launch files, because they override it with an empty default. Baud rate is 115200.
- Main controller firmware: write your own side of the 16-byte frame described in `uart_bridge_node.py`. For another joint count, change `_FRAME_LEN`, `_FRAME_SIZE`, both `6h` formats and the CRC offset 14.
- `arm_vision/config/workspace.yaml`: set `cam_origin` (0, 0, 0.20 m), `ee_origin` (0.426, 0, 0.395 m), `scale` (2.0 per axis) and `cam_to_robot` for your camera position and arm reach.
- Camera and cube: rerun both calibration commands; the checkerboard default is 8x5 inner corners, not 9x6 as the help says. Stored data is for 640x480 and 32 mm `tag36h11` tags. `_CUBE_DEPTH` in `cube_cal.py` is 0.020 m, for a 40 mm cube.
- `arm_vision/main.py` opens the camera with `cv2.CAP_DSHOW`, a Windows backend, and sets exposure to -2. Change both to run the client on Linux.
- Limits and gains: set `joint_limits.yaml` for your joints, then tune `kp_linear` (5.0), `kp_angular` (4.0) and the speed limits in `teleop_params.yaml`.

## Worth reusing

- `uart_bridge_node.py`: links MoveIt to a main controller over serial without a ros2_control hardware plugin. Needs `rclpy`, `control_msgs` and pyserial.
- `scripts/mcu_emulator.py`: virtual serial port with simulated motors and a watchdog warning. Uses only the Python standard library and needs a system with pseudo-terminals, such as Linux.
- `arm_vision/`: 6-axis pose input from a webcam and a tagged cube, with calibration tools. Needs OpenCV, NumPy, SciPy, PyYAML and `pupil-apriltags`, but no ROS.
- `socket_teleop_node.py`: drives MoveIt Servo to an absolute pose sent as JSON over TCP, so any input device can use it. Needs TF and a running `servo_node`.
- `scripts/test_pose_sender.py`: sends typed, fixed or demo poses to the TCP port to test the arm without a camera. Uses only the Python standard library.
- `cube_cal.py`: finds the relative poses of several tags on one object from frames that show two or more tags. Needs `pupil-apriltags` and a camera calibration.

## Watch out

- View-only mode does transmit. The README says no motion commands are sent, but after the first encoder frame `_tx_loop` keeps sending that first position at 20 Hz, so the motors may hold or pull back.
- Homing order is the reverse of the README and log text. In `homing_node.py`, `Joint2` >= 0 moves `Joint3` first and `Joint2` < 0 moves `Joint2` first. Check which order is safe before using `run_homing:=true`.
- There is no enable button or workspace limit. When the cube is detected, the arm heads for its absolute target at up to 1.5 m/s and 2.0 rad/s, and Servo has `use_collision_checking: false`.
- The bridge checks no joint limits. Frame values clip at 327.67 motor degrees, so `Joint1` with its 2:1 ratio stops at about 163.8 degrees although `joint_limits.yaml` allows 180.
- Trajectory cancel may not work in time. `_exec_cb` in `uart_bridge_node.py` blocks in a sleep loop while `main` uses plain `rclpy.spin`, so a cancel request waits until the motion ends.
- In `keyboard_teleop_node.py`, Space is called an emergency stop but only publishes one zero twist, and does nothing in joint mode. H only prints a hint and does not home the arm.
- Each bringup launch runs `pkill -9` on `move_group`, `rviz2` and other ROS processes, and deletes `/dev/shm/fastrtps_*`. This also hits other ROS projects on the same computer.
- The serial frame carries six joint angles only: no gripper or suction cup command. The main controller firmware is not included. `setup.py` files say BSD, but the file list has no license file.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
