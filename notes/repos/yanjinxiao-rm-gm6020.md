# rm_gm6020: GM6020 dual-loop controller and motor simulator for ROS 2

<!-- source: https://github.com/yanjinxiao/rm_gm6020 -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: ROS 2 C++ angle and speed controller for the DJI GM6020 gimbal motor, with a simulated motor node for tuning without hardware. -->

ROS 2 C++ package with a cascaded angle and speed controller for the DJI GM6020 gimbal motor, plus a simulated motor node for tuning without hardware. By GitHub user yanjinxiao; no team or robot type is stated. It is a small demo: the README describes no CAN driver for a real motor.

[Repository](https://github.com/yanjinxiao/rm_gm6020) · C++ · license: not stated · last change 2026-09-27

## What you need

- ROS 2 (README sources Jazzy)
- colcon and a C++ compiler
- std_msgs (all topics use `std_msgs/msg/Float64`)
- Foxglove for plotting (optional)
- No motor needed for the simulation

## Build and run

1. Create a workspace with `mkdir -p ~/gm6020_ws/src` and clone the repository into `~/gm6020_ws/src`.
2. From `~/gm6020_ws`, run `source /opt/ros/jazzy/setup.bash`, then `colcon build --packages-select rm_gm6020`.
3. Run `source install/setup.bash` in every terminal you use.
4. Terminal 1, simulated motor: `ros2 run rm_gm6020 mock_motor_node`.
5. Terminal 2, speed test with a 3 rad/s square wave: `ros2 run rm_gm6020 demo_controller_node`.
6. For the angle test, stop the first controller so two nodes do not both command torque, then run `ros2 run rm_gm6020 demo_controller_node --ros-args -p mode:=1` (the README writes `-r`; see the notes).
7. In Foxglove, plot `/mock/velocity/data` and `/control/torque/data` on the same axes to check tracking.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/yanjinxiao/rm_gm6020/blob/main/README.md) | Chinese documentation: topics, parameters, gains and design reasons |
| `include/rm_gm6020_tuning/double_loop_controller.hpp` | Speed loop, angle loop and feedforward; gains are in `DoubleLoopParams` |
| `include/rm_gm6020_tuning/pid.hpp` | Positional PID with integral and output limits |
| `include/rm_gm6020_tuning/first_order_low_pass.hpp` | First-order low-pass filter for measured speed |
| `include/rm_gm6020_tuning/mock_gm6020.hpp` | Motor model: first-order dynamics, speed delay and quantization noise |
| `src/mock_motor_node.cpp` | Simulated motor node; publishes angle and speed at 1 kHz |
| `src/demo_controller_node.cpp` | Controller node with square-wave reference and debug log |

## Good to know

- Gains: `speed_kp` 0.015, `speed_ki` 0, `speed_kd` 0, `speed_ff` 0.05, `angle_kp` 3.0. The speed filter cutoff is 20 Hz. Limits are 2.2 N·m torque and 10 rad/s speed.
- Feedforward supplies most of the steady torque: T = Kp * (target speed - measured speed) + `speed_ff` * target speed. The author derives viscous damping of about 0.06 N·m·s/rad from the manual's 156 rpm/(N·m) gradient.
- Integral is off because the author saw slow limit cycles near zero speed with no load. Derivative is off because the ESC reports whole rpm, giving steps of about 0.1 rad/s that differentiation amplifies.
- The simulation includes a 2-sample speed feedback delay. The README warns that high inner-loop gain causes oscillation because of it. The angle loop crosses over at about 0.5 Hz.
- Parameters: `mode` (0 speed, 1 angle), `speed_setpoint` (3.0 rad/s), `auto_square_wave` (true), `square_period_s` (3.0 s). Gains are set in the header, not listed as node parameters.
- The README sets parameters with `--ros-args -r name:=value`. In ROS 2, `-r` remaps names and `-p` sets parameters, so the README's angle-mode command probably leaves `mode` at 0.
- For a real GM6020 you must add a CAN interface that converts the torque command to motor commands and publishes angle and speed. The README does not describe one.
- The gains were chosen for no load. Expect to retune for a real gimbal's inertia, friction and gravity load; the README has no gravity compensation.
- The README gives no step-response figures or plots. No license is stated, so ask the author before reusing the code. The repository was created and last changed on 2026-09-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
