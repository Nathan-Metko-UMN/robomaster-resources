# HeroLauncher: four-friction-wheel hero shooter module, QDU-Robomaster

<!-- source: https://github.com/QDU-Robomaster/HeroLauncher -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: LibXR C++ module for a hero shooter with four friction wheels and a feeder wheel, with soft start, first-shot calibration, torque-based shot detection, heat limiting and referee UI. -->

A LibXR/XRobot C++ module by QDU-Robomaster (Qingdao University) that runs a hero robot's shooter: four friction wheels in two stages plus one feeder wheel, with firing limited by barrel heat. It is one header to add to a larger XRobot project, not complete robot firmware.

[Repository](https://github.com/QDU-Robomaster/HeroLauncher) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-11-20

## What you need

- LibXR (no version stated)
- `QDU-Robomaster/RMMotor` module: drives all five motors
- `QDU-Robomaster/Motor` module: motor command and feedback types
- `QDU-Robomaster/CMD` module: fire command and control events
- `QDU-Robomaster/Referee` module: heat data and UI drawing
- 4 friction wheel motors and 1 feeder motor supported by `RMMotor` (models not stated)
- Torque feedback from friction wheel 2, used to detect shots
- `xrobot` command-line tool; `EventBinder` is the usual way to bind remote controller events

## Build and run

1. In an XRobot project, set up instances of `CMD`, `RMMotor` (five of them) and `Referee`. They must be listed before this module in the YAML configuration.
2. Run `xrobot instance add QDU-Robomaster/HeroLauncher` to write an instance into the configuration.
3. Fill in the instance ids for `cmd`, `fric_motor_0` to `fric_motor_3`, `motor_trig` and `ref`. Motors 0 and 1 are the first stage, 2 and 3 the second.
4. Set `trig_gear_ratio`, `num_trig_tooth`, `fric_setpoint_speed_0`, `fric_setpoint_speed_1` and the PID values for your hardware.
5. Check that `launcher_cmd_topic_name` and `launcher_ref_topic_name` match the names set in the CMD and Referee modules.
6. Bind remote controller events to `SET_FRICMODE_RELAX`, `SET_FRICMODE_SAFE` and `SET_FRICMODE_READY`, usually with `EventBinder`. CMD's start and lost-control events both switch to `RELAX`.
7. Switch to `READY` to spin up the wheels, then set `isfire` in `launcher_cmd`. The first fire command starts feeder calibration, which ends once soft start has finished and a shot is detected.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/HeroLauncher/blob/master/README.md) | Bilingual Chinese and English: behavior, constructor, parameters, topics, sample YAML configuration, dependencies |
| [`HeroLauncher.hpp`](https://github.com/QDU-Robomaster/HeroLauncher/blob/master/HeroLauncher.hpp) | The module's only listed C++ source file |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/HeroLauncher/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/HeroLauncher/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/QDU-Robomaster/HeroLauncher/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is fully bilingual, so an English reader can use it directly. This note is based on the README and file list, not on the source code.
- Heat is estimated locally: each detected shot adds 100, and the referee system's cooling value is subtracted over time. The feeder wheel stops advancing when less than 100 heat remains below the limit.
- A shot is counted when the absolute torque of friction wheel 2 exceeds 0.05 (unit not stated). No parameter for this threshold is documented, so expect to check it in the code for a different shooter.
- First-shot calibration turns the feeder wheel backward by 2*pi/1000 rad per cycle until a shot is detected, then sets the target to the zero point minus 0.65 rad. So calibration fires a projectile, and the offset probably depends on the feeder geometry.
- Soft start caps friction wheel output at 0.1 until wheel 0 exceeds its target speed, then raises it to 1.0. Only wheel 0 is checked.
- Defaults and sample YAML differ: 3900 and 2700 rpm with friction wheel P gain 0.0003, against 3730 and 4000 rpm with 0.00048. The README does not say which robot or muzzle speed either set suits.
- Holding `isfire` for more than 200 ms enters `CONTINUE` mode, but the README describes feeder motion only for `SINGLE`. Check the code for continuous fire behavior.
- If the feeder motor reports an error, such as long loss of feedback, the firing state resets and all motors relax. The README describes no jam handling and no equivalent check for the friction wheel motors.
- Not stated: main controller, motor models, build and flash steps, muzzle speed or spread results, and season. License is Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
