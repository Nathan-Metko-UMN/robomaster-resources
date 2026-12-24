# Code tour: Ember (Sc_vision): auto-aim and power rune code without ROS, PHOENIX, season 2026

<!-- source: https://github.com/HDU-PHOENIX/Sc_vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim and power rune program for infantry with OpenVINO detection, IMM spin tracking, a spin-rate state machine and a TinyMPC gimbal planner. -->

C++ program for the onboard computer. It finds armor plates or the power rune in camera images with OpenVINO, tracks them, and sends gimbal angles and a fire flag to the embedded controller. The infantry main loop is complete, but the quick start is unfinished and the README lists planned rework of aiming and fire control.

[Repository](https://github.com/HDU-PHOENIX/Sc_vision) · PHOENIX (Hangzhou Dianzi University) · 2026 · license: MIT · commit `e0e7c00` of 2026-09-17 · [README notes](../repos/hdu-phoenix-sc-vision.md)

## How it runs

1. Start: `src/standard.cpp` reads one YAML path, then builds `io::CBoard`, `io::Camera`, the detector, solver, tracker, planner, aimer and the `auto_buff` objects. Everything runs in one loop.
2. Input: each loop in `src/standard.cpp` calls `camera.read(img, t)`, takes the IMU quaternion with `cboard.imu_at(t - 1ms)`, reads `cboard.mode`, records the frame, and calls `solver.set_R_gimbal2world(q)`.
3. Mode switch in `src/standard.cpp`: `small_buff` and `big_buff` go to the power rune branch, `auto_aim` and `outpost` go to the armor branch, and any other mode sends an all-zero command.
4. Detection: `tasks/auto_aim/yolos/yolov5.cpp` or `yolo11.cpp` scales the image to 640x640, runs OpenVINO, applies NMS (score 0.7, overlap 0.3), and returns `Armor` objects with four corner points.
5. Tracking: `tracker.track(armors, t)` in `tasks/auto_aim/tracker.cpp` returns `Target` objects. Their 11 states are x, vx, y, vy, z, vz, angle, spin rate, r, l, h. The tracker, `target.cpp` and `imm.cpp` were not shown.
6. Aiming: `tasks/auto_aim/aimer.cpp` predicts the target forward, repeats the flight time calculation up to 10 times (0.001 s tolerance), and picks a plate using the state machine in `auto_aim_fsm.hpp`.
7. Planning: `tasks/auto_aim/planner/planner.cpp` builds a 1 s reference (100 steps of 0.01 s) and solves yaw and pitch with TinyMPC. In `src/standard.cpp` its yaw, pitch and velocities replace the aimer result.
8. Power rune: `buff_detector.cpp` finds one fan blade and the R center, `buff_solver.cpp` runs PnP, `SmallTarget` or `BigTarget` (`buff_target.cpp`, not shown) predicts rotation, and `buff_aimer.cpp` makes the command.
9. Output: `src/standard.cpp` sets `command.shoot`, sends plot data through `tools::Plotter`, and calls `cboard.send(command)`. At exit it logs the detection rate.
10. Other route: `src/auto_aim_debug_mpc.cpp` uses `io::Gimbal` instead of `io::CBoard`. A second thread plans about every 10 ms and sends angle, velocity, acceleration and `plan.fire`.

## Read in this order

| File | What is there |
|---|---|
| [`src/standard.cpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/src/standard.cpp) | Infantry main program. Read this first: it shows the full order of calls and the mode switch. |
| [`configs/standard.yaml`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/configs/standard.yaml) | Settings for one robot. Other files in `configs/` cover sentry, drone, demo, camera and calibration. |
| [`tasks/auto_aim/armor.hpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_aim/armor.hpp) | `Armor`, `Lightbar`, name, color and type enums, and the table from YOLO class ID to plate. |
| [`tasks/auto_aim/yolos/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_aim/yolos) | `YOLOV5`, `YOLOV8` and `YOLO11` detectors, plus `InferRequestPool`. `yolov5.cpp` also has a dynamic region of interest. |
| [`tasks/auto_aim/solver.cpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_aim/solver.cpp) | Pose solving and reprojection of armor plates (not shown). |
| tasks/auto_aim/tracker.cpp, target.cpp, imm.cpp | Target tracking, the motion model and the IMM spin model (not shown). `imm.md` sits in the repository root. |
| [`tasks/auto_aim/auto_aim_fsm.hpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_aim/auto_aim_fsm.hpp) | Four aiming states chosen by spin rate: single armor, whole car armor, pair, center. |
| [`tasks/auto_aim/aimer.cpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_aim/aimer.cpp) | Delay compensation, flight time iteration and plate choice in `choose_aim_point`. |
| [`tasks/auto_aim/planner/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_aim/planner) | `Planner` and a copy of the TinyMPC solver in `tinympc/`. |
| [`tasks/auto_aim/shooter.cpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_aim/shooter.cpp) | Separate fire decision (not shown). Used by `src/sentry.cpp` and `CommandGener`, not by `src/standard.cpp`. |
| [`tasks/auto_buff/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tasks/auto_buff) | Power rune detector, PnP solver, targets and aimer. |
| [`io/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/e0e7c00e1a97ccf6a17df89d782b05e26711890d/io) | Cameras (HikRobot, MindVision, USB), `CBoard`, `Gimbal`, DM IMU, serial, ROS 2 and simulator interfaces. |
| [`src/sentry.cpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/src/sentry.cpp) | Sentry main program: adds two USB cameras, `omniperception::Decider` and ROS 2 messages. |
| [`src/auto_aim_debug_mpc.cpp`](https://github.com/HDU-PHOENIX/Sc_vision/blob/e0e7c00e1a97ccf6a17df89d782b05e26711890d/src/auto_aim_debug_mpc.cpp) | Debug program with a separate planning thread, live reprojection window and plot data. |
| [`calibration/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/e0e7c00e1a97ccf6a17df89d782b05e26711890d/calibration) | Image capture, camera calibration and two hand-eye calibration programs. |
| [`tests/`](https://github.com/HDU-PHOENIX/Sc_vision/tree/e0e7c00e1a97ccf6a17df89d782b05e26711890d/tests) | Programs for single parts: camera, detector on video, `CBoard`, gimbal response, planner, firing. |

## To run it on your robot

- Camera and frames: recalibrate, then set `camera_matrix`, `distort_coeffs`, `R_camera2gimbal`, `t_camera2gimbal` and `R_gimbal2imubody` in your YAML file. `buff_solver.cpp` reads these keys; the programs are in `calibration/`.
- Aim values in the YAML: `yaw_offset`, `pitch_offset` (degrees); `high_speed_delay_time`, `low_speed_delay_time`, optional `outpost_delay_time` (seconds); `decision_speed` (rad/s). `buff_aimer.cpp` also needs `predict_time`, `fire_gap_time` (seconds).
- Gimbal limits and weights in the YAML: `max_yaw_acc`, `max_pitch_acc`, `Q_yaw`, `R_yaw`, `Q_pitch`, `R_pitch`, `fire_thresh`. The step `DT` (0.01 s) and `HORIZON` (100) are constants in `planner/planner.hpp`.
- Link to the embedded controller: match your firmware to `io/cboard.cpp` or `io/gimbal/gimbal.cpp`. These are two separate interfaces and each main program uses one. Neither file was shown; start with `comm.md`.
- Detector in the YAML: `yolo_name`, the model path such as `yolo11_model_path`, `device`, `min_confidence`, `threshold`, `use_roi` and `roi`. Models must take 640x640 input and match the output layout in `yolos/`.
- Spin thresholds: `auto_aim_fsm` in the YAML. Defaults in `auto_aim_fsm.hpp` step up at 2.5, 5.5 and 8.0 rad/s, step down at 1.8, 4.5 and 6.5 rad/s, and need more than 8 updates in a row.
- Muzzle speed fallbacks are hard-coded: `aimer.cpp` raises anything below 20 m/s to 20; `planner.cpp` uses 22.5 outside 10 to 25; below 10, `buff_aimer.cpp` uses 22.5 in `aim` and 24 in `mpc_aim`.
- Sentry only: `src/sentry.cpp` hard-codes USB cameras `video0` and `video2` and needs ROS 2. The README says to use the branch made for each robot type.

## Worth reusing

- `tasks/auto_aim/auto_aim_fsm.hpp`: spin-rate state machine with hysteresis in one header. Needs only yaml-cpp.
- `tasks/auto_aim/planner/`: yaw and pitch planner with acceleration limits. Needs Eigen, the bundled `tinympc/`, `Target`, `tools::Trajectory` and the YAML tools.
- `tasks/auto_aim/yolos/infer_request_pool.hpp` and `.cpp`: pool of OpenVINO inference requests that are returned automatically. Needs only OpenVINO.
- `Aimer::aim` in `aimer.cpp`: flight time iteration against a moving target. Needs `Target`, `tools::Trajectory` and the YAML keys.
- `tasks/auto_buff/buff_predict.hpp`: small and big power rune rotation filters. Needs OpenCV, Eigen, `tools::ExtendedKalmanFilter` and `tools::Plotter`.
- `YOLOV5::detect` in `yolov5.cpp`: crop that shrinks to the fixed `roi` over 30 tracked frames and resets after more than 3 lost frames (defaults). Does not follow the target. Needs OpenCV and OpenVINO.

## Watch out

- `src/standard.cpp` defaults to `configs/standard3.yaml`, which is not in the file tree. Pass `configs/standard.yaml` or your own file.
- Fire control in `src/standard.cpp` is loose: `Shooter` is built but never called and `plan.fire` is ignored. It fires when the aim point is valid and commanded yaw moved under 2 degrees, without checking the real gimbal angle.
- In `src/standard.cpp` the planner overwrites the yaw and pitch chosen by the state machine. The planner also uses the EKF spin rate `ekf_x()[7]`, not the IMM rate `imm_w()` used by `Aimer`.
- With `YOLO11`, hero plates are always dropped: `armor_properties` lists `one` only as small, and `check_type` rejects small `one`. With `YOLOV5`, the base is always typed small and is dropped the same way.
- `Planner::plan(std::optional<Target>)` adds the delay time, then calls the other overload, which adds it again. The plain `Target` overload used in `src/standard.cpp` does not add the time since the image was taken.
- `buff_aimer.cpp` can set the fire flag while `control` is false, if solving fails after a good frame. It also compares `yaw` and `pitch` before they have values. Velocity and acceleration clamps in `mpc_aim` are commented out.
- `MultiThreadDetector::push` in `mt_detector.cpp` starts async inference on a local image buffer that is freed when the function returns. Keep that buffer alive before you rely on this path.
- `Quickstart.md` is unfinished, and the README lists rune model retraining as a to-do. The tree has model `.xml` files but no `.bin` weights and no ONNX file for `classify_model`; check your clone.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
