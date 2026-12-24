# Code tour: Dust Infantry Vision: C++17 auto-aim with EKF tracking and TinyMPC (Dust, HNUST, 2026)

<!-- source: https://github.com/HNUST-Dust/Dust_infantry_vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 infantry auto-aim from Dust (HNUST) with async armor plate detection, an 11-state EKF, a 500 Hz TinyMPC gimbal planner, and serial or EtherCAT output. -->

Auto-aim program for an infantry onboard computer: finds armor plates in camera frames, tracks the enemy robot with an 11-state EKF, plans yaw and pitch, and sends commands to the gimbal. Runs as one multi-threaded process with a systemd unit. It looks complete, with tests, calibration tools and an optional simulator link.

[Repository](https://github.com/HNUST-Dust/Dust_infantry_vision) · Dust (Hunan University of Science and Technology) · 2026 · license: not stated · commit `45be64c` of 2026-12-24 · [README notes](../repos/hnust-dust-dust-infantry-vision.md)

## How it runs

1. Start: `src/infantry.cpp` takes a config path and calls `run()` in `src/auto_aim_runtime.cpp`. `load_application_config()` in `src/app_config.cpp` parses the whole YAML first; a missing key or bad value ends the program with exit code 2.
2. Capture: per the README, `capture_thread` in `src/auto_aim_runtime.cpp` takes a frame, gets the gimbal attitude at the image time from `Gimbal::orientation_at()`, and submits both to the detector. This part of the file was cut from the source I read.
3. ROI: `Tracker::focus_rois()` in `tasks/auto_aim/tracking/tracker.cpp` projects the predicted plates into the image. `make_focus_rois()` in `detection/dynamic_roi.cpp` builds the crop and widens it to the full frame as the target stays unseen.
4. Detection: `MultiThreadDetector` in `tasks/auto_aim/detection/mt_detector.cpp` runs async inference and returns results in frame order (README). `Detector::detect(Armor &, ...)` in `detector.cpp` can refine the four corners from the light bars.
5. Tracking: the main thread calls `Tracker::track()` in `tasks/auto_aim/tracking/tracker.cpp`. It drops plates of the wrong color and matches the rest to predicted plates in image space. States: `lost`, `detecting`, `tracking`, `temp_lost`, `switching`.
6. Pose and update: for each matched plate the tracker calls `Solver::solve()` in `geometry/solver.cpp`: `solvePnP` (IPPE), then a 140-step, 1 degree yaw search. `Target::update()` then corrects the EKF with corner pixels, or with the pose if that fails.
7. Planning: `plan_thread` runs every 2 ms. `Planner::plan_at()` in `tasks/auto_aim/planner/planner.cpp` picks a plate, solves flight time, builds a reference of 60 steps of 10 ms, solves yaw and pitch with `MpcAxis`, and decides `fire`.
8. Sending: `send_thread` runs every 2 ms in `src/auto_aim_runtime.cpp`. It recomputes relative angles with `Plan::relative_to()`, checks plan, feedback and observation age, then sends through `io/gimbal/gimbal.cpp` or `io/talos/talos.cpp`.
9. Telemetry: per the README, `telemetry_thread` publishes at 50 Hz to a UDP plotter at 127.0.0.1:9870 and optionally to Foxglove. The code is in `src/diagnostics/telemetry.cpp` and `visualization/foxglove_vision.cpp`.
10. Exit: `run()` stops the camera, drains the detector using the attitude stored in each frame, joins the threads, and sends a final command with control and fire off unless `disable_send` is set.

## Read in this order

| File | What is there |
|---|---|
| [`readme.md`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/readme.md) | Thread diagram, module table and project layout, in Chinese |
| [`docs/architecture.md`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/docs/architecture.md) | Build targets, telemetry fields, MPC modes and fire tolerance details (listed by the README, not read here) |
| [`configs/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/45be64c63eed2e75a4594402f913d785715ed213/configs) | YAML per robot: `standard3.yaml`, `sentry.yaml`, `heavy_robot.yaml`, `simulator.yaml`, plus `calibration.yaml` |
| [`src/app_config.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/src/app_config.cpp) | Loads the YAML into typed config structs, with default timeouts in `app_config.hpp` |
| [`src/auto_aim_runtime.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/src/auto_aim_runtime.cpp) | `run()`: builds every module, owns the threads, send checks and shutdown order |
| [`tasks/auto_aim/model/armor.hpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/tasks/auto_aim/model/armor.hpp) | `Armor`, `Lightbar`, and the enums for color, plate size and robot number |
| [`tasks/auto_aim/detection/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/45be64c63eed2e75a4594402f913d785715ed213/tasks/auto_aim/detection) | Neural and classic detectors, number classifier, async scheduling, dynamic ROI |
| [`tasks/auto_aim/geometry/solver.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/tasks/auto_aim/geometry/solver.cpp) | Camera, gimbal and world transforms, PnP, yaw search, measurement covariance |
| [`tasks/auto_aim/tracking/target.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/tasks/auto_aim/tracking/target.cpp) | The 11-state EKF: motion model, noise values, outpost special cases |
| [`tasks/auto_aim/tracking/tracker.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/tasks/auto_aim/tracking/tracker.cpp) | State machine, plate matching and ROI prediction |
| [`tasks/auto_aim/planner/planner.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/tasks/auto_aim/planner/planner.cpp) | Plate choice, trajectory reference, fire decision |
| [`tasks/auto_aim/planner/mpc_axis.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/tasks/auto_aim/planner/mpc_axis.cpp) | One-axis TinyMPC wrapper with cost scaling and solution checks; the solver is in `tinympc/` |
| io/gimbal/ and io/ethercat/ | Serial link and EtherCAT shared-memory link to the embedded controller |
| [`io/camera.cpp`](https://github.com/HNUST-Dust/Dust_infantry_vision/blob/45be64c63eed2e75a4594402f913d785715ed213/io/camera.cpp) | Camera factory for Hikrobot and MindVision; the drivers are in `io/hikrobot/` and `io/mindvision/` |
| [`calibration/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/45be64c63eed2e75a4594402f913d785715ed213/calibration) | Image capture, camera intrinsics and hand-eye calibration programs |
| [`tests/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/45be64c63eed2e75a4594402f913d785715ed213/tests) | Automated tests for detection, gimbal protocol and planner, and hardware checks in `tests/manual/` |

## To run it on your robot

- Camera calibration: set `camera_matrix`, `distort_coeffs`, `R_camera2gimbal` and `t_camera2gimbal` (meters) in your YAML in `configs/`. `SolverConfig::parse()` in `solver.cpp` reads them. The programs in `calibration/` cover both calibrations.
- IMU axes: keep `R_gimbal2imubody` at identity unless you also remap the joint rates. If it changes the attitude matrix by 1e-6 or more, `plan_thread` logs an error and disables control.
- Gimbal link: match your firmware to `io/gimbal/` (the README gives a 44-byte serial upload frame with header `SP` and CRC16) or to the EtherCAT shared-memory protocol v3 in `io/ethercat/`. Choose `gimbal_frame`: `zxy_neg_y` or `zyx_neg_x`.
- Firmware meaning: `Plan::mode()` gives 0 for no control, 1 for control, 2 for control with fire permission. Feedback needs attitude, angles, measured rates (no fire without them), muzzle speed and enemy color (1 red, 2 blue, else the YAML color).
- Planner: pick `mpc_mode` (`measured_state`, or `reference_smoothing`, which sends no feedforward). Set `max_yaw_acc`, `max_pitch_acc` (rad/s^2) and, per axis, either `Q_*` and `R_*` or `mpc_cost_*`. `mpc_axis.cpp` rejects both forms on one axis.
- Aim and fire tuning in YAML: `yaw_offset`, `pitch_offset`, `comming_angle` (spelled this way), `leaving_angle` and the tolerances in degrees, `launch_delay_time` in seconds, `judge_distance` in meters, plus `decision_speed` and `auto_fire`.
- Camera resolution: `tracker.cpp` sorts plates by distance to a fixed center of 1440/2, 1080/2 pixels. Change it in both `track()` functions if your image size differs.
- Models: set `classify_model` and the detector model path in YAML. If you train another network, check that its class order matches the `Armor` constructors and `armor_properties` in `tasks/auto_aim/model/`.

## Worth reusing

- `tasks/auto_aim/planner/mpc_axis.cpp` with `tinympc/`: one-axis MPC with acceleration limits and a check of every solution. Needs Eigen; config parsing needs `tools/runtime/yaml_config.hpp`.
- `tasks/auto_aim/detection/dynamic_roi.cpp`: a small function that turns projected points into a network crop and a light bar crop. Needs only OpenCV core.
- `Solver::ypda_measurement_covariance()` in `solver.cpp`: turns pixel noise into a 4x4 measurement covariance for an EKF. Needs Eigen, OpenCV and the `Armor` pose fields.
- `tools/runtime/yaml_config.hpp`: YAML reader whose errors name the file and field, and which finds model files next to the config. Needs yaml-cpp and `tools/runtime/yaml.hpp`.
- `tools/estimation/quaternion_buffer.hpp`: gimbal attitude history with interpolation by time, as described in the README. It has its own test in `tests/tools/`.
- `tools/concurrency/ordered_delivery.hpp`: returns async results in submit order, as described in the README. It has its own test in `tests/tools/`.

## Watch out

- No license is stated, so ask the team before you copy code. The repository also carries third-party parts: Hikrobot and MindVision SDK headers, the `serial` library and TinyMPC.
- The README names `assets/tiny_resnet.onnx`, but it is not in the file list I was given. `assets/yolov5.xml` is listed without a matching weights file. Check for both before you run the program.
- The full-frame `Detector::detect()` in `detector.cpp` always calls `cv::imshow("binary_img")`, even with `debug` off, so it can fail on a computer with no display. The corner refinement overload does not.
- A plan expires after 10 ms, not the 20 ms of `plan_timeout_ms`: the sender also checks `valid_at`, which is one 0.01 s step after planning. By default fire stops 30 ms and control 80 ms after the last real detection.
- `mpc_primal_tolerance` and `mpc_dual_tolerance` are copied into the replay config, but `MpcConfig::parse()` never reads them. Both stay at 1e-3 whatever the YAML says.
- The outpost is hard-coded in `target.cpp`: spin forced to 2.51 rad/s once converged and above 2 rad/s, plate height step 102 mm. One comment calls id 2 the highest plate, but the code makes id 1 the highest.
- Plate size for number 1 is inconsistent: `armor_properties` in `armor.hpp` lists it as small, while the YOLOv5 constructors and `check_type()` treat it as big. A wrong size gives a wrong PnP distance.
- `Tracker::track()` ignores its `use_enemy_color` argument and the main version always filters by color. `tasks/omniperception/` and the USB camera are not connected to the main program, according to the README.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
