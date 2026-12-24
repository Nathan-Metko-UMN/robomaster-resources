# Code tour: HUST_HeroAim_2024: hero robot auto-aim and lob shot aiming, LangYa (HUST), 2024

<!-- source: https://github.com/HUSTLYRM/HUST_HeroAim_2024 -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim for a 42 mm hero robot: OpenVINO armor plate and green light detection, EKF prediction, drag trajectory and serial output to the gimbal controller. -->

C++ program that aims a hero robot's 42 mm shooter at outposts and robots, and guides lob shots by the green dart light on the base. It runs on an onboard computer (NUC11) with a Daheng camera and a serial link to a C-Board. Some old code is commented out and some parts are stubs. `PoseSolver.cpp` was not available for this tour.

[Repository](https://github.com/HUSTLYRM/HUST_HeroAim_2024) · LANGYA (Huazhong University of Science and Technology) · 2024 · license: MIT · commit `8fe6bf9` of 2025-10-25 · [README notes](../repos/hustlyrm-hust-heroaim-2024.md)

## How it runs

1. `src/AutoAim.cpp`: `main` starts glog, loads `../src/utils/tools/init.json` through `Config::parse`, then starts serial, camera and detector threads. A `VideoSaver` thread is added if `SAVE_VIDEO` is set.
2. `src/driver/src/SerialPort.cpp`: `read_data` loops on `readData`, finds the `!` start byte, checks CRC8 and fills `SerialParam::recv_data` with mode flag, pitch, yaw, roll, color, timestamp and right-click.
3. `src/driver/src/DaHen.cpp`: `startCapture` fills a ring of 10 images (1280x1024), adds a timestamp and the latest serial data, then signals `Thread::cond_is_update`.
4. `src/armor_detector/src/Detector.cpp`: `startDetect` waits for a frame and picks the mode from the serial flag: 0x05 `AUTOAIM`, 0x06 `OUTPOST`, 0x07 `ANTITOP`, 0x08 `GREEN_SHOOT`. `GlobalParam::MODE` 1 to 6 overrides it.
5. `src/armor_detector/src/Inference.cpp`: `ArmorDetector::detect` finds four armor plate corners with OpenVINO. `AUTOAIM` uses the full frame; outpost, `ANTITOP` and ROI modes use a fixed 416x416 crop.
6. `src/armor_detector/src/GreenLightDetector.cpp`: in `GREEN_SHOOT` mode, `detect` runs a 384x384 YOLO model on the full frame and returns boxes around the green light.
7. `src/armor_detector/src/Detector.cpp`: each plate gets its number from `NumberClassifier::predict`, not from the detector's own class. Outpost modes keep only classes 7 and 2.
8. `src/pose_estimate/include/PoseSolver.h`: declares one solver per mode: `outpostMode`, `antiTop`, `greenShoot`, `getPoseInCamera`. `solveGimbalPose` computes the gimbal angles, per the README.
9. `src/pose_estimate/src/Predictor_main.cpp`: `Predictor::Predict` filters the plate position with `NormalEKF`, projects it ahead by flight time plus 110 ms, and solves pitch and yaw in `ballistic_equation`.
10. `src/driver/src/SerialPort.cpp`: if `getTarget` is true, `Detector.cpp` calls `writeData` once per frame to send pitch, yaw, `shootStatus`, timestamp, mode and target number.

## Read in this order

| File | What is there |
|---|---|
| [`README.en.md`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/README.en.md) | AI-translated English README: modes, dependencies, trajectory derivation and calibration |
| [`src/AutoAim.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/AutoAim.cpp) | `main`: start-up order and threads |
| [`src/utils/tools/init.json`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/utils/tools/init.json) | Main run-time settings: camera, filter noise, outpost timing, serial port, debug switches |
| [`src/utils/src/Config.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/utils/src/Config.cpp) | Reads `init.json`; the quickest list of the keys used and the variable each one sets |
| [`src/utils/include/Params.h`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/utils/include/Params.h) | Global static parameters and the `STATE` enum of aiming modes |
| [`src/armor_detector/src/Detector.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/armor_detector/src/Detector.cpp) | Main loop: mode choice, detection, classification, solver calls, serial output, debug window |
| [`src/pose_estimate/include/PoseSolver.h`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/pose_estimate/include/PoseSolver.h) | Armor plate sizes, frame transforms, per-mode functions, timing constants |
| [`src/pose_estimate/src/PoseSolver.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/pose_estimate/src/PoseSolver.cpp) | Per-mode aiming and `solveGimbalPose`. Marked as key code in the README; its text was not available for this tour |
| [`src/pose_estimate/src/Predictor_main.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/pose_estimate/src/Predictor_main.cpp) | Active `Predictor`: motion prediction and drag trajectory |
| [`src/pose_estimate/src/NormalEKF.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/pose_estimate/src/NormalEKF.cpp) | Position and velocity filter that measures pitch, yaw and distance |
| [`src/armor_detector/src/Inference.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/armor_detector/src/Inference.cpp) | OpenVINO armor plate detector: 416x416 input, 8 classes, 8 color codes (4 colors, each small or big) |
| [`src/armor_detector/src/GreenLightDetector.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/armor_detector/src/GreenLightDetector.cpp) | OpenVINO green light detector for lob shots |
| [`src/driver/src/SerialPort.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/driver/src/SerialPort.cpp) | Serial packets to and from the embedded controller |
| [`src/driver/src/GxCamera.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/driver/src/GxCamera.cpp) | Daheng camera setup: exposure, gain, trigger, image conversion |
| [`src/utils/model/`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/tree/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/utils/model) | OpenVINO and SVM model files, plus a model README |
| [`src/pose_estimate/src/Predictor.cpp`](https://github.com/HUSTLYRM/HUST_HeroAim_2024/blob/8fe6bf9f2fa16305fefdf5905fe592a729bf96dd/src/pose_estimate/src/Predictor.cpp) | Old predictor, commented out; skip it. `Kalman.cpp` is the same |

## To run it on your robot

- Camera, `init.json`: set `sn`, `exposure_time`, `gain`, `fx`, `fy`, `u0`, `v0` and distortion. `camera_type` 8 reads `camera_8mm_param`; any other value reads `camera_param`.
- Camera mounting, `init.json`: set `camera_trans` x, y, z and the camera `yaw`, `pitch`, `roll` for your gimbal.
- Camera trigger, `DaHen.cpp`: the last argument of `setExposureGainParam` is `true`, so the camera waits for a rising edge on Line2. Wire that signal or pass `false`.
- Serial port, `SerialPort.cpp`: 1,000,000 baud, fallback `/dev/ttyACM1`. Set `deviceName` in `init.json`. Receive packet is 19 bytes, send packet is 16, high byte first, CRC8 last.
- Angles, `Detector.cpp`: pitch and yaw arrive in 0.01 degree units. Yaw must be continuous: a jump of 180 degrees or more is ignored and the old reading is kept.
- Fixed crop, `Inference.hpp`: `ROI_OUTPOST_XMIN` 542 and `ROI_OUTPOST_YMIN` 588 place the crop in a 1280x1024 image. Retune them for your camera and keep the crop inside the image. Offset (632, 608) is used when `abs(roll)` exceeds 500.
- Shot timing: tune `time_bias`, `time_bias_inverse`, `pixel_center_ratio` and `pitch_bias` under `outpost` in `init.json`. Also check `tmp_time` (163) in `PoseSolver.h` and `shoot_delay` (110 ms) in `Predictor_main.cpp`.
- Debug plots: change the fixed UDP targets `192.168.1.11:3000` in `PoseSolver.h` and `192.168.1.13:3000` in `Predictor_main.cpp` to the PC running VOFA+.

## Worth reusing

- `ExtendedKalman.hpp`: header-only EKF template with automatic Jacobians. Needs Eigen and Ceres. It wraps `residual[1]` as a yaw angle, so keep yaw in that slot.
- `NormalEKF.cpp`: constant-velocity target filter with distance noise that grows with range. Needs `ExtendedKalman.hpp` and the noise values in `FilterParams`.
- `Predictor::ballistic_equation`: 42 mm pitch solver with drag, up to 100 iterations. It divides by `cos(theta)` again after the flight time already did, so check it at steep pitch.
- `Inference.cpp` and `Inference.hpp`: four-corner armor plate detector. Needs OpenVINO, OpenCV, Eigen and the `best_06_02` model.
- `GreenLightDetector.cpp`: small YOLO wrapper with box filtering. Needs only OpenVINO, OpenCV and a model with the same output layout.
- `UDPSender.hpp`: sends float structs to VOFA+ in its justFloat format. Needs only Boost.Asio.

## Watch out

- `Inference.cpp`: the line that sets `obj.rect` is commented out, so overlap is computed as NaN and every plate after the most confident one is dropped. Expect at most one plate per frame.
- `Detector.cpp`: the filter that skips your own team's color is commented out. No replacement is visible in the code read here, so test with friendly plates before enabling fire.
- `SerialPort.h`: `msg` holds 15 bytes, but `writeData` builds a 16-byte packet and writes the CRC one byte past the end. Enlarge the array.
- `GreenLightDetector.hpp`: the default model `./model/best_int8_openvino_model/best.xml` is not in the file list; the listed green models have other names. No `.bin` weights are listed either, but the list is partial, so check the repository.
- Muzzle speed is set twice: `ShootSpeed` is fixed at 15.5 m/s in `Predictor_main.cpp`, while `PoseSolver.h` uses `shoot_speed` from `init.json`.
- Weak start-up checks: if both serial ports fail, the program logs an error but still starts the read thread with an unset port pointer, so it may crash. A bad `init.json` is also only logged. There is no serial reconnect code.
- Unfinished parts: picture input (`device_type` 2) is an empty stub. `VehicleTracking.cpp` is not called by `Predictor` and uses `FilterParams` fields that `Params.h` does not declare.
- The repository is MIT, but the `metadata.yaml` files of both green light models list the Ultralytics AGPL-3.0 license.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
