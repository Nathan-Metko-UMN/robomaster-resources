# Chassis: omni, mecanum and swerve chassis module for XRobot, PLDX (GUET)

<!-- source: https://github.com/GUET-PLDX/Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: XRobot C++ chassis module from PLDX (GUET) for omni, mecanum or swerve wheels, with power limiting, spin mode and omni slope feedforward. -->

C++ chassis control module for the XRobot/LibXR embedded framework, by team PLDX of Guilin University of Electronic Technology. A template parameter selects omni, mecanum or swerve wheels (swerve is called Helm in the code). It is one module, not a complete firmware; the example configuration is for a sentry.

[Repository](https://github.com/GUET-PLDX/Chassis) · C++ · PLDX (Guilin University of Electronic Technology) · license: not stated · last change 2026-12-02

## What you need

- XRobot 1.0.1 with LibXR 2.0
- CAN bus and wheel motors; steering motors for the swerve (Helm) type
- DR16 remote receiver
- BMI088 IMU
- Module qdu-future/BMI088
- Module qdu-future/RMMotor
- Module qdu-future/CMD
- Module xrobot-org/MadgwickAHRS
- A PowerControl object to bind to the chassis (not in the README's dependency list)

## Build and run

1. In an existing XRobot firmware project, add the module: `xrobot_add_mod Chassis --instance-id chassis`.
2. In the module's `template_args`, choose the ChassisType: Omni, Mecanum or Helm.
3. Bind the wheel motors, steering motors, CMD and PowerControl. Take constructor argument names and order from `Chassis.hpp`.
4. Fill in `task_stack_depth` and the single `param` mapping: 18 geometry and dynamics values, 16 PID sets, thread priority and three topic names. List every field in struct order.
5. Generate the main file: `xrobot_gen_main`.
6. Build with `cube-cmake --build <your build directory> --`. The README's own command uses a path from the author's computer.
7. Test switching between RELAX, FOLLOW and ROTOR first, then test the whole robot.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GUET-PLDX/Chassis/blob/master/README.md) | Chinese documentation: setup, parameters, topics, feedforward behavior |
| [`Chassis.hpp`](https://github.com/GUET-PLDX/Chassis/blob/master/Chassis.hpp) | Entry point: wrapper that selects the wheel type and exposes the event interface; constructor and Param definitions |
| [`Omni.hpp`](https://github.com/GUET-PLDX/Chassis/blob/master/Omni.hpp) | Omni wheel implementation; the README documents this one in most detail, including slope and force feedforward |
| [`Mecanum.hpp`](https://github.com/GUET-PLDX/Chassis/blob/master/Mecanum.hpp) | Mecanum wheel implementation |
| [`Helm.hpp`](https://github.com/GUET-PLDX/Chassis/blob/master/Helm.hpp) | Steered wheel (swerve) implementation |
| [`CMakeLists.txt`](https://github.com/GUET-PLDX/Chassis/blob/master/CMakeLists.txt) | CMake file for the module |

## Good to know

- No license is stated in the repository listing, so ask the team about reuse terms.
- The full motor and PID example, `User/RobotConfig/sentry_chassis.yaml`, belongs to the firmware project and is not in this repository. The README gives no link to it and no flashing steps.
- Example values: wheel radius 0.075 m, wheel to center 0.245 m, reduction ratio 19.2, mass 28 kg, yaw inertia 0.58 kg m2, acceleration limit 2.0 m/s2. Replace them for another robot.
- Omni slope compensation under remote control uses AHRS roll and pitch, weight as mass x 9.81, and a soft dead zone of about 3.6 degrees. Check AHRS axes and compensation direction before driving.
- In navigation modes the upstream software must supply slope compensation. Omni then takes body-frame speeds in m/s and rad/s.
- Omni force and torque feedforward is added to speed PID output and expires after 30 ms without fresh data. For `ff_max_force_n` and `ff_max_torque_nm`, 0 derives the limit automatically, a positive value sets it, and a negative value disables that feedforward.
- The current HostDataLink path accepts body-frame speeds from the onboard computer but turns force feedforward off. The README says to recheck PID gains and slope compensation if this mix changes.
- Subscribes to `chassis_cmd`, `chassis_ref` (referee chassis power data), `chassis_euler` and `yawmotor_angle`. It includes power limiting, loss-of-control protection and energy-based scaling of spin speed.
- The README reports no measured results, and the file list shows no tests.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
