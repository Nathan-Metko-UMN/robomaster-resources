# sp_vision_25 Gestalt bridge: Tongji SuperPower 2025 auto-aim run against a match simulator

<!-- source: https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge -->
<!-- section: autonomy/simulation -->
<!-- about: Tongji SuperPower's 2025 C++ auto-aim with an added Windows bridge that tests it in closed loop against the Gestalt match simulator, which must be obtained separately. -->

Fork of Tongji SuperPower's 2025 C++ auto-aim framework that adds a Windows program to run the same detection, tracking and firing code in closed loop with the Gestalt game simulator, up to a full sentry match. The original Linux robot code (infantry, sentry, drone) is kept.

[Repository](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge) · C++ · license: MIT · last change 2026-07-13

## What you need

- Simulator path: Windows, Visual Studio 2022 x64, CMake, OpenVINO, OpenCV (vc16 build), Eigen, EasyWS
- Simulator path: a packaged Gestalt game build and scripts from the separate gestalt_system repository
- Robot path: Ubuntu 22.04 on NUC12WSKI7 (i7-1260P, 16 GB)
- Camera: Hikrobot MV-CS016-10UC with 6 mm lens; MindVision SDK also supported
- Embedded controller: RoboMaster Development Board Type C (STM32F407), its BMI088 as IMU
- Link to board: USB2CAN (older) or MicroUSB virtual serial port (newer)
- Linux libraries: OpenVINO, Ceres, OpenCV, fmt, Eigen3, spdlog, yaml-cpp, libusb, nlohmann-json
- Optional: ROS, only for sentry navigation messages
- Debug tools used by the team: NoMachine, PlotJuggler

## Build and run

1. Linux: install the camera SDK, OpenVINO, Ceres and the apt packages listed in the README, then run `cmake -B build` and ``make -C build/ -j`nproc` ``.
2. Linux: run `./build/auto_aim_test` for the recorded-video demo. No robot is mentioned as needed for this step.
3. Windows: configure CMake with `GESTALT_EIGEN_INCLUDE`, `GESTALT_EXTRA_INCLUDE`, `GESTALT_EASYWS_DIR` and `OpenVINO_DIR`, then run `cmake --build build --config Release --target gestalt`.
4. Fetch the tagged game package with `scripts/fetch-package-drop.ps1 -DropId <tag>` in gestalt_system, after checking its manifest and SHA256 values.
5. Terminal A: run `ai-match-selftest.ps1 -SkipMatchStart 1 -MatchObserveSeconds 1200 -MapId 4 -ResX 1280 -ResY 720`, plus `-PackagedExe`, `-WsBind 127.0.0.1` and `-ExtraArgs '-externalvisioncontrol -visionbridge'`. Keep it open.
6. Terminal B: put the OpenCV and OpenVINO DLL folders on `PATH` (error 0xC0000135 means one is missing). Read the port from the `.wsport` file beside the log that terminal A prints.
7. Bench test: raise outpost HP first with `rb-console-exec.ps1 -Command 'BatchSet 10000003 100000 red outpost' -LogPath <log>`, then `gestalt.exe <port> configs\gestalt_sentry_outpost.yaml --timeout=300`. Two more bench configs exist.
8. Full match: `gestalt.exe <port> configs\gestalt_match_sentry.yaml --timeout=600`. Read the final `RESULT` line; exit code 0 means complete, 2 means failed.

## Where things are

| Path | What is there |
|---|---|
| [`src/gestalt.cpp`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/blob/main/src/gestalt.cpp) | Simulator entry point: reuses the auto-aim modules and runs bench tests and full matches |
| [`io/gestalt/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/io/gestalt) | Shared-memory frame capture with camera pose, and the WebSocket link for game attributes and commands |
| [`configs/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/configs) | YAML files per robot, plus gestalt_* files for simulator scenes, distances and the full match |
| [`docs/ai-cookbook-command-guide.md`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/blob/main/docs/ai-cookbook-command-guide.md) | Launch flags, allowed commands for release builds, and acceptance steps |
| [`tasks/auto_aim/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/tasks/auto_aim) | Detector, YOLO variants, PnP solver, tracker, EKF target model, aimer and fire decision |
| [`tasks/auto_aim/planner/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/tasks/auto_aim/planner) | Gimbal trajectory planner with bundled TinyMPC solver |
| [`tasks/auto_buff/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/tasks/auto_buff) | Power rune detection, solving and aiming |
| [`tasks/omniperception/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/tasks/omniperception) | All-around perception code |
| [`src/standard_mpc.cpp`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/blob/main/src/standard_mpc.cpp) | One of the robot main programs; others cover standard, sentry and uav |
| [`calibration/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/calibration) | Camera intrinsic and hand-eye calibration, with a capture tool |
| [`tests/`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/tree/main/tests) | Separate test programs for camera, board, gimbal, detector, planner and ROS |
| [`readme.md`](https://github.com/ChangeClock/sp_vision_25_gestalt_system_bridge/blob/main/readme.md) | Chinese only: simulator command and attribute tables, robot setup, and the aiming theory |

## Good to know

- The simulator is not included. The game package comes from the team's own build storage (a NAS), and the README does not say how outsiders get it. Without it, only the original robot code and video demo are usable.
- Bench results of 2026-07-13, 100 shots each: outpost at 5.9 m turning 144 deg/s, 57% hits; infantry at 6.5 m spinning about 4.2 rad/s, 42%; near-static hero at 5.5 m, 57%.
- Full match of about 7.1 min: 144 shots, 324 damage, 26% detection rate, 4 deaths. The stated 11.2% hit rate is estimated from damage and fits 20 HP per hit; at the README's 24 HP for vehicles it would be about 9.4%.
- Upstream results on real robots at the 2025 national finals: best infantry hit rate 39.6%, normally at least 30%. Kill time for 300 HP at 2 m: about 8 s at 7 rad/s and 10 s at 14 rad/s.
- The planner slows the gimbal before an armor plate switch so the path stays within its maximum acceleration. TinyMPC solves it in under 1 ms. Only infantry used it at the finals.
- The simulator path uses the older Aimer and Shooter modules; the README ties the planner to the Linux path. Simulator scores therefore do not appear to measure the planner.
- The estimator gets no true target position, phase or spin rate from the game. Outpost spin speed is treated as known from the rules, but its direction must be estimated from images.
- After a respawn the bridge applies the camera settings again and checks them. Without this, a 400 cm camera arm and 90 degree FOV can return; damage fell from 377 to 15 in a comparison run.
- Known limit: the code ignores the robot's own movement, so shooting while driving is inaccurate. For another robot, redo the camera and hand-eye calibration and set its YAML file. MIT license.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
