# Code tour: Transistor RM2027 infantry auto-aim: YOLO, EKF prediction and yaw torque MPC in C++17

<!-- source: https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 infantry auto-aim without ROS 2: YOLO on OpenVINO, PnP with yaw refinement, EKF for spinning targets, drag-based aiming and optional yaw torque MPC. -->

Infantry auto-aim program for an Ubuntu 22.04 x86_64 onboard computer, C++17 without ROS 2. It finds armor plates in camera frames, predicts spinning targets, and sends gimbal and fire commands to the embedded controller. It has a video replay mode. Core stages are in place, but some constants are still marked as needing correction or robot tests.

[Repository](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws) · 2027 · license: not stated · commit `6138a57` of 2026-08-26 · [README notes](../repos/zsj2007-transistor-rm2027-algorithm-visual-ws.md)

## How it runs

1. Start: `users/infantry.cpp` is the robot program and `users/infantry_debug.cpp` adds timing reports. Both take a YAML path such as `configs/infantry.yaml`. Their source was not visible for this tour; the order below follows the README and the visible stages.
2. Input: `io/camera.cpp` (Hikrobot GigE camera) or `io/other_input/VideoInput.cpp` publishes each frame to a global `FramePacket` with image, `timestamp_s` and `frame_id`. Replay therefore keeps the source frame timing.
3. Stage 1, detection: `RP24YOLOWrapper::submitFrame()` in `RP24_YOLO/RP24_YOLO_Wrapper.cpp` queues one task per frame: resize, infer, postprocess into light bars. The result queue holds 8 frames and drops the oldest.
4. Decoding: `OpenvinoInfer::infer()` in `RP24_YOLO/OpenvinoInfer.cpp` picks the FasterNet or old 0526 decoder from the output shape and filters by enemy color. Confidence threshold is 0.65, NMS 0.45. `classifyAndTrack()` then feeds `ArmorTracker`.
5. Stage 2, 3D solve: `ArmorSolver::solveArmor()` in `3d_processing/ArmorSolver.cpp` runs `solvePnP` (IPPE) on 4 light bar end points in mm. `BaSolver::solveBa()` refines armor yaw with g2o. `RestFrame.cpp` converts camera to world coordinates.
6. Stage 3, prediction: `PredictorMain::step` gets `source_timestamp_s` and works with `TargetManager`. `EKF/SuperPowerPredictor.cpp` converts mm to m and drives a tracker around the 11-state EKF in `EKF/SuperPowerTarget.cpp`.
7. Stage 3, aiming: `SuperPowerPredictor::predict()` extrapolates center and armor plates at constant speed and spin rate. `3d_processing/BallisticSolver.cpp` searches for the pitch angle by simulating the trajectory with air drag.
8. Output: `io/gimbal_io.cpp` sends the command. The default channel is plain serial. `command_channel: torque` uses `TorqueController/` instead and needs Ceres installed.
9. Torque channel: `McuMpcController::loop()` in `mpc/mcu_mpc_controller.cpp` runs every 10 ms, solves yaw torque through `YawMpcController` and `MPCController` (Ceres), and sends yaw angle, speed, torque, pitch and fire with `sendToMcu()`.
10. Stage 4, debug: `io/shm/VisualizerShm.cpp` handles the shared memory (default key `0x0251`) that carries debug frames. The separate program `users/visualizer.cpp` reads it and draws the windows.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/blob/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/README.md) | Chinese guide: dependencies, build, run commands, visualizer options and CPU pinning |
| [`configs/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/configs) | `infantry.yaml` for the robot and `infantry_video.yaml` for replay. Holds camera, model, tracker, visualizer and CPU settings. Contents not visible for this tour |
| [`users/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/users) | Main programs: `infantry.cpp`, `infantry_debug.cpp`, `visualizer.cpp`, plus `torque_manual_test.cpp` |
| [`tasks/auto_aim/pipeline/AutoAimPipeline.cpp`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/blob/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/tasks/auto_aim/pipeline/AutoAimPipeline.cpp) | Connects the four stages. Read this early; its contents were not visible for this tour |
| [`tasks/auto_aim/RP24_YOLO/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/tasks/auto_aim/RP24_YOLO) | OpenVINO inference, request pool, output decoders, and the tables that map model classes to armor IDs and large or small plates |
| [`tasks/auto_aim/2d_armor_detector/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/tasks/auto_aim/2d_armor_detector) | `Armor.h` has armor IDs and plate sizes in mm. Also `ArmorTracker`, a light bar detector, and `ArmorClassifier`, which gets its results from a separate Python process over shared memory |
| [`tasks/auto_aim/3d_processing/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/tasks/auto_aim/3d_processing) | `ArmorSolver` (PnP), `RestFrame` (x right, y forward, z up) and `BallisticSolver` (trajectory with drag) |
| [`tasks/auto_aim/ba_solver/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/tasks/auto_aim/ba_solver) | g2o optimizer that refines only the armor yaw, with armor pitch fixed at 15 degrees either way by target type |
| [`tasks/auto_aim/EKF/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/tasks/auto_aim/EKF) | Spinning target filter: `SuperPowerEKF` (math), `SuperPowerTarget` (vehicle model), `SuperPowerTracker` (state machine), `SuperPowerPredictor` (unit and yaw conversion) |
| [`tasks/auto_aim/predictor/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/tasks/auto_aim/predictor) | `PredictorMain` and `TargetManager` are the current path. `RotationMotionModel` is still here, but the README says it is no longer built |
| [`io/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/io) | Camera, serial, watchdog, video input and shared memory. `io/ros2/` is an optional bridge built only when ROS 2 is found |
| [`TorqueController/include/RobotController.h`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/blob/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/TorqueController/include/RobotController.h) | Single entry point of the yaw torque controller: `getState()` and two `set()` forms (one target or a sequence) |
| [`TorqueController/src/mpc/`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/tree/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/TorqueController/src/mpc) | Three layers: `mpc_controller.cpp` (Ceres solver), `yaw_mpc_controller.cpp` (reference and integral term), `mcu_mpc_controller.cpp` (sending thread) |
| [`TorqueController/mcu_code_demo/yaw_control.c`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/blob/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/TorqueController/mcu_code_demo/yaw_control.c) | By its name, sample yaw control code for the embedded controller. Contents not visible for this tour |
| [`scripts/cpu_topology.sh`](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws/blob/6138a570529b0e786be4161ae9bd5f6c0bea4c1f/scripts/cpu_topology.sh) | Finds performance and efficiency cores and suggests pinning settings |
| Notes folder with a Chinese name (means "test") | `LOCAL_TEST_NOTES.md`, `SERIAL_PROTOCOL.md`, `TORQUE_ALIGNMENT_CHECKLIST.md` and `TORQUE_CONTROLLER_SWITCH.md` |

## To run it on your robot

- Camera, in the YAML config: replace `camera_matrix` and `dist_coeffs`. Set `delta_x_`, `delta_y_`, `delta_z_`, the camera position relative to the muzzle in mm (right, forward, up).
- Camera network: the README expects the onboard computer at `192.168.10.25/24` and the GigE camera at `192.168.10.10`.
- Armor size, in `2d_armor_detector/Armor.h`: `PNP_LIGHT_HEIGHT` 43 mm, `SMALL_ARMOR_LIGHT_DISTANCE` 130 mm and `LARGE_ARMOR_LIGHT_DISTANCE` 225 mm. The authors mark all three as still to be corrected.
- Projectile, in `3d_processing/BallisticSolver.h`: 17 mm diameter, 3.2 g mass, drag 0.47 and air density 1.225 are fixed in `BallisticParams`. A hero needs new diameter and mass values.
- Torque channel packets, in `TorqueController/include/communication/Protocol.hpp` and `c_api/RobotCommunicationC.h` (change both): controller `0x42 0x52`, version `0x02`, CRC8; IMU `0xA7 0xB6 0xC5`, CRC32. Plain serial code is in `io/communication/`.
- Yaw motor model: pass your own `J`, `tau_c`, `b`, `tau_d`, `max_torque`, `max_torque_rate`, `Q`, `R`, `Rd` and `integral_gain` to `RobotController`. Use `dt_control` 0.01 s, because the sending loop is fixed at 10 ms.
- Model, in the YAML config: `RP24_YOLO_input_size` must match the model, and Tongji YOLOv5 needs `RP24_YOLO_letterbox`. Keep `fasternet` in the path of a FasterNet model, because the path selects the class table in `RP24_YOLO_Wrapper.h`.
- CPU, in the YAML `cpu_pinning` section: run `./scripts/cpu_topology.sh` on each computer and set the core lists yourself. The README forbids copying them between machines.

## Worth reusing

- `EKF/SuperPowerEKF` and `SuperPowerTarget`: 11-state spinning target filter in m, s and rad. Needs only Eigen.
- `3d_processing/BallisticSolver`: pitch search with air drag. Needs OpenCV, yaml-cpp and the project's `utils/ThreadPool.h`.
- `TorqueController/src/mpc/mpc_controller.cpp`: torque MPC for one axis with torque and torque rate limits. Needs Ceres.
- `ba_solver/`: yaw refinement from 4 image points. Needs g2o, Sophus, Eigen, OpenCV, yaml-cpp, `tools/logger.hpp`, and `ArmorResult` from `Armor.h`.
- `RP24_YOLO/OpenvinoInfer`: pool of OpenVINO requests for parallel frames, with decoders for two model layouts. Needs OpenVINO and OpenCV.
- `logger/MkvWriter`: background H.264 MKV recorder where every frame is a key frame. Needs FFmpeg libraries and OpenCV.

## Watch out

- Safety: `McuMpcController::loop()` has no timeout. If `set()` stops being called, it keeps sending the last target and the last `fire` value at 100 Hz. Add a check before live firing.
- Safety: if IMU and encoder fusion is not ready, `YawMpcController::solve()` returns a default result, but the loop still sends it together with your `auto_aim_enable` flag.
- `OpenvinoInfer::infer()` does not free its request slot if inference throws. With the default single stream, every later frame then waits forever.
- The README says replay uses `infantry_blue.mp4`, but the file list, which omits some binary files, shows only two `.avi` videos. Check the path in `configs/infantry_video.yaml`. The linked `DEPLOY.md` is also not in the list.
- With `cpu_pinning` `enabled: true`, the README warns that inference can get stuck on efficiency cores and slow down sharply. It recommends `enabled: false`.
- `BaSolver` accepts `dist_coeffs` but never uses them, while `solvePnP` does. Lens distortion can therefore bias the refined yaw.
- Filter noise is fixed in `SuperPowerTarget.cpp` (100, 400 and 0.25), and radii outside 0.1 to 0.4 m count as diverged. A comment says the height noise value still needs testing on a robot.
- No license is stated. Comments say the EKF follows SuperPower code and `ba_solver` uses the namespace `fyt`, so check the original projects' terms before reusing them.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
