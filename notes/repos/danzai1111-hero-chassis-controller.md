# hero_chassis_controller: mecanum hero chassis plugin for ROS Noetic and Gazebo

<!-- source: https://github.com/danzai1111/hero_chassis_controller -->
<!-- section: embedded/chassis-control -->
<!-- about: ROS Noetic `ros_control` plugin that drives a four-wheel mecanum hero chassis in Gazebo from `/cmd_vel`, with one PID per wheel, body or global frame commands, odometry and TF. -->

A ROS 1 `ros_control` plugin that turns `/cmd_vel` into torques for the four mecanum wheels of a hero robot and publishes odometry and TF. By GitHub user danzai1111, team not stated. The README reports building and testing it in Gazebo and mentions no real robot test.

[Repository](https://github.com/danzai1111/hero_chassis_controller) · C++ · license: BSD-3-Clause · last change 2026-11-11

## What you need

- ROS Noetic
- Gazebo Classic (tested with 11.15.1)
- `rm_description_for_task` robot model package (separate)
- `gazebo_ros_control`, `controller_manager`, `joint_state_controller`
- `control_toolbox`, `controller_interface`, `hardware_interface`, `realtime_tools`, `pluginlib`
- `roscpp`, `tf`, `control_msgs`, `geometry_msgs`, `nav_msgs`, `std_msgs`
- `teleop_twist_keyboard` for keyboard driving
- `rqt_reconfigure` and `rqt_plot` for PID tuning
- CLion with a Docker toolchain (recommended by the author)

## Build and run

1. Install the ROS dependencies and get the separate `rm_description_for_task` model package.
2. Check `wheel_radius`, `wheel_x_offset` and `wheel_y_offset` in `config/controllers.yaml` against your model. Offsets are in meters from the `base_link` origin to the wheel center, not the full wheel spacing.
3. Open the package's `CMakeLists.txt` in CLion with the Docker toolchain, select the `Debug` configuration and build.
4. Start simulation and controller: `roslaunch hero_chassis_controller run_simulation_and_controller.launch`
5. For commands in the world frame, add `command_mode:=global` to that launch command.
6. Drive from a second, focused terminal: `rosrun teleop_twist_keyboard teleop_twist_keyboard.py cmd_vel:=/cmd_vel`
7. Tune each wheel's PID in `rqt_reconfigure`. In `rqt_plot`, compare `data[0]` (front left target) with `data[1]` (measured) of `/controller/hero_chassis_controller/wheel_state`.
8. Check odometry with `rosrun tf tf_echo odom base_link`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/danzai1111/hero_chassis_controller/blob/master/README.md) | Overview, launch commands, parameter table, topics and demo steps (Chinese) |
| `config/controllers.yaml` | Joint names, wheel geometry, command mode, speed, acceleration and torque limits, PID gains |
| [`launch/`](https://github.com/danzai1111/hero_chassis_controller/tree/master/launch) | Simulation plus controller launch file, and an optional keyboard control launch file |
| [`src/`](https://github.com/danzai1111/hero_chassis_controller/tree/master/src) | C++ source folder |
| [`include/`](https://github.com/danzai1111/hero_chassis_controller/tree/master/include) | C++ header folder |
| `doc/design.md` | Design derivation |
| `doc/validation.md` | Results of the author's validation |
| `doc/git_notes.md` | Git branch and merge records |
| `doc/evidence/pid_tuning_rqt.png` | Plot of target and measured wheel speed from PID tuning |
| [`hero_chassis_controller_plugins.xml`](https://github.com/danzai1111/hero_chassis_controller/blob/master/hero_chassis_controller_plugins.xml) | Plugin description file |
| [`package.xml`](https://github.com/danzai1111/hero_chassis_controller/blob/master/package.xml) | ROS package manifest |

## Good to know

- Each wheel has its own speed PID with torque output. The Gazebo-tuned gains are p=1.2, i=0, d=0, i_clamp=2.0 on all four wheels, so control is effectively proportional only. Expect to retune for another robot.
- Default geometry comes from the `rm_description_for_task` hero model: 0.4 m track, 0.4 m wheelbase, 0.07625 m wheel radius. Another chassis needs its own values and joint names, ordered front left, front right, rear left, rear right.
- In `body` mode, commands are read in `base_link`. In `global` mode, TF rotates the translation command from the world frame into `base_link`.
- Odometry is integrated from measured wheel speeds only. The README mentions no IMU or other correction, so wheel slip would show up as pose error.
- If a wheel exceeds `max_wheel_speed`, all four commands are scaled by the same ratio. `max_wheel_acceleration` limits speed changes (0 turns it off), and `max_effort` caps torque in N·m.
- Target wheel speeds go to zero when `/cmd_vel` stops arriving for longer than a timeout. The README does not give the timeout length.
- The README reports working forward, left and counterclockwise motion, wheel speed tracking, odometry, TF and global mode in simulation, but gives no numeric error figures.
- Not covered in the README: real motors, CAN, referee system power limit, gimbal or shooter. It also gives no command-line build steps and no link to `rm_description_for_task`.
- BSD-3-Clause license. The repository was created 2026-11-10 and last changed 2026-11-11. If the keyboard launch file ignores key presses, use the `rosrun` command instead.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
