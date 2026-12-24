# rmcs_dart_automation: dart launcher task manager for RMCS, Alliance (NJUST)

<!-- source: https://github.com/Alliance-Algorithm/rmcs_dart_automation -->
<!-- section: embedded/dart-drone-control -->
<!-- about: C++ ROS 2 plugin for the RMCS framework that queues dart launcher tasks: launch prep, firing, leveling, calibration and vision yaw aiming. -->

C++ plugin for the RMCS robot framework that sequences a dart launcher: launch preparation, firing, chassis leveling, calibration and vision yaw aiming. Written by team Alliance of Nanjing University of Science and Technology. The README covers the software only and does not state how far it has been tested.

[Repository](https://github.com/Alliance-Algorithm/rmcs_dart_automation) · C++ · Alliance (Nanjing University of Science and Technology) · license: not stated · last change 2026-09-15

## What you need

- RMCS framework (the component derives from `rmcs_executor::Component`)
- ROS 2 with `rclcpp` and `std_msgs`; distribution not stated
- Dart launcher with a belt-driven carriage, encoder feedback and a trigger release
- Remote control with left and right three-position switches
- For yaw aiming: a vision source, since setpoints are target pixel X values

## Build and run

1. The README gives no build or launch commands. `CMakeLists.txt`, `package.xml` and `plugins.xml` show it is packaged as a ROS plugin.
2. Set `launch_carriage_position_1..4` on `dart_manager`: encoder values relative to the calibrated carriage zero.
3. Set `vision_aim_target_setpoint_1..4` on `dart_manager`: target pixel X for darts 1 to 4. Later darts reuse setpoint 4.
4. Calibrate and level by publishing `std_msgs/msg/Int32` to `/carriage/calibrate`, `/chassis/calibrate` and `/chassis/leveling`. Each message triggers its command once.
5. Prepare a launch: hold the left switch at MIDDLE and move the right switch MIDDLE to DOWN. Repeating it before firing sends `dart-launch-cancel`.
6. Fire: hold the left switch at MIDDLE and move the right switch MIDDLE to UP.
7. Aim yaw by vision: command `yaw-command:vision-aim`, which picks the setpoint from `fire_count`. The README lists no switch or ROS topic that triggers it, or `dart-init`.
8. Cancel: both switches DOWN. Recover from an error: left switch DOWN to MIDDLE.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/rmcs_dart_automation/blob/main/README.md) | State machine, command list, remote control mapping, parameters |
| `src/manager/dart_manager.cpp` | Component entry point |
| `src/manager/remote_command_bridge.cpp` | Turns remote control and ROS topic input into commands on `/dart/manager/command` |
| `src/manager/runtime/` | Action runtime and `task_factory`, which builds each task |
| `include/rmcs_dart_guidance/task/` | Launcher tasks |
| `include/rmcs_dart_guidance/action/` | Individual actions that tasks are assembled from |
| `include/rmcs_dart_guidance/resource/` | Input/output wrappers for the mechanisms |
| `include/rmcs_dart_guidance/msg/` | Command and state enums |
| [`base_action_and_task.md`](https://github.com/Alliance-Algorithm/rmcs_dart_automation/blob/main/base_action_and_task.md) | By its name, notes on the base actions and tasks; contents not reviewed |
| [`dart-guidance-refactor.md`](https://github.com/Alliance-Algorithm/rmcs_dart_automation/blob/main/dart-guidance-refactor.md) | By its name, notes on a guidance refactor; contents not reviewed |
| [`game-task.md`](https://github.com/Alliance-Algorithm/rmcs_dart_automation/blob/main/game-task.md) | By its name, notes on match tasks; contents not reviewed |
| [`test/`](https://github.com/Alliance-Algorithm/rmcs_dart_automation/tree/main/test) | Tests; contents not reviewed |

## Good to know

- Three states: IDLE, RUNNING, ERROR. A failed task zeroes the outputs and enters ERROR, which pauses scheduling until `recover` is sent.
- `cancel` stops the current task and clears the queue. The README's state diagram shows cancel leading to ERROR, so expect to send `recover` afterward.
- After calibration the carriage goes to position 1. After each shot it moves to position 2, 3, then 4, and `fire_count` increases only once that move succeeds. Later shots reuse position 4.
- `recover` resets `fire_count` to 0, so after a mid-sequence recovery the next shot is treated as the first dart. Check the carriage position and yaw setpoint before firing.
- Motor actions can end in three ways: hold zero velocity, hold torque so the timing belt keeps pressing the carriage, or keep the last output until the next command.
- Tasks run actions in sequence; `ActionSet` runs actions in parallel and succeeds only if all succeed. New behavior is added by deriving `Action` or combining existing ones.
- To use it on another launcher, expect to retune carriage positions and pixel setpoints and to match its RMCS interfaces to your hardware. It is not described as a standalone program.
- Missing from the README: build steps, RMCS version, motor and board models, camera, wiring, mechanical design and any accuracy results.
- No license is stated, so reuse terms are unclear; ask the team before copying code. Repository created 2026-01-31, last changed 2026-09-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
