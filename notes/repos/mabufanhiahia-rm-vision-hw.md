# rm_vision_hw: armor plate detection, PnP and 9-state EKF exercise in C++ (season 2027)

<!-- source: https://github.com/mabufanhiahia/rm_vision_hw -->
<!-- section: vision/prediction-ballistics -->
<!-- about: C++ vision homework that detects armor plates with classical and neural methods, solves PnP, and tracks a robot's center and spin with a 9-state EKF on recorded data. -->

Vision group homework for weeks 2 and 3 of the 2027 season, team not named. It detects armor plates in recorded images and video, solves position with PnP, and estimates a whole robot's center, velocity, heading and spin rate with an EKF. It works on files only; the README describes no live camera, gimbal control or firing.

[Repository](https://github.com/mabufanhiahia/rm_vision_hw) · C++ · 2027 · license: not stated · last change 2026-10-31

## What you need

- Linux or WSL Ubuntu
- GCC 9 or newer (C++17)
- CMake 3.16 or newer
- OpenCV 4 (`libopencv-dev`)
- ONNX Runtime 1.17.1, expected in `~/onnxruntime-linux`
- ONNX model files in `models/` (download commands are in `models/README.md`)

## Build and run

1. Install OpenCV with `sudo apt install libopencv-dev` and unpack ONNX Runtime 1.17.1 to `~/onnxruntime-linux`.
2. Get the ONNX models using the commands in `models/README.md`.
3. From the repository root, run `cmake -S . -B build`, then `cmake --build build -j`. If ONNX Runtime is elsewhere, add `-DONNXRUNTIME_ROOT=/path/to/onnxruntime` to the first. Run later commands from the root too.
4. Images: `./build/rm_vision_hw image` processes `data/images/` with the classical detector and prints errors against ground truth. To run both detectors, pass all four arguments, ending in `both`.
5. Video: `./build/rm_vision_hw video data/videos/armor_record.avi nn` writes an annotated video. Use `traditional` for the classical detector.
6. Poses: `./build/rm_vision_hw dump` calibrates the camera-to-IMU extrinsics and writes `results/frame_poses.csv`.
7. Filter: `./build/rm_vision_hw ekf` writes `results/ekf_states.csv` and `results/ekf_video.mp4`. Prefix with `RV_NOWIN=1` to skip the windows, which can freeze under WSLg.
8. Plots: `./build/rm_vision_hw plot` draws the state curves to `results/ekf_curves.png`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/mabufanhiahia/rm_vision_hw/blob/main/README.md) | Build steps, command arguments, data formats and measured errors (Chinese) |
| `include/types.h` | Data structures shared by the whole project |
| `include/traditional_detector.h` | Classical detector: finds blue light bars and pairs them |
| `include/YOLO_detector.h` | Neural armor plate detector run with ONNX Runtime |
| `include/digit_classifier.h` | Small MLP for plate labels 1 to 5, outpost, guard and base, run with OpenCV DNN |
| `include/pose_solver.h` | PnP position solver |
| `include/frame_pose.h` | Plate geometry, extrinsic candidates, camera-to-world transform |
| `include/ekf.h` | 9-state extended Kalman filter |
| `include/pipeline.h` | The five modes: image, video, dump, ekf, plot |
| [`config/`](https://github.com/mabufanhiahia/rm_vision_hw/tree/main/config) | Separate camera intrinsics for the images and the video |
| [`data/`](https://github.com/mabufanhiahia/rm_vision_hw/tree/main/data) | Sample images, video, IMU log and ground truth tables |
| [`models/`](https://github.com/mabufanhiahia/rm_vision_hw/tree/main/models) | ONNX models and their download instructions |

## Good to know

- Both detectors output the same `ArmorDetection` type, so PnP, error checks and drawing do not depend on which one ran. This makes side-by-side comparison easy.
- Do not swap the intrinsics files: `camera_image.yaml` is 960x720 with zero distortion (simulated camera), `camera_video.yaml` is 1440x1080 with distortion. A mix-up gives errors several times larger and no warning.
- PnP uses the small armor plate only: 135 mm between light bar centers and 55 mm bar length. The sample data measures 143 to 145 mm, which the author names as the main source of depth bias.
- On the video, the solved armor plate radius is 0.207 m against a reference of 0.2088 m. The README gives no overall detection rate, frame rate or EKF accuracy figure.
- The supplied ground truth was shifted by one image. `ground_truth.csv` is the author's corrected table and `ground_truth_original.csv` keeps the original; the evidence is in `data/gt/README.md`.
- Detections are matched to ground truth by nearest 3D distance with a 1000 mm limit. In image1, only 1 of the 2 visible front plates is detected.
- The classical detector is described for blue light bars; red targets are not mentioned. For another robot, replace the intrinsics, IMU log and camera-to-IMU extrinsics.
- The classical flow and digit model come from `chenjunnn/rm_auto_aim`; the detection network comes from `SZURPVision/26_NNDeployment_Lib_and_Detection_Models`. Check those projects for reuse terms.
- No license is stated, so ask the author before reusing code. The repository has 0 stars and was last changed 2026-10-31.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
