# TurtleBase: lower-board control module for a dual-board sentry, SCNU Vanguard, 2027

<!-- source: https://github.com/SCNU-Vanguard/TurtleBase -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C++ lower-board module for SCNU Vanguard's 2027 dual-board sentry: 1 kHz DM4310 big-yaw control, board sync checks and omni wheel chassis command shaping. -->

A single-header C++ module by VANGUARD (South China Normal University, Foshan Campus) for the lower board of its 2027 dual-board Turtle Sentry. It controls the big-yaw motor at 1 kHz, checks the link to the upper board and shapes chassis commands. It is one module, not a complete firmware project.

[Repository](https://github.com/SCNU-Vanguard/TurtleBase) · C++ · VANGUARD (South China Normal University, Foshan Campus) · 2027 · license: Apache-2.0 · last change 2026-12-06

## What you need

- DM4310 big-yaw motor with a 4:1 reduction
- Omni wheel chassis with four M3508 motors
- Big-yaw IMU data: Euler angles and angular velocity
- Upper board running `SCNU-Vanguard/TurtleHead` (same-or-dev)
- `SCNU-Vanguard/SharedTopicFDCAN` to bridge topics between the boards
- `QDU-Robomaster/Motor` (same-or-dev)
- `QDU-Robomaster/Chassis` (same-or-dev), used as `Chassis<Omni>` with `PowerControl`
- LibXR (PID, thread and Euler angle types) and Eigen matrix types
- `xrobot` command-line tool to generate the configuration

## Build and run

1. Add the module to a lower-board firmware project with its dependencies: Motor, Chassis and TurtleHead.
2. Run `xrobot instance add` to generate the instance entry. The team keeps its entry in `User/sentry_chassis.yaml`, in a separate board project.
3. In the YAML, declare the `chassis` instance before `turtle_base`, then pass `motor_big_yaw` and `chassis` as arguments.
4. Set `big_yaw_zero` to your measured encoder zero (code default -1.557231, team example 6.2915) and `big_yaw_ratio` to your reduction (4.0).
5. Set `chassis_cmd_flip_180: true` if the chassis is mounted reversed by 180 degrees. Check `big_yaw_follow_sign` and `big_yaw_imu_reverse` for your wiring.
6. Set `chassis_cmd_out_topic` to `chassis_cmd_shaped`, as in the example.
7. Bridge the topics shared with the upper board through SharedTopicFDCAN, including `sentry_ctrl_sync` and `turtle_base_status`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/TurtleBase/blob/master/README.md) | Chinese and English description of modes, parameters with defaults, topics and a YAML example |
| [`TurtleBase.hpp`](https://github.com/SCNU-Vanguard/TurtleBase/blob/master/TurtleBase.hpp) | The only C++ source file listed: the module class and its control logic |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/TurtleBase/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/SCNU-Vanguard/TurtleBase/tree/master/.github) | GitHub configuration folder; contents not shown |
| [`LICENSE`](https://github.com/SCNU-Vanguard/TurtleBase/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Big-yaw modes: RELAX (no torque), FOLLOW (tracks small yaw, 0.03 deadband), HOLD (keeps the entry heading), DIRECT (tracks a world-frame angle) and LOCK_ZERO (locks to chassis zero while the head retracts or extends, to avoid collisions).
- Big yaw drops to RELAX if board sync is stale (100 ms default) or its motor is offline. A stale big-yaw IMU (50 ms) does the same except in LOCK_ZERO, which uses the motor encoder instead.
- After a lost link, the lower board increments an epoch number that the upper board must echo before sync resumes. A replacement upper board program must implement this handshake.
- LOCK_ZERO adds PD, anti-windup integral and chassis-acceleration feedforward terms. The chassis may spin only once the lock is valid, limited by default to 4.0 rad/s and 10.0 rad/s^2.
- The lock is entered within 0.06 rad, but the default window to keep it is wide: 1.2 rad and 4.0 rad/s. Check this against your own mechanical clearance.
- The LOCK_ZERO gains (7.2 on angle error, 1.2 on velocity error) are given as fixed numbers and are not in the parameter list, so another robot may need a code edit.
- Wheel kinematics, power limiting and M3508 speed control are in the QDU Chassis module. The ammo feed is on the upper board, so `bullet_count` here is always 0.
- The README names no main controller board or toolchain and gives no build or flash steps, wiring, PID tuning guide or test results.
- The GitHub description says 2026 Turtle Sentry, but the README says 2027. The repository was created and last changed on 2026-12-06. The license is Apache-2.0.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
