# Code tour: SHtech_auto_aim: RM2026 auto-aim for the AX650 board, ShanghaiTech University

<!-- source: https://github.com/Astra-Whale/SHtech_auto_aim -->
<!-- section: vision/auto-aim -->
<!-- about: ShanghaiTech's RM2026 C++ auto-aim for the AX650 board: plate detection, corner refinement, PnP, multi-robot tracking, gimbal planning and 200 Hz serial output. -->

C++ auto-aim program for an AX650 onboard computer. It reads a Hikvision camera or a video file, finds armor plates, tracks up to 3 robots and sends timed gimbal and fire commands over serial. The AX650 path is the maintained one; the TensorRT and MIGraphX backends are little tested. The README lists known unfixed bugs.

[Repository](https://github.com/Astra-Whale/SHtech_auto_aim) · Magician (ShanghaiTech University) · 2026 · license: MIT (code only; models and video excluded) · commit `e0914de` of 2026-09-07 · [README notes](../repos/astra-whale-shtech-auto-aim.md)

## How it runs

1. `main.cpp`: `init()` reads `launch.cfg`, loads the camera file into `CoordTransformer`, picks `UartDriver` or `MockDriver` from `port`, and registers all submodules. `main()` starts 4 threads: three `PipelineTask` stages and `TimedSerial`.
2. `main.cpp`: 4 `ThreadDataPack` objects circulate. `cap2det` is a zero-buffer handshake, `det2pre` holds 2 packs, and `pre2cap` returns used packs to stage 0.
3. Stage 0 (`entrystage/`, `sensor/`, `detect/preprocess_submodule.cpp`): stamps the frame, reads the image plus gimbal attitude and robot status through message bridges, then resizes the image for the model.
4. Stage 1 (`detect/detect_submodule.cpp`): runs the backend chosen at compile time. `detect/AXCL/AXCL.cpp` takes 640x512 RGB, keeps boxes with confidence of at least 0.1, and drops any box that overlaps a stronger one.
5. Stage 2 (`detect/corner_refine_submodule.cpp`, `detect/armor_corner_optimizer.cpp`): thresholds a small area around each light bar, fits a line and replaces the model corners. Boxes are marked `TRADITIONAL` if this works, else `NEURAL_NETWORK`.
6. Stage 2 (`predict/MultiPolicyPredictor_submodule.cpp`): keeps enemy-color plates, runs PnP, rejects plates beyond 4.5 m, and assigns robots to 3 `Tracker` objects by distance and closeness to the image center.
7. Stage 2 (`predict/Tracker.cpp`): runs linear Kalman filters for one plate and an 11-state iterated Kalman filter for the whole robot. Limits of 0.7 and 2.7 rad/s on target spin select plate model, mixed or whole-robot model.
8. Stage 2 (`planner/planner_submodule.cpp`, `planner/Planner.cpp`; source not reviewed here): per the README, computes trajectory compensation, gimbal targets and a time series of commands. A TinyMPC solver is in `planner/tinympc/`.
9. `timedserial/timed_serial.cpp`: every 5 ms it interpolates between entries of the 10-step command array, adds the attitude of the planned frame, and calls `transmit_cmd()` with angles, speeds, accelerations, distance, fire flag and target ID.
10. `main.cpp`: on SIGINT or SIGTERM all tasks are told to stop. If a thread does not join within 3 s, the program names it and calls `_Exit(1)`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/README.md) | Build steps, config fields, class and color IDs, serial field order, and a table of known unfixed bugs |
| [`launch.cfg`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/launch.cfg) | Run-time settings: `source`, `port`, `model`, `camera_para`, `planner_para`, `flip`, and log, display and tuning switches |
| [`main.cpp`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/main.cpp) | Object creation, thread layout, skip rules between submodules, shutdown |
| [`common/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/e0914de82e510a18916fe198e3f846d3c9ba1b5c/common) | `pipeline.hpp` (tasks and queues), `datatype.hpp` (shared data types), `message_bridge.hpp`, config parser, log, timer |
| [`sensor/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/e0914de82e510a18916fe198e3f846d3c9ba1b5c/sensor) | Hikvision camera and video file input; also fetches attitude and robot status for each frame |
| [`detect/detect_submodule.cpp`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/detect/detect_submodule.cpp) | Backend selection and mapping of boxes back to source image pixels |
| [`detect/AXCL/AXCL.cpp`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/detect/AXCL/AXCL.cpp) | AX650 inference: memory set-up, model run, output decoding, overlap removal |
| [`detect/armor_corner_optimizer.cpp`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/detect/armor_corner_optimizer.cpp) | Light bar search and corner refinement with OpenCV; defaults are in the matching `.hpp` |
| [`mathutils/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/e0914de82e510a18916fe198e3f846d3c9ba1b5c/mathutils) | `CoordTransformer` (PnP and frames), `Kalman.hpp`, `ExtendedKalman.hpp`, `IESEKF.hpp`, `IESEKF_Double_Armor.hpp` |
| [`predict/MultiPolicyPredictor_submodule.cpp`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/predict/MultiPolicyPredictor_submodule.cpp) | Auto-aim mode switch, plate filtering, target selection, assignment to 3 trackers |
| [`predict/Tracker.cpp`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/predict/Tracker.cpp) | Tracking states, model selection, plate matching, outpost rules; thresholds and noise values are in `Tracker.hpp` |
| [`planner/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/e0914de82e510a18916fe198e3f846d3c9ba1b5c/planner) | `Planner.cpp` and `planner_submodule.cpp` for aiming and fire decisions; `tinympc/` is the TinyMPC solver code |
| [`timedserial/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/e0914de82e510a18916fe198e3f846d3c9ba1b5c/timedserial) | Fixed-rate sender, `SerialInterface`, and `UartIMU/` with the packet format, real driver and mock driver |
| [`asset/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/e0914de82e510a18916fe198e3f846d3c9ba1b5c/asset) | `camParam/` camera files, `plannerParam/` files per robot, `models/` network files |
| [`tools/`](https://github.com/Astra-Whale/SHtech_auto_aim/tree/e0914de82e510a18916fe198e3f846d3c9ba1b5c/tools) | Python scripts named for hand-eye calibration, data plots, pipeline timing and predictor simulation |
| [`install_service.py`](https://github.com/Astra-Whale/SHtech_auto_aim/blob/e0914de82e510a18916fe198e3f846d3c9ba1b5c/install_service.py) | Creates the systemd service and the `autoaim-*` shell commands |

## To run it on your robot

- `launch.cfg`: set `port` to your serial device, `source` to `0` for the camera, `flip` for camera mounting, and point `model`, `camera_para` and `planner_para` at your files.
- `asset/camParam/*.yml`: calibrate `K`, `D`, `R_c2i` and `T_c2i` (camera to IMU) per camera and lens. Five of six files checked use an identity rotation, so measure yours. `cam_param_hero.yml` has `Rcb` and `Tcb` instead of the `_c2i` keys.
- `asset/plannerParam/*.yml`: measure `latency` and `single_shoot_latency` in ms. Team values are 2 and 115 for infantry 4, 5 and 90 for sentry, 150 and 230 for hero. Also tune `pitch_comp` and `yaw_comp`.
- `timedserial/UartIMU/packet.hpp` and `uart_driver.cpp`: match your embedded controller protocol, or write a new `SerialInterface` class. Per the README, yaw and pitch are in degrees, but speeds and accelerations are in rad/s and rad/s^2.
- `detect/corner_refine_submodule.hpp`: retune `bin_threshold_for_blue` (70) and `bin_threshold_for_red` (60) for your exposure. Set `corner_refine_adjust_threshold` in `launch.cfg` to get a slider.
- `predict/MultiPolicyPredictor_submodule.hpp`: set `cx`, `cy`, `max_distance_accept` (4.5 m) and `max_height_accept` (1.5 m) for your camera and role.
- `CMakeLists.txt`: choose `INFERENCE_BACKEND` as `AXCL`, `TRT` or `ONNX`. Each needs its own model, output layout and class table. Camera builds need `MVS_PATH`. The AX650 setup script (separate repository) targets the team's own board image.
- `predict/Tracker.hpp`: retune noise values and `temp_lost_counter_threshold` (30 updates) if your frame rate differs. The code marks some counts as set for the AX650.

## Worth reusing

- `detect/armor_corner_optimizer.*`: refines four rough plate corners. Needs OpenCV and `common.hpp`. Pass left-top, left-bottom, right-bottom, right-top; the header comment gives a different order.
- `mathutils/Kalman.hpp`, `ExtendedKalman.hpp` and `IESEKF.hpp`: header-only filter templates with your own model functions passed in. Need only Eigen.
- `predict/Tracker.*`: whole-robot tracker with plate matching and model switching. Needs Eigen, OpenCV, `Kalman.hpp`, `IESEKF_Double_Armor.hpp`, `math_tools.hpp` and the `Target` type.
- `timedserial/timed_serial.*`: sends an interpolated command plan at 200 Hz whatever the vision frame rate. Needs the `common/` task and bridge classes.
- `timedserial/serial_interface.hpp` with `UartIMU/mock_driver.hpp`: replaces the serial link with fixed start data, for runs without a robot. Needs the types in `common/`.
- `detect/AXCL/AXCL.*`: working example of loading and running an `.axmodel` file. Needs the AXCL SDK headers and OpenCV; decoding is fixed to 6720 rows of 21 values.

## Watch out

- Muzzle speed is not live. The README and code comments say `UartDriver` replaces the received value with a fixed 24.5 m/s, and the planner uses that. `MockDriver` uses 28.0 m/s.
- The README says `armor_jump_interval` in `planner/Planner.hpp` is an `int` set to `0.1f`, so it is 0. The fire block after a plate change therefore has no real time window.
- Outpost handling is inconsistent. `Tracker::track()` tests `tag_id == 8` after prediction but `tag_id == 0` after the update. The AXCL and TensorRT decoders only output class IDs 0 to 7, so 8 never occurs there.
- If AXCL set-up or one inference call fails, the program keeps running with no detections and never restarts the engine. `main()` also returns 0 when `init()` fails, so a service manager sees success.
- `TimedSerial` stops sending when the 10-step plan runs out and sends no stop or cease-fire command. The embedded controller needs its own timeout.
- New tracks start only from boxes marked `TRADITIONAL`, so bad thresholds or exposure stop tracking from starting. The predictor uses (640, 360) as image center, but the corner code defaults list 1280x1024 images.
- `handle_status_update()` copies enemy color only if the message speed equals `INF_BALL_SPEED`; otherwise it copies only speed and mode. Check enemy color in mock runs, since `MockDriver` sends one message at 28.0 m/s.
- MIT covers the team's code only; see `NOTICE` for models, video and SDKs. The README names two `.onnx` models, but the file tree lists only `SKD250526.axmodel`. The service script needs the code in `/root/auto-aim`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
