# Code tour: robomaster_ros: ROS 2 driver and URDF models for the DJI RoboMaster EP and S1

<!-- source: https://github.com/jeguzzi/robomaster_ros -->
<!-- section: s1-ep/ros -->
<!-- about: ROS 2 Python driver for the DJI RoboMaster EP and S1, with topics, actions and URDF models for chassis, gimbal, arm, gripper, camera and sensors; it has no firing command. -->

A Python ROS 2 node on a PC or onboard computer that connects to a DJI RoboMaster EP or S1 through a forked DJI Python SDK and exposes its parts as topics, services and actions. It covers 17 modules and reconnects after a lost link. Several launch arguments do not reach the node, and the only tests are lint checks.

[Repository](https://github.com/jeguzzi/robomaster_ros) · license: MIT · commit `a8cdf42` of 2026-10-02 · [README notes](../repos/jeguzzi-robomaster-ros.md)

## How it runs

1. `robomaster_ros/launch/ep.launch` or `s1.launch` includes `main.launch` with `model` set. `main.launch` turns arguments into node parameters: arm and gripper default on for EP, gimbal and blaster on for S1.
2. `robomaster_ros/robomaster_ros/robomaster_driver.py`: `main` creates a `MultiThreadedExecutor`, builds a `RoboMasterROS` node, spins until its `disconnection` future is done, then stops the node and builds a new one if `reconnect` is true.
3. `robomaster_ros/robomaster_ros/client.py`: `RoboMasterROS` reads `conn_type` and `serial_number`. In `sta` mode `wait_for_robot` scans until a robot answers. It then calls `ep_robot.initialize`.
4. `robomaster_ros/robomaster_ros/modules/__init__.py`: the `modules` dict maps names to classes. `client.py` creates each one whose `<name>.enabled` is true; each declares its own parameters and topics. Then it publishes `connected` (latched).
5. Commands in: `modules/chassis.py` takes `cmd_vel` and `cmd_wheels`, `modules/gimbal.py` takes `cmd_gimbal`, `modules/arm.py` takes `cmd_arm` and `target_arm_position`, `modules/led.py` takes `leds/effect` and `leds/color`.
6. Long moves are ROS actions: `move`, `move_arm`, `move_gimbal`, `recenter_gimbal`, `gripper`, `move_servo`, `play`. Most use `wait_action` in `action.py`, which sends feedback and marks the action failed if no update arrives within 0.5 s.
7. State out: SDK callbacks publish `odom`, `imu` and `state` (`modules/chassis.py`), `battery`, `hit` (`modules/armor.py`), `range_<i>` (`modules/tof.py`) and `vision`. Rates snap to 0, 1, 5, 10, 20 or 50 Hz. Armor, ToF and vision are off by default.
8. `modules/camera.py` publishes `camera/image_color`, `camera/image_h264`, `camera/image_color/ffmpeg`, `camera/camera_info` and audio topics. Video defaults to `ON_DEMAND` (2), which tracks subscriber counts; audio defaults to off (0) in `main.launch`.
9. Modules send joint angles to `joint_states_p`. `robomaster_description/launch/main.launch` feeds them to `joint_state_publisher`, and `model.launch.py` expands the xacro model for `robot_state_publisher`.
10. `client.py`: a 5 s timer is reset by each SDK heartbeat. If it fires, `heartbeat_check` ends the `disconnection` future, and `robomaster_driver.py` aborts and stops all modules.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/README.md) | Install steps, launch commands and argument tables. Some defaults and topic names differ from the code. |
| [`robomaster_ros/launch/main.launch`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/launch/main.launch) | All launch arguments with descriptions, and how they map to node parameters. Read this first. |
| [`robomaster_ros/robomaster_ros/robomaster_driver.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/robomaster_driver.py) | Entry point of `robomaster_driver`: executor, Ctrl+C handling and the reconnect loop. |
| [`robomaster_ros/robomaster_ros/client.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/client.py) | `RoboMasterROS` node: connection, module creation, frame prefix, heartbeat check, shutdown. |
| [`robomaster_ros/robomaster_ros/__init__.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/__init__.py) | `Module` protocol: `__init__(robot, node)`, `stop()`, `abort()`. |
| [`robomaster_ros/robomaster_ros/modules/`](https://github.com/jeguzzi/robomaster_ros/tree/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/modules) | One file per robot part: chassis, gimbal, arm, gripper, camera, armor, LED, servo, UART, PWM, ToF, vision and others. |
| [`robomaster_ros/robomaster_ros/modules/chassis.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/modules/chassis.py) | Mecanum wheel speed formulas, odometry, IMU, covariances, `move` action, `engage_wheels` service. Part of this file was cut from the view used here. |
| [`robomaster_ros/robomaster_ros/modules/camera.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/modules/camera.py) | Video and audio streams, calibration loading, on-demand publishing. Part of this file was cut from the view used here. |
| [`robomaster_ros/robomaster_ros/action.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/action.py) | Helpers around SDK actions: `wait_action`, `abort_action`, `remove_action_with_target`. |
| [`robomaster_ros/robomaster_ros/utils.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/robomaster_ros/utils.py) | Degree and radian conversion, and rounding of rates to the values the driver allows. |
| [`robomaster_ros/config/`](https://github.com/jeguzzi/robomaster_ros/tree/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_ros/config) | Logitech F710 gamepad maps, camera calibrations for 360, 540 and 720 lines (real and simulation), and `servos.yaml`. |
| [`robomaster_msgs/`](https://github.com/jeguzzi/robomaster_ros/tree/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_msgs) | Custom message, service and action definitions. Their contents were not in the view used here. |
| [`robomaster_description/launch/model.launch.py`](https://github.com/jeguzzi/robomaster_ros/blob/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_description/launch/model.launch.py) | Runs xacro with `name`, `camera_yaw` and the pose of up to 4 ToF sensors, then starts `robot_state_publisher`. |
| [`robomaster_description/urdf/`](https://github.com/jeguzzi/robomaster_ros/tree/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/robomaster_description/urdf) | Xacro models of the EP, the S1 and their parts. Their contents were not in the view used here. |
| robomaster_ros/robomaster_ros/discover.py and connect.py | Command line tools: list and probe robots on the network, and show a QR code that joins a robot to a WiFi network. |
| [`docker/`](https://github.com/jeguzzi/robomaster_ros/tree/a8cdf42b5a7157fa3699eaa9dbb6ae021570c9c3/docker) | Folders for Foxy, Galactic, Humble, Iron, Jazzy, Lyrical and Rolling, each with a Dockerfile and compose files for EP and S1. |

## To run it on your robot

- Link: set `conn_type` (`sta` router, `ap` robot access point, `rndis` USB) and `serial_number` in `main.launch`. With an empty serial number it takes the first robot found.
- Several robots: set `name` in `main.launch`. It becomes the ROS namespace and the frame prefix `tf_prefix`.
- Arm: calibrate `left_motor_zero` and `right_motor_zero` (default 1024 counts), `left_motor_angle` (0.073304 rad), `right_motor_angle` (-0.274016 rad), directions and indexes in `main.launch`.
- Chassis size: `RADIUS = 0.05` (m) and `AXIS = 0.2` are constants in `modules/chassis.py`. Change them, `wheel_speeds_from_twist` and `WHEEL_FRAMES` for another mecanum wheel chassis.
- Camera: replace the `rm_camera_calibration_<resolution>.yaml` files in `robomaster_ros/config/`, or pass `camera_calibration_file`. Set `camera_yaw` if the camera is turned on the arm.
- Gamepad: button and axis numbers in `joy_config_ep.yaml` and `joy_config_s1.yaml` are for a Logitech F710 with its back switch on D. Drive scales are 1.5 (linear) and 3 (angular).
- Custom servos: edit `robomaster_ros/config/servos.yaml` (`index`, `name`, `angle`, `value`, `direction`), set `servo` true and `arm` false. The launch file warns against enabling both.
- A robot without the DJI SDK: all modules work through a `robomaster.robot.Robot` object, so `client.py`, `action.py` and each class in `modules/` need a new backend. Only the topic layout, messages and launch structure carry over.

## Worth reusing

- `modules/h264_parser.py`: splits an H.264 byte stream into packets with a keyframe flag and a counter. Needs only PyAV (`av`).
- `modules/bridge.py`: numpy image to `sensor_msgs/Image` without OpenCV. Needs numpy and `sensor_msgs`.
- `camera.py`: the `ActiveMode` pattern with `PublisherEventCallbacks`, which tracks subscribers per topic. Needs `rclpy.event_handler`; it falls back to a 1 s timer.
- `action.py`: `wait_action` adds feedback, timeout and stall detection to DJI SDK actions. Useful in any Python project on that SDK; it relies on private SDK fields.
- `client.py` with `robomaster_driver.py`: a heartbeat timer plus future pattern that tears down and rebuilds a node after a lost link. Needs `rclpy`.
- `model.launch.py`: builds launch arguments from a Python function signature and runs xacro in process. Needs `xacro` and `launch_ros`.

## Watch out

- The driver cannot fire. `modules/blaster.py` only switches the blaster LED through `blaster_led`.
- The chassis command timeout is off by default (`chassis_timeout` 0.0), so the deadman check is disabled. Set a positive value in seconds before driving.
- Some launch arguments never reach the node: `reconnect` is not passed, and `uart_baudrate`, `uart_rx_enable`, `uart_tx_enable`, `chassis_imu_includes_orientation` and `chassis_error_angular_velocity_xy` use names the code does not declare.
- S1 gamepad: `joy_config_s1.yaml` publishes to `mode` and `lock`, but `modules/gimbal.py` listens on `gimbal/mode` and `gimbal/lock`. `teleop_linux.launch` always loads the S1 map, even with `model:=ep`.
- Start-up can hang: `wait_for_robot` loops until a robot is found, and `query_gripper_state` in `modules/gripper.py` waits with no timeout for a gripper status. The gimbal also recenters as soon as its module starts.
- Rate 0 is listed as valid, but `chassis_rate:=0` divides by zero in `modules/chassis.py`. `sbus` has a default rate of 0 and no launch argument for it, so enabling it alone publishes nothing.
- README errors: images are on `camera/image_color`, not `camera/image_raw`; arm zeros default to 1024, not 1242 and 1273; video options are modes -1 to 2, not booleans; `git clone` is run before entering `src`; some pip URLs contain spaces.
- Docker tags are mixed: the `iron` compose files use the `humble` image, and `teleop` in `foxy/s1`, `jazzy/ep` and `jazzy/s1` uses another release. `setup.py` still says `TODO` for the license; the repository is listed as MIT.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
