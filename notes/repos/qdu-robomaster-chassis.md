# Chassis: LibXR C++ control module for mecanum, omni and swerve drives, QDU RoboMaster

<!-- source: https://github.com/QDU-Robomaster/Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: LibXR C++ chassis module from Qingdao University for mecanum, omni and swerve drives, with torque control, referee-based power limiting and supercapacitor boost. -->

A C++ template module that runs wheel speed loops, power limiting and mode switching for mecanum, omni wheel or swerve chassis. Written by QDU RoboMaster (Qingdao University) for its LibXR-based robot code. It is one module of a larger system, not a complete firmware.

[Repository](https://github.com/QDU-Robomaster/Chassis) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-02

## What you need

- LibXR and the `xrobot` command-line tool
- 4 drive wheel motors; the power model uses the M3508 current-to-torque ratio
- Swerve only: 4 steering motors, using the GM6020 ratio
- Mecanum only, optional: 1 track motor
- Supercapacitor, read through the PowerControl module
- Referee system, for power limit and buffer energy
- Gimbal code that publishes `yawmotor_angle`; omni also needs `pitchmotor_angle` and gimbal attitude
- QDU-Robomaster modules: Motor, RMMotor, CMD, PowerControl, Referee, SuperPower
- xrobot-org modules: BMI088, MadgwickAHRS

## Build and run

1. In an XRobot project, add the module with `xrobot instance add QDU-Robomaster/Chassis --template-arg Omni`. Use `Mecanum` or `Helm` (swerve) instead of `Omni` as needed.
2. In the YAML config, list the RMMotor, CMD, PowerControl and Referee instances before the chassis, then enter their ids as its dependencies.
3. Set `motor_steer_0..3`: all `nullptr` for `Omni`, all four steering motors for `Helm`, and only `motor_steer_0` for a `Mecanum` with a track. Write pointers as `'&id'`.
4. Fill `chassis_param` with your robot's values: wheel radius and wheel-to-center distance in m, reduction ratio, and for omni also weight in N, center-of-mass height, length and width.
5. Set the PIDs as C++ designated initializers, for example `'{.p = 0.05, .out_limit = 5.0}'`. Fields left out use defaults: `k` is 1.0, `cycle` is false, the rest are 0.
6. For `Helm`, set the steering zero points in the `zero_` array in `Helm.hpp`.
7. Bind remote controller events to the chassis mode IDs from `GetEvent()`, usually with an `EventBinder`.
8. Match the topic names: it reads `chassis_cmd`, `chassis_ref` and `yawmotor_angle`. Omni also reads `gimbal_euler` and `pitchmotor_angle`. Swerve publishes `delta_yaw`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/Chassis/blob/master/README.md) | Chinese and English documentation: control chain, parameters, topics and a full YAML example |
| [`Chassis.hpp`](https://github.com/QDU-Robomaster/Chassis/blob/master/Chassis.hpp) | Template shell that forwards constructor parameters and exposes mode events |
| [`Mecanum.hpp`](https://github.com/QDU-Robomaster/Chassis/blob/master/Mecanum.hpp) | Mecanum wheel chassis, with optional track drive and referee UI |
| [`Omni.hpp`](https://github.com/QDU-Robomaster/Chassis/blob/master/Omni.hpp) | Omni wheel chassis, with attitude feedforward and referee UI |
| [`Helm.hpp`](https://github.com/QDU-Robomaster/Chassis/blob/master/Helm.hpp) | Swerve chassis, including the `zero_` steering zero points |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/Chassis/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/Chassis/tree/master/.github) | GitHub configuration; contents not shown in the file list |

## Good to know

- The control thread runs every 2 ms and sends torque commands. Wheel torque is limited to 6 N·m on mecanum and omni, and 4.4 N·m on swerve; swerve steering is limited to 2.5 N·m.
- It uses the referee power limit if data arrived within 1 s and the limit is above 1 W. Otherwise it falls back to 70 W for mecanum or 100 W for omni and swerve.
- In boost mode, supercapacitor energy above 0.25, 0.5 and 0.8 raises the power limit by 100, 200 and 300 W on mecanum and omni, or 40, 70 and 100 W on swerve.
- On mecanum and omni, spin speed drops with translation input, low buffer energy and strong power limiting. Defaults: 35 to 70 J buffer range, 0.55 minimum scale.
- Mecanum has a `TRACK_START` mode: a track drives forward and backward, the wheels add sideways motion and assistance, and power goes to the track first.
- Swerve has fewer features: no referee UI and no buffer-based spin scaling. The README describes the switch to `RELAX` on lost control only for mecanum and omni, so check this in `Helm.hpp`.
- The YAML example uses values from a real omni wheel infantry: 0.065 m wheel radius, 0.26 m wheel-to-center, 15.7647 reduction ratio, 230 N weight. Retune for another robot.
- The README does not cover building or flashing a full firmware, the supported main controller, dependency versions or test results.
- License: Apache-2.0. The README has full English text next to the Chinese. Repository created 2025-10-04, last changed 2026-12-02.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
