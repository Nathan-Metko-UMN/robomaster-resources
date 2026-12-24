# Ember (Sc_sim): Phoenix 2026 auto-aim with IMM tracking and a simulator interface

<!-- source: https://github.com/omupw/Sc_sim -->
<!-- section: vision/auto-aim -->
<!-- about: C++ infantry auto-aim from Phoenix (Hangzhou Dianzi University), 2026, with IMM tracking of variable-speed spinning targets, power rune code and a Godot simulator interface. -->

C++ auto-aim code from team Phoenix (Hangzhou Dianzi University), 2026 season, mainly for infantry. It adds an IMM motion model for targets whose spin speed varies, power rune code, and a mode that runs against the Godot simulator rm_aim_sim. Tested on a robot; quickstart guide and some refactoring are unfinished.

[Repository](https://github.com/omupw/Sc_sim) · C++ · PHOENIX (Hangzhou Dianzi University) · 2026 · license: MIT · last change 2026-11-11

## What you need

- Industrial camera or USB camera (test programs exist for both); the team's tests used a 6 mm lens
- Embedded controller link: the README mentions a C board, and there is a test for it
- DM (Damiao) IMU: a test program is included
- CMake and a C++ compiler
- ROS 2 serial_driver for the build, according to the library index, although the README says the project does not depend on ROS
- Simulation only: rm_aim_sim (Godot), not included in this repository

## Build and run

1. Read `Quickstart.md` for setup; the README marks it as not finished. The README itself gives no build commands, only that the project uses `CMakeLists.txt`.
2. Pick or edit the YAML file for your robot in `configs/`; `Config_Adjustion_Tutor.md` appears to be the tuning guide.
3. Calibrate with `calibration/`: `capture.cpp` collects data, `calibrate_camera.cpp` finds intrinsics, `calibrate_handeye.cpp` does hand-eye calibration. `calibrate_robotworld_handeye.cpp` also finds the calibration board position.
4. To test without a robot, set up rm_aim_sim, follow `docs/simulator.md`, then run `build/standard_sim configs/sim.yaml`.
5. Check single parts with the programs in `tests/`, for example `auto_aim_test.cpp` on recorded video or `planner_test_offline.cpp` without a robot.

## Where things are

| Path | What is there |
|---|---|
| `docs/simulator.md` | How to connect the auto-aim to the rm_aim_sim simulator |
| [`Quickstart.md`](https://github.com/omupw/Sc_sim/blob/main/Quickstart.md) | Setup guide, unfinished |
| [`src/`](https://github.com/omupw/Sc_sim/tree/main/src) | Application layer: the main programs |
| `tasks/auto_aim/` | Armor plate auto-aim algorithms |
| `tasks/auto_buff/` | Power rune algorithms |
| `tasks/omniperception/` | All-around perception algorithms |
| [`io/`](https://github.com/omupw/Sc_sim/tree/main/io) | Hardware abstraction layer |
| [`configs/`](https://github.com/omupw/Sc_sim/tree/main/configs) | One YAML file per robot, plus `sim.yaml` for simulation |
| [`calibration/`](https://github.com/omupw/Sc_sim/tree/main/calibration) | Camera and hand-eye calibration programs |
| [`tests/`](https://github.com/omupw/Sc_sim/tree/main/tests) | Test programs for camera, detector, gimbal, planner, firing and ROS messages |
| [`tools/`](https://github.com/omupw/Sc_sim/tree/main/tools) | Shared code: Kalman filter, trajectory solver, logger, plotter, recorder |
| [`imm.md`](https://github.com/omupw/Sc_sim/blob/main/imm.md) | Notes on the IMM tracker, judging by the file name |

## Good to know

- Reported result: good tracking and hits within 4 m using a 6 mm lens, and at least 40% hit rate against a target spinning at about 2 turns per second. The team calls this a conservative estimate and gives no test data.
- Firing is decided by a finite state machine that also chooses which armor plate to shoot based on spin speed. The outpost has its own model and firing window.
- Known conflict: the planner overwrites the aimer output, so two sources compete for the single message sent to the C board. Splitting planner, aimer and shooter is on the to-do list.
- Other open items: rework of the fire decision, tracker support for targets that change both height and spin speed, and retraining of the large and small power rune models.
- The main branch targets infantry. The README sends other robots to their own branches; this copy may not contain them. The sentry version needs ROS because it shares a virtual serial port with navigation.
- The README's experimental section describes ideas it marks as not added: corner reprojection ESEKF and factor graph optimization.
- The same section lists the simulation setup as not added and says the outpost still needs a new model there, yet the README also documents a simulator entry point. The GitHub description says the interface leaves original functions and structure unchanged.
- Built from several open-source projects, including WUST-RM awakening, Tongji sp_vision_25, rm_vision, Shenzhen University RobotDetectionModel and Jilin University JLU_VISION. This repository is under the MIT license.
- All documentation listed in the README is likely in Chinese. This note is based on the README and file list only; the code and other guides were not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
