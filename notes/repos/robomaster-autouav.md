# AutoUAV: DJI's open-source autonomous drone reference design for RMUA 2023

<!-- source: https://github.com/RoboMaster/AutoUAV -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: DJI's RMUA 2023 autonomous drone design using DJI Avata, Jetson Xavier NX and ArduPilot, with parts list, manual, part models and ROS localization and flight examples. -->

Reference design published by RoboMaster (DJI) for the RMUA 2023 autonomous drone event. It combines a DJI Avata platform, an Nvidia Jetson Xavier NX and ArduPilot, with a parts list, build and tuning manual, custom part models and ROS example code.

[Repository](https://github.com/RoboMaster/AutoUAV) · C++ · DJI RoboMaster (official) · 2023 · license: GPL-3.0 · last change 2023-10-27 · **[Code tour](../code-tours/robomaster-autouav.md)**

## What you need

- DJI Avata platform
- Nvidia Jetson Xavier NX onboard computer
- Flight controller running ArduPilot (board model not given in the README)
- D430 camera for visual localization (per the index entry and workspace name)
- ROS with a catkin workspace (version not given in the README)
- Custom parts made from the files in `models/`
- Carbon fiber plate that carries the flight controller
- Rubber bands for the flight controller suspension, preferably industrial grade

## Build and run

1. Get the parts using the bill of materials spreadsheet (.xlsx) in `docs/`.
2. Make the non-standard parts from the files in `models/`.
3. Follow the RMUA 2023 manual (Markdown) in `docs/` for assembly, debugging, parameter setup and program development.
4. Start with the visual localization example in `catkin_ws_d430_ros/src/d430_slam`.
5. Then use `catkin_ws_d430_ros/src/offboard` for position hold, position-control cruise and velocity-control cruise.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster/AutoUAV/blob/master/README.md) | Short overview, flight controller mounting warning and list of examples |
| [`docs/`](https://github.com/RoboMaster/AutoUAV/tree/master/docs) | Bill of materials spreadsheet and the full build, tuning and programming manual |
| [`models/`](https://github.com/RoboMaster/AutoUAV/tree/master/models) | Model files for the custom parts |
| `catkin_ws_d430_ros/src/d430_slam` | Visual localization example |
| `catkin_ws_d430_ros/src/offboard` | Hover, position-control cruise and velocity-control cruise examples |
| [`files/`](https://github.com/RoboMaster/AutoUAV/tree/master/files) | Contents not described in the README |
| [`LICENSE`](https://github.com/RoboMaster/AutoUAV/blob/master/LICENSE) | GPL-3.0 license text |

## Good to know

- The manual hangs the flight controller on rubber bands, which greatly reduces the vibration reaching the IMU.
- Rubber bands left under tension turn brittle and lose elasticity. The README says industrial rubber bands ease the problem.
- The carbon fiber plate also has holes for mounting the flight controller directly, but IMU vibration damping is worse that way.
- The README says the manual takes a builder from zero to a drone that localizes itself and flies under manual or offboard control.
- The README has no build or launch commands, software versions or flight test results. Look for them in the manual, which was not read for this note.
- The manual's file name is in Chinese, so expect to need translation for the assembly and parameter steps.
- The code examples cover basic localization and flight only. The README lists no obstacle avoidance, path planning or race logic.
- The repository was created on 2023-10-26 and last changed on 2023-10-27, so check part availability and software compatibility first.
- Licensed under GNU GPLv3; see `LICENSE` for the terms.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
