# Launcher: hero and infantry shooter control module for LibXR, QDU-Robomaster (Qingdao)

<!-- source: https://github.com/QDU-Robomaster/Launcher -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: LibXR C++ shooter module from Qingdao University with hero (4 friction wheels) and infantry (2) versions, barrel heat limiting and a debug terminal command. -->

C++ embedded control module for a RoboMaster shooter, by the Qingdao University team. It runs friction wheels, feeder wheel and barrel heat limiting, with a hero version (4 friction wheels) or an infantry version (2) chosen by template parameter. It is one module of a larger framework, not a complete firmware.

[Repository](https://github.com/QDU-Robomaster/Launcher) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-10-11

## What you need

- LibXR (version not stated)
- `xrobot` command-line tool to add and configure the module
- QDU-Robomaster modules: CMD, RMMotor, Motor, Referee, DebugCore
- Hero: 4 friction wheel motors and 1 feeder wheel motor
- Infantry: 2 friction wheel motors and 1 feeder wheel motor
- Referee instance publishing heat limit and cooling value
- Board support code that registers a RamFS object

## Build and run

1. Add the module to an XRobot project: `xrobot instance add QDU-Robomaster/Launcher --template-arg HeroLauncher` (or `InfantryLauncher`).
2. In the generated YAML, set the motor, `cmd` and `ramfs` arguments to the ids of existing instances. Those must be listed before this one.
3. Write the back wheel motors as pointers, for example `'&motor_fric_back_left'`. Hero asserts that both are non-null; for infantry they may be `nullptr`.
4. For a hero, replace the generated infantry defaults in `param` with the hero values from the README example, then tune for your robot.
5. Check that `launcher_cmd_topic_name` and `launcher_ref_topic_name` match the names used by the CMD and Referee modules.
6. Bind remote controller events to `SET_FRICMODE_RELAX`, `SET_FRICMODE_SAFE` and `SET_FRICMODE_READY`, usually with `EventBinder`. Wheels reach firing speed only in READY.
7. Build with `DEBUG` defined, then use `launcher once full` or `launcher monitor <time_ms> [interval_ms] [state|motor|heat|shot|full]` in the RamFS terminal.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/Launcher/blob/master/README.md) | Behavior, parameters, topics and a full hero YAML example, in Chinese and English |
| [`Launcher.hpp`](https://github.com/QDU-Robomaster/Launcher/blob/master/Launcher.hpp) | Template shell: control thread, lost-control handling, friction wheel mode events |
| [`HeroLauncher.hpp`](https://github.com/QDU-Robomaster/Launcher/blob/master/HeroLauncher.hpp) | Hero logic: two-stage friction wheels, soft start, first-shot calibration, heat count |
| [`InfantryLauncher.hpp`](https://github.com/QDU-Robomaster/Launcher/blob/master/InfantryLauncher.hpp) | Infantry logic: state machine, jam handling, fire rate and heat control |
| [`HeroLauncherDebug.inl`](https://github.com/QDU-Robomaster/Launcher/blob/master/HeroLauncherDebug.inl) | Hero code for the debug terminal command |
| [`InfantryLauncherDebug.inl`](https://github.com/QDU-Robomaster/Launcher/blob/master/InfantryLauncherDebug.inl) | Infantry code for the debug terminal command |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/Launcher/blob/master/CMakeLists.txt) | CMake build file for the module |

## Good to know

- The README is fully bilingual, so no Chinese is needed. It does not give a supported main controller, motor models, a full firmware build and flash procedure, or measured muzzle speed or spread.
- The control loop sleeps 2 ms per cycle, then reads motors, runs the state machine and heat logic, and outputs PID commands. Losing the control link resets firing and sets friction wheels to RELAX.
- Heat limit is 0 until referee data arrives. Until then infantry will not fire and hero only completes first-shot calibration, so bench tests need a source for the referee topic.
- Hero example: first stage 4950, second stage 3820 (unit not stated), feeder reduction ratio 19.2032, 6 teeth. 100 heat per shot; holding fire over 200 ms gives continuous fire. With no feeder motor feedback, the friction wheels get no output either.
- Infantry defaults: wheel speed 6500 (unit not stated), reduction ratio 36, 10 teeth, 16 Hz. It counts 10 heat per shot; holding fire over 0.5 s gives continuous fire, slowed when 2.3 shots of heat or less remain.
- Infantry jam handling: feeder motor torque above 0.015 counts as a jam and the feeder wheel turns back 0.8 of a shot. The hero section describes no jam handling.
- Shot detection thresholds are given as fixed numbers, not parameters: hero back-left wheel torque above 0.04, infantry both wheels 218 below target speed. Expect to recheck them on other hardware.
- Infantry feeder step and jam reversal are described as 2π/10 per shot, while `num_trig_tooth` is listed only in the speed limit. Check `InfantryLauncher.hpp` before using a feeder wheel without 10 teeth.
- Apache-2.0 license. Created 2025-11-03, last changed 2026-10-11, 0 stars. No season or competition use is stated.

## Known problems and fixes

- **Launcher.hpp:173 warning in bullet_speed_to_fric_rpm: non-void function does not return a value in all control paths** Reported fixed in 2025-11. Update the module if you still see this -Wreturn-type warning, since a missing return value here would affect the friction wheel speed. ([issue 3](https://github.com/QDU-Robomaster/Launcher/issues/3))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
