# XTYF_Balance_wheellegbot: wheel-legged balancing infantry simulation, team XTYF, 2026

<!-- source: https://github.com/Alexei-the-rookie/XTYF_Balance_wheellegbot -->
<!-- section: autonomy/simulation -->
<!-- about: ROS 2 Jazzy and Gazebo simulation of team XTYF's 2026 wheel-legged balancing infantry, with an 8-state LQR in Python and torque control of six joints; no hardware interface. -->

Gazebo simulation of a two-wheeled, wheel-legged robot, made as a pretest for team XTYF's 2026 balancing infantry. An 8-state LQR on a virtual leg model balances it and tracks speed commands by torque control of six joints. It works in simulation only; there is no hardware interface.

[Repository](https://github.com/Alexei-the-rookie/XTYF_Balance_wheellegbot) · Python · 2026 · license: Apache-2.0 · last change 2026-12-20

## What you need

- Ubuntu 24.04 (recommended)
- ROS 2 Jazzy
- Gazebo Sim 8 (Harmonic)
- System Python 3.12 at `/usr/bin/python3`, not conda
- `ros_gz_sim`, `ros_gz_bridge`, `gz_ros2_control`
- `controller_manager`, `joint_state_broadcaster`, `forward_command_controller`
- `robot_state_publisher`, `xacro`
- `teleop_twist_keyboard` and `xterm` for keyboard driving (optional)

## Build and run

1. Clone the repository into the `src/` folder of a ROS 2 workspace, for example `~/dev_ws/src/`.
2. From the workspace root, run `source /opt/ros/jazzy/setup.bash`.
3. Build with `colcon build --packages-select balance_bot`, then run `source install/setup.bash`.
4. Start everything with `ros2 launch balance_bot control.launch.py`. Gazebo opens paused and unpauses once the controllers are active.
5. Drive from the `xterm` window: `i` forward, `,` backward, `j` left, `l` right, `k` stop.
6. Without `xterm`, publish speed: `ros2 topic pub -r 10 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}, angular: {z: 0.0}}"`.
7. Stop with a zero command: `ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{}"`.

## Where things are

| Path | What is there |
|---|---|
| `src/balance_bot/src/initial_pose_controller.py` | Main node: LQR, motion control, odometry and all key parameters |
| `src/balance_bot/src/startup_activator.py` | Activates the controllers, then unpauses Gazebo |
| `src/balance_bot/launch/control.launch.py` | Starts Gazebo, controllers and keyboard control; sets the spawn height |
| `src/balance_bot/config/controllers.yaml` | ros2_control setup, 100 Hz update rate |
| `src/balance_bot/urdf/bot_with_sensors.xacro` | Top-level robot model with IMU |
| `src/balance_bot/urdf/wheel_leg_initial_pose.xacro` | Body, both legs and the ros2_control interfaces |
| `src/balance_bot/urdf/leg_initial_pose_module.xacro` | Leg geometry, mass and joint limit macros |
| `src/balance_bot/src/controller.cpp` | Placeholder only; the control logic is in Python |

## Good to know

- Model size: upper leg 0.230 m, lower leg 0.287 m, wheel radius 0.058 m, nominal virtual leg length 0.176 m. Torque limits: hip 30 Nm, knee 50 Nm, wheel 15 Nm.
- The LQR gain is computed at startup from the mass, inertia and geometry in the URDF. Wheel position has zero weight, so the robot holds speed, not position.
- Yaw rate uses a separate PI loop, and PD loops handle roll and the angle split between the legs. The LQR covers only a symmetric planar model, not full 3D dynamics.
- Acceleration feedforward shifts leg angle and length to move the center of mass, so the body stays close to level when speeding up or braking.
- The README reports stable tracking in headless Gazebo at 0.8 m/s plus 2.0 rad/s, with about 2.3 degrees peak pitch and under 1 degree roll. These speeds are also the command limits.
- Not supported: active height change, jumping, slopes, adaptation to disturbances, slip estimation. `/odom` uses wheel speed and IMU heading, so it drifts over time.
- `/cmd_vel` has no timeout. The robot keeps its last command until it receives zero speed, so add a watchdog if the input device can disconnect.
- To change leg length, update `target_height`, `virtual_leg_target_length` in the URDF and the spawn height (0.234 m) in the launch file, then recheck the balance point, gravity feedforward and LQR.
- Apache-2.0 license. Keep the `#!/usr/bin/python3` line in the scripts; a conda Python 3.13 may fail to load `rclpy`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
