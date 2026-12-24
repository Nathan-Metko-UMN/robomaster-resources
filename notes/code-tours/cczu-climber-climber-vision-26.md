# Code tour: Climber_Vision_26: auto-aim for armor plates and power rune, Climber (CCZU), season 2026

<!-- source: https://github.com/CCZU-Climber/Climber_Vision_26 -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim for infantry, sentry and drone with OpenVINO detection, MPC gimbal planning, air-drag trajectory and big power rune blade tracking, based on sp_vision_25. -->

C++ auto-aim for infantry, sentry and drone, based on Tongji's sp_vision_25. It runs on Ubuntu 22.04/24.04 on an i7-13620H onboard computer with OpenVINO, a HikRobot camera and a serial link to a RoboMaster C board. It has full main programs, calibration tools and tests. Only 38 of 165 text files were visible for this tour.

[Repository](https://github.com/CCZU-Climber/Climber_Vision_26) · Climber (Changzhou University) · 2026 · license: MIT · commit `6f8ae25` of 2026-07-31 · [README notes](../repos/cczu-climber-climber-vision-26.md)

## How it runs

1. Start: `scripts/auto_start.sh` runs `./build/standard` with `configs/infantry_5.yaml` under a watchdog (README defaults). `src/standard.cpp` opens `io::Gimbal` and `io::Camera`, loads the models and starts a planning thread.
2. Main loop, `src/standard.cpp`: reads `gimbal.mode()` (`IDLE`, `AUTO_AIM`, `SMALL_BUFF`, `BIG_BUFF`), grabs a frame with timestamp `t`, gets the gimbal quaternion `gimbal.q(t)` and passes it to `solver.set_R_gimbal2world`.
3. Armor detection, `tasks/auto_aim/yolos/`: `YOLO11` (640x640, 38 classes), `YOLOV5` (640x640) or `YOLOV8` (416x416 plus a 32x32 number classifier) returns `Armor` objects with four corner points.
4. Tracking, `tasks/auto_aim/tracker.cpp` and `target.cpp` (not shown): `tracker.track(armors, t)` returns `Target` objects. The first one goes into a one-slot queue, or `std::nullopt` if there is none.
5. Planning, `tasks/auto_aim/planner/planner.cpp`: predicts the target by delay plus flight time, aims at the nearest plate with `AirResistTrajectory`, then solves yaw and pitch with TinyMPC over 100 steps of 10 ms.
6. Fire decision, `planner.cpp`: `plan.fire` is true when the combined yaw and pitch error between target and planned path, 2 steps (20 ms) after the horizon midpoint, is below `fire_thresh`.
7. Power rune detection, `tasks/auto_buff/buff_detector.cpp`: a YOLO pose model gives keypoints, `get_r_center` refines the R mark and `assign_slot` picks 1 of 5 slots. It keeps 1 blade (small) or up to 2 (big). `buff_solver.solve` then adds the 3D pose.
8. Big rune choice, `tasks/auto_buff/buff_big_group.cpp`: `BigTargetGroup` tracks blades. `BigTargetSelector` picks the least gimbal travel (yaw error plus 0.4 x pitch error by default) and stays on that blade while it is valid.
9. Power rune aiming, `tasks/auto_buff/buff_aimer.cpp`: `mpc_aim` predicts the blade with air drag, returns angles, speeds and accelerations, and fires at most once per `fire_gap_time`.
10. Output: `gimbal.send` (`io/gimbal/gimbal.cpp`, not shown) sends control flag, fire flag, and yaw and pitch with velocity and acceleration. Armor plans go out from the planning thread about every 10 ms, rune plans from the main loop.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/README.md) | Dependencies, Intel GPU driver setup, build commands, coordinate frames, watchdog settings and test commands (Chinese) |
| [`src/standard.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/src/standard.cpp) | Best starting point: one program with armor, small rune and big rune modes. Default binary of the start script |
| [`src/sentry.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/src/sentry.cpp) | Sentry main program: main camera plus up to 3 USB cameras that turn the gimbal when the main tracker is lost |
| [`src/sentry_aim.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/src/sentry_aim.cpp) | Sentry with the main camera only, plus live plots of gimbal, plan and distance, and reprojected plates on screen |
| [`configs/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/6f8ae2537d33f495f55135d1cccf90301e774878/configs) | One YAML file per robot (`infantry_4.yaml`, `infantry_5.yaml`, `sentry.yaml`, `uav.yaml`) and per test. Contents not shown |
| [`tasks/auto_aim/armor.hpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_aim/armor.hpp) | Shared types: `Armor`, colors, names, priorities, and the `armor_properties` table that maps model class IDs to plates |
| [`tasks/auto_aim/yolos/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_aim/yolos) | Three OpenVINO detectors: `yolo11.cpp`, `yolov5.cpp`, `yolov8.cpp`. The wrapper is `tasks/auto_aim/yolo.cpp` (not shown) |
| [`tasks/auto_aim/tracker.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_aim/tracker.cpp) | Target tracking, with the filter model in `target.cpp`. Neither is shown. The README describes a new 3-plate outpost model |
| [`tasks/auto_aim/planner/planner.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_aim/planner/planner.cpp) | Trajectory planning and fire decision for armor plates. The solver library is in `tinympc/` |
| [`tasks/auto_aim/aimer.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_aim/aimer.cpp) | Alternative aiming path: iterates flight time up to 10 times and returns angles only, never a fire command. Not called in the shown main programs |
| [`tasks/auto_buff/buff_detector.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_buff/buff_detector.cpp) | Power rune detection, R mark refinement, duplicate removal and slot numbering |
| [`tasks/auto_buff/buff_big_group.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_buff/buff_big_group.cpp) | Big rune: 5-slot blade tracking and blade choice |
| [`tasks/auto_buff/buff_aimer.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/auto_buff/buff_aimer.cpp) | Power rune prediction, trajectory, feed-forward and fire timing |
| [`tasks/omniperception/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/6f8ae2537d33f495f55135d1cccf90301e774878/tasks/omniperception) | USB camera detection and target choice for the sentry. `armor_selector.cpp` filters plates and sets priorities |
| [`calibration/`](https://github.com/CCZU-Climber/Climber_Vision_26/tree/6f8ae2537d33f495f55135d1cccf90301e774878/calibration) | Camera intrinsics, hand-eye calibration, frame capture, serial delay test and video splitting |
| [`tools/air_resist_trajectory.cpp`](https://github.com/CCZU-Climber/Climber_Vision_26/blob/6f8ae2537d33f495f55135d1cccf90301e774878/tools/air_resist_trajectory.cpp) | Trajectory with linear air drag. README says `k=0` gives the vacuum solution (not shown) |

## To run it on your robot

- Camera pose, robot YAML: run `calibration/calibrate_camera.cpp` and `calibrate_handeye.cpp`, then set `R_gimbal2imubody` and `t_camera2gimbal`. Gimbal frame is X forward, Y left, Z up. `scripts/adjust_gimbal_offset.py` is for fine adjustment.
- Serial link, robot YAML and `io/gimbal/gimbal.cpp`: set `com_port` and `baudrate` (115200 or 921600). Your embedded controller must use the same packet format. The programs read mode, quaternion, yaw, pitch, their speeds, muzzle speed and shot count.
- Main camera, robot YAML: `camera_name`, `exposure_ms`, `gain`. The driver in `io/hikrobot/` is for HikRobot cameras (README: MV-CA016-10UC). Another brand needs a new driver behind `io/camera.cpp`.
- Aim tuning, robot YAML: `yaw_offset` and `pitch_offset` (degrees), `air_resistance_k` (0 if missing), `low_speed_delay_time`, `high_speed_delay_time`, `decision_speed`, `fire_thresh`. Power rune: `predict_time`, `fire_gap_time`, `buff_pitch_weight`.
- Gimbal limits, robot YAML: `max_yaw_acc`, `max_pitch_acc`, `Q_yaw`, `R_yaw`, `Q_pitch`, `R_pitch` set up the two solvers in `planner.cpp`. Match them to what your gimbal can do.
- Models, robot YAML: `yolo11_model_path`, `yolov5_model_path`, `yolov8_model_path`, `classify_model` and `device`. If you retrain YOLO11, keep the class order of `armor_properties` in `tasks/auto_aim/armor.hpp`.
- Target choice for the sentry programs, robot YAML: `enemy_color` and `mode` (1 or 2) for `ArmorSelector`. The two priority tables are fixed in `tasks/omniperception/armor_selector.hpp`. `src/standard.cpp` does not use this class.
- Sentry USB cameras: list them under `camera_name_map` with an optional `flip`, and bind names to USB ports with `scripts/perception_camera_manager.py`. `src/sentry.cpp` uses only the first 3.

## Worth reusing

- `Planner` in `tasks/auto_aim/planner/`: smooth yaw and pitch plans with acceleration limits. Needs Eigen, the bundled TinyMPC, `Target` and `AirResistTrajectory`.
- `tools/air_resist_trajectory.cpp`: takes speed, distance, height and drag factor, and gives pitch and flight time. Used by both aimers and the planner.
- `BigTargetGroup` and `BigTargetSelector` in `tasks/auto_buff/buff_big_group.cpp`: blade identity and choice. Need `BigTarget`, `PowerRune` and `Aimer::preview`.
- `YOLO11` in `tasks/auto_aim/yolos/yolo11.cpp`: OpenVINO inference with built-in preprocessing and corner sorting. Needs OpenCV, yaml-cpp and a 38-class, 4-keypoint model.
- `scripts/auto_start.sh` (not shown, described in the README): watchdog with restart delay, quick-failure back-off and device wait. Set your own binary, config path and `DEVICES`.
- Rune training code is in a separate repository, `Misaka21/ultralytics-climber`: 2 classes, 9 keypoints, five backbone configurations (linked in the README).

## Watch out

- YOLO11 drops all hero plates: `armor_properties` lists number 1 only as `small`, and `check_type` rejects small number 1. `check_type` also rejects big base plates in all three detectors.
- `ArmorSelector::armor_filter` always removes number 5 plates. `src/sentry.cpp` passes an empty list to `set_invincible_enemy_ids`, so the invincible filter does nothing there.
- The watchdog default `RUN_TIMEOUT_SEC` is 60, described in the README as a limit on a single run. Check in `scripts/auto_start.sh` that it does not kill a healthy program mid-match, or set it to 0.
- Out-of-range muzzle speed is silently replaced: 22 m/s in `planner.cpp` (outside 10 to 25), 23 in `auto_aim/aimer.cpp` (below 14), 24 in `buff_aimer.cpp` (outside 10 to 28).
- Fire decisions in the shown code do not check barrel heat, so the embedded controller must limit it. `src/sentry.cpp` also never reads `gimbal.mode()`: it sends control whenever it has a target.
- Despite its name, `mpc_aim` in `buff_aimer.cpp` uses finite differences, not MPC. Its velocity and acceleration limits are commented out, and it divides by `predict_time`, so 0 is not a safe value.
- `src/standard.cpp` calls `cv::imshow` and `recorder.record` in every loop. It needs a display, and you should watch disk use. In `handle_lose` of `buff_detector.cpp`, `LOSE` is always overwritten by `TEM_LOSE`.
- The README names `configs/leg_aim.yaml` and `patterns/`, but neither is in the file list, which may leave out binary files. Check that each model `.xml` in `assets/` has its `.bin` weights. `exposure_ms: 4000` looks like microseconds.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
