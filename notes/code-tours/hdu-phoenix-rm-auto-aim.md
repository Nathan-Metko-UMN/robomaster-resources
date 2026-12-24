# Code tour: rm_auto_aim: ROS 2 armor plate and power rune auto-aim, PHOENIX (HDU), 2024

<!-- source: https://github.com/HDU-PHOENIX/rm_auto_aim -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 C++ auto-aim from HDU PHOENIX (2024) that tracks armor plates and the power rune with a MindVision camera and outputs gimbal yaw and pitch. -->

ROS 2 C++ auto-aim for an onboard computer with a MindVision camera. It finds armor plates or the power rune, predicts motion, corrects for drop and sends yaw and pitch to the embedded controller. The chain is complete, but the serial link is in `communicate`, whose source is not shown.

[Repository](https://github.com/HDU-PHOENIX/rm_auto_aim) · PHOENIX (Hangzhou Dianzi University) · 2024 · license: not stated · commit `bf5fe89` of 2024-07-27 · [README notes](../repos/hdu-phoenix-rm-auto-aim.md)

## How it runs

1. Start-up: `auto_aim/launch/launch.py` loads `auto_aim/config/config.yaml` and starts four containers: `tf_tree`, `detector` (camera and both detectors), `tracker` (both trackers) and `shooter`. It does not start a serial node.
2. Frames: `auto_aim/src/tf2_node.cpp` reads yaw and pitch (`position[0]`, `position[1]`) from `/communicate/gyro/left` and broadcasts `odom` to `shooter` to `camera`.
3. Camera: `sensor/camera/src/camera_node.cpp` publishes to `/image_for_armor` or `/image_for_rune`. Service `/communicate/autoaim` picks the mode and exposure. Enemy color or rune state travels in the image `frame_id`.
4. Armor detection: `armor_detector/src/detector.cpp` thresholds the image, finds light bars and pairs them. `number_classifier.cpp` reads the number and `pnp_solver.cpp` gets the pose. `detector_node.cpp` publishes `/detector/armors`.
5. Armor tracking: `armor_tracker/src/tracker_node.cpp` moves plates to `odom` and runs a 9-state EKF. `Tracker::ChooseArmor` in `tracker.cpp` predicts the whole robot over flight time and picks the nearest plate for `/tracker/target`.
6. Rune detection: `rune_detector/src/nn.cpp` runs a YOLOX keypoint model in OpenVINO (CPU, 416 x 416). `detector_node.cpp` takes the best not-yet-activated blade of either color and the center R mark, solves PnP and publishes `/detector/runes`.
7. Rune prediction: `rune_tracker/src/tracker.cpp` uses pi/3 rad/s for the small rune and, for the big rune, a UKF plus a Ceres speed fit over 100 samples. It rotates the blade points; `tracker_node.cpp` runs PnP and publishes `/tracker/target`.
8. Trajectory: `Shooter::DynamicCalcCompensate` in `shooter/src/shooter.cpp` integrates drag and gravity with Runge-Kutta and adjusts pitch until the height error is within 0.001 m, or for 100 tries.
9. Output: `shooter/src/shooter_node.cpp` publishes `communicate::msg::SerialInfo` on `/shoot_info/left` every 3 ms with `euler` (yaw, pitch in rad), `is_find` and `distance`.

## Read in this order

| File | What is there |
|---|---|
| [`auto_aim/launch/launch.py`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/auto_aim/launch/launch.py) | Main launch file. Shows every node and which container it runs in. `armor.launch.py` is the same without the rune nodes. |
| [`auto_aim/config/config.yaml`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/auto_aim/config/config.yaml) | Parameters for all nodes: camera matrices, offsets, thresholds, filter noise, muzzle speed and drag. |
| [`auto_aim_interfaces/msg/`](https://github.com/HDU-PHOENIX/rm_auto_aim/tree/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/auto_aim_interfaces/msg) | Messages between nodes: `Armors`, `Rune`, `Target`, `TrackerInfo` and debug types. Contents not shown here. |
| [`sensor/camera/src/camera_node.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/sensor/camera/src/camera_node.cpp) | Camera node: mode switch service, exposure change, image publishing and video file input. |
| [`sensor/camera/src/mindvision.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/sensor/camera/src/mindvision.cpp) | Wrapper for the MindVision SDK: find the camera, load its config file, grab frames. |
| [`auto_aim/src/tf2_node.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/auto_aim/src/tf2_node.cpp) | Builds the `odom`, `shooter` and `camera` frames from gimbal angles. |
| [`armor_auto_aim/armor_detector/src/detector.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/armor_auto_aim/armor_detector/src/detector.cpp) | Light bar search and pairing. The geometry limits are written in `FormLight` and `FormArmor`. |
| [`armor_auto_aim/armor_detector/include/armor_detector/armor.hpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/armor_auto_aim/armor_detector/include/armor_detector/armor.hpp) | Armor plate sizes in meters, PnP corner order, and the `Light` and `Armor` structs. |
| [`armor_auto_aim/armor_detector/src/number_classifier.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/armor_auto_aim/armor_detector/src/number_classifier.cpp) | Cuts out the number, runs the ONNX classifier and rejects wrong number and plate size pairs. |
| [`armor_auto_aim/armor_tracker/src/tracker.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/armor_auto_aim/armor_tracker/src/tracker.cpp) | Tracking states, plate matching, armor jump handling while a target spins, and plate choice. |
| [`armor_auto_aim/armor_tracker/src/tracker_node.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/armor_auto_aim/armor_tracker/src/tracker_node.cpp) | EKF model and noise matrices (`CreateEKF`), frame transform, distance filter and markers. |
| [`rune_auto_aim/rune_detector/src/`](https://github.com/HDU-PHOENIX/rm_auto_aim/tree/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/rune_auto_aim/rune_detector/src) | `nn.cpp` runs the network, `detector_node.cpp` picks the blade and R mark, `pnp_solver.cpp` gets the position. |
| [`rune_auto_aim/rune_tracker/src/tracker.cpp`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/rune_auto_aim/rune_tracker/src/tracker.cpp) | Rune direction, speed curve fit, fit check and rotation of the image points to the predicted angle. |
| [`shooter/src/`](https://github.com/HDU-PHOENIX/rm_auto_aim/tree/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/shooter/src) | `shooter.cpp` is the trajectory solver. `shooter_node.cpp` feeds it and publishes the gimbal angles. |
| [`tools/calibrate.py`](https://github.com/HDU-PHOENIX/rm_auto_aim/blob/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/tools/calibrate.py) | Chessboard calibration that writes the result into `config.yaml`. |
| [`scripts/`](https://github.com/HDU-PHOENIX/rm_auto_aim/tree/bf5fe89a87acc7694b1e3f64e0b5f9f2e0a3019d/scripts) | Setup, run and debug scripts and two systemd service files. Contents not shown here. |

## To run it on your robot

- Camera intrinsics: in `config.yaml`, replace `camera_matrix`, `distortion_coefficients` and `rune_camera_matrix`. The rune matrix has a different image center (cy 547.26, against 247.26 for armor). `tools/calibrate.py` does not update the rune matrix.
- Geometry: under `/tf2_node` in `config.yaml`, set `odom2shooter_r` (0.056 m) and `shooter2camera_tvec` (0.03805, 0, 0.0295 m). The camera rotation is fixed in `tf2_node.cpp`, so a tilted camera needs a code change.
- Serial link: fetch `communicate` (probably a git submodule) or write one with `msg/SerialInfo` and `srv/ModeSwitch`. It publishes yaw and pitch (rad) as a `JointState` on `/communicate/gyro/left`, calls `/communicate/autoaim` and reads `/shoot_info/left`.
- Angle signs: `shooter.cpp` returns negative pitch for up, and `tf2_node.cpp` expects the same sign from the gimbal. Check both against your embedded controller before you close the loop.
- Projectile: set `bullet_speed` (27.0 m/s) and `mode` in `config.yaml`. 115 is the ASCII code for 's' (small, drag 0.01903). Any other value uses the large drag value 0.000556.
- Delays: tune `tracker.flytime_offset` (0.05 s) for armor and `chasedelay` (0.07 s) and `phase_offset` (0.20 s) for the rune, all in `config.yaml`.
- Camera: another brand needs a new class in place of `MindVision` in `sensor/camera`. With the same brand, replace `mindvision.config` and `rune_mindvision.config`, and set the `sn` parameter if more than one camera is connected.
- Detection: tune `binary_threshold_red` and `binary_threshold_blue` (30) for your exposure. `light_contour_threshold_red` and `light_contour_threshold_blue` are not in `config.yaml`, so they stay at 100 until you add them.

## Worth reusing

- `shooter/src/shooter.cpp`: trajectory solver with drag. Needs Eigen, plus rclcpp only for one log line. The header says it was modified from TUP code.
- `armor_detector` `Detector` class: light bar matching, number check and PnP with no ROS node inside. Needs OpenCV with DNN, ROS message and tf2 headers, C++20, and the number model.
- `armor_tracker/src/extended_kalman_filter.cpp`: small general EKF that takes its model as functions. Needs only Eigen.
- `armor_tracker/src/tracker.cpp`: whole-robot tracker for 2, 3 or 4 plates. Needs the EKF, `auto_aim_interfaces`, rclcpp, tf2 and `angles`. `ChooseArmor` uses the second radius even for 2 or 3 plates.
- `rune_detector/src/nn.cpp`: YOLOX five-point decoder with polygon overlap filtering. Needs OpenVINO, OpenCV, Eigen and a model with the same output layout.
- `tools/calibrate.py`: calibration tool with live view and auto-save. Needs a MindVision camera or saved images, and a board with 7 x 12 inner corners (20 mm squares by default).

## Watch out

- `shooter_node.cpp` sends angles every 3 ms from start-up. `target_yaw_and_pitch_` has no initial value, and old angles repeat after the target is lost. The embedded controller must check `is_find`.
- Some `config.yaml` names do not match the code, so defaults apply: `max_match_yaw_diff` (needs `tracker.` in front; default 1.0, not 2.5), `k_of_big` (code: `k_of_large`), `number_of_iterations` (code: `R_K_iter`).
- No shown node reads `enemy_color` from `config.yaml`. Color comes from the mode service, and before the first call the detector looks for blue. A code comment says to hard-code the color for matches, but the code does not.
- `left.launch.py` and `right.launch.py` look outdated. They remap `/image_pub`, which `camera_node.cpp` no longer uses, name the TF node `tf_tree_node` so its offsets are not loaded, and do not remap the rune target topic.
- `old_serial.launch.py` needs packages `serial` and `armor_shooter`, which are not in the file list. The list also lacks `mlp.onnx` and `yolox.onnx`, which the code loads. Check for them after cloning.
- `camera_node.cpp` calls `exit(-1)` if the camera fails at start or after more than 10 failed frames in a row. This stops the detectors too, and `launch.py` then shuts everything down.
- In `CreateEKF`, the yaw and yaw speed cross term `q_y_vy` uses the position noise `s2qxyz_`, not the yaw noise. This looks like a typo and affects tuning. `tracker.max_v_yaw` has no visible use.
- No license is stated for the project; three launch files carry an Apache 2.0 header. `calibrate.py` overwrites `config.yaml` and deletes its comments, and it fails if you pass `--sn` without `--cache`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
