# diablo_ros2: ROS 2 control packages for Direct Drive's DIABLO wheel-legged robot

<!-- source: https://github.com/DDTRobot/diablo_ros2 -->
<!-- section: embedded/balance-control -->
<!-- about: Direct Drive's ROS 2 Foxy packages for commanding the DIABLO wheel-legged robot over serial and reading its IMU, motor and battery data, with RViz and Gazebo packages. -->

Vendor ROS 2 packages from Direct Drive (DDTRobot) that control the DIABLO wheel-legged robot over a serial port. They accept motion commands and publish IMU, motor, battery and status data, with keyboard control plus RViz and Gazebo packages. This is a commercial robot SDK, not a RoboMaster team's robot code.

[Repository](https://github.com/DDTRobot/diablo_ros2) · C++ · license: Apache-2.0 · last change 2024-06-29

## What you need

- DIABLO robot from Direct Drive
- Raspberry Pi or Horizon X3 Pi, joined to the robot control board by a 40-pin cable
- Serial port: /dev/ttyS3 on X3 Pi, /dev/ttyAMA0 on Raspberry Pi
- Ubuntu 20.04 Desktop or Server
- ROS 2 Foxy
- colcon (python3-colcon-common-extensions)
- rosdep, installed through pip3, for the full build

## Build and run

1. Factory robots ship with the ROS 2 driver installed. Rebuild only if you change the computer or the serial port.
2. Set the port in `diablo_interaction/diablo_ctrl/src/diablo_ctrl.cpp`: the default is `Hal.init("/dev/ttyS3")`; use `/dev/ttyAMA0` on a Raspberry Pi.
3. Basic version: in `~/diablo_ws/src` run `git clone -b basic https://github.com/DDTRobot/diablo_ros2.git`. For the full version, clone without `-b basic`.
4. Full version only: run `sudo rosdep init` and `rosdep update`, then in `~/diablo_ws` run `rosdep install -i --from-path src --rosdistro foxy -y`.
5. In `~/diablo_ws` run `colcon build`, then `source install/setup.bash`.
6. Terminal 1, takes SDK control of the robot: `ros2 run diablo_ctrl diablo_ctrl_node`.
7. Switch off the handheld remote, or key presses do nothing. Terminal 2: `ros2 run diablo_teleop teleop_node`. Key `z` stands, `x` crawls, `w/a/s/d` drive, `c` jumps.
8. To reach the robot from another computer on the same network, run `export ROS_DOMAIN_ID=5` there first.

## Where things are

| Path | What is there |
|---|---|
| `docs/docs_en/README_EN.md` | English version of the README |
| `diablo_interaction/diablo_ctrl` | Node that takes SDK control of the robot; the serial port is set in src/diablo_ctrl.cpp |
| `diablo_interaction/diablo_teleop` | Keyboard control; the README points to teleop.py for more command examples |
| [`diablo_common/`](https://github.com/DDTRobot/diablo_ros2/tree/main/diablo_common) | Robot SDK and shared code |
| `diablo_ception/diablo_body` | Built-in robot sensors |
| `diablo_interfaces/motion_msgs` | Custom messages for basic robot control |
| `diablo_visualise/diablo_simulation` | RViz2 and Gazebo simulation |
| `diablo_visualise/diablo_rviz2_plugin` | Custom remote-control panel for RViz2 |
| `diablo_visualise/diablo_simpose_trans` | Converts motor angles to RViz2 display angles |
| [`README.pdf`](https://github.com/DDTRobot/diablo_ros2/blob/main/README.pdf) | PDF file named README; contents not checked |

## Good to know

- Commands go to `/diablo/MotionCmd` (`motion_msgs/msg/MotionCtrl`): forward, left, up, roll, pitch and leg_split. Set `mode_mark` to true to change modes such as stand or jump, and false for plain motion commands.
- Feedback topics under `/diablo/sensor/` are Imu and ImuEuler (50 Hz), Motors, Battery and Body_state. Motors gives turns, position (rad), speed (rad/s) and current (A) for six motors, plus both leg lengths (m).
- Listed speed limits: forward 1.0 m/s in low-speed mode and 1.6 m/s in high-speed mode, turning 5.0 rad/s, roll 0.2 rad/s while standing.
- The README describes a command and feedback interface only. It does not explain the balance controller or show how to adapt the code to a self-built balancing infantry.
- Status codes: ctrl_mode 1 means the SDK has control; robot_mode 2 is crawling, 3 standing, 4 going down, 5 standing up. error_msg 2064384 means all six motors are disconnected. For other codes the README refers you to DDT support.
- README slip: the battery section gives Body_state as its topic, but its example command and the topic list use `/diablo/sensor/Battery`. The status section has the reverse error in its example command.
- For one startup fault, shown only as a picture, the FAQ says to use the `basic` branch and check the 40-pin cable. For another, it says to correct the serial port in `diablo_ctrl.cpp` and rebuild.
- Default logins are published: root/root on the X3 Pi and diablo/diablo123 on the Raspberry Pi. Change them before putting the robot on a shared network.
- License is Apache-2.0. Last change was 2024-06-29, and Foxy is the only ROS 2 release named. For work without ROS, the README points to the separate `diablo-sdk-v1` repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
