# TongjiCV: third-party architecture notes on Tongji SuperPower's sp_vision_25 auto-aim

<!-- source: https://github.com/Taconana886/TongjiCV -->
<!-- section: vision/tutorials -->
<!-- about: Third-party Chinese study notes and an Xmind map explaining the architecture of Tongji SuperPower's 2025 sp_vision_25 auto-aim framework; no code. -->

A written analysis and an Xmind mind map of sp_vision_25, the 2025 season C++ auto-aim and fire-control framework by Tongji University's SuperPower team. It is one person's study assignment, not a Tongji release, and contains no code.

[Repository](https://github.com/Taconana886/TongjiCV) · 2025 · license: not stated · last change 2026-08-27

## What you need

- Xmind, to open the mind map
- Described framework runs on: NUC12 i7 onboard computer
- Described framework has a built-in driver for: Hikrobot MV-CS016-10UC camera
- Described framework software: C++, YOLO11 detector, TinyMPC, no ROS

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Taconana886/TongjiCV/blob/main/README.md) | Short overview: data flow, code layers, differences from rm_vision, Hikrobot camera notes (Chinese) |
| Markdown file ending in sp_vision_25.md (Chinese file name) | Main analysis: modules with real file and function names, data flow, rm_vision comparison, camera adaptation, lessons learned |
| The .xmind file (Chinese file name) | Mind map of the same architecture |

## Good to know

- There is nothing to build or run here. For the code, go to https://github.com/TongjiSuperPower/sp_vision_25.
- Data flow described: camera, YOLO11 detector, pose solver, whole-robot estimator (EKF plus tracker), planner (TinyMPC) or aimer, then `cboard` communication, which sends gimbal angles and fire commands to the embedded controller.
- Layers of sp_vision_25 as described: `io` for hardware abstraction, `tasks` for functions, `tools` for utilities, `calibration`, and `src` with one main program per robot type.
- Differences from rm_vision listed in the README: a single-process framework without ROS, a neural network that detects four points per armor plate, and MPC trajectory planning for aiming decisions.
- For a Hikrobot camera, the README says to reuse `io/hikrobot/` and edit only `configs/camera.yaml`, then redo intrinsic calibration (`calibration/calibrate_camera.cpp`) and hand-eye calibration. These paths are in sp_vision_25, not here.
- The README gives end-to-end latency as about 15 ms and says to calibrate it on your own setup with slow-motion video. It does not show how the figure was measured.
- The author says the notes come from reading the source and the official README. Check details against the original code. The author's own team is not named.
- This note is based on the README and file list only; the full analysis and mind map were not read. Both have Chinese titles, so expect to need translation.
- No license is stated. The repository was created and last changed on 2026-08-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
