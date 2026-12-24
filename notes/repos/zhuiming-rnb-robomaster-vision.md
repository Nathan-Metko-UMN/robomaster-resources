# robomaster-vision: offline C++ auto-aim pipeline for recorded armor plate video

<!-- source: https://github.com/zhuiming-rnb/robomaster-vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 offline auto-aim pipeline that takes recorded armor plate video through detection, PnP, a four-plate EKF and a simulated gimbal, with unit tests and measured errors. -->

C++17 auto-aim chain that runs on recorded video, from armor plate detection to commands for a simulated gimbal. It was written for a vision group assessment; team not stated. Stages 0 to 4 are done, stage 5 (YOLO detection, better predictor) is shelved. Never tied to a real robot.

[Repository](https://github.com/zhuiming-rnb/robomaster-vision) · C++ · license: not stated · last change 2026-09-30

## What you need

- Ubuntu for build, run and tests (author uses a VMware virtual machine)
- CMake 3.16 or newer and a C++17 compiler
- OpenCV with the dnn module (loads the ONNX model; version not stated)
- Eigen3 (version not stated)
- Python 3 with numpy, pandas, matplotlib, only for the scripts in `scripts/` (author runs them on Windows)
- Your own armor plate video, or the synthetic one a script generates; the author's test videos are not in the repository

## Build and run

1. Build: `cmake -B build && cmake --build build -j`
2. Test: `ctest --test-dir build --output-on-failure` (10 test targets)
3. Put a video in `video/`, or run `python scripts/make_translation_video.py` to create the synthetic `video/armor_translation.avi`. The commands below use the author's `circular.avi`, which is not included.
4. Detect plates: `./build/robomaster_vision video/circular.avi --detect` (optional `--min-conf <v>`, `--threshold <v>`)
5. Solve pose: `./build/robomaster_vision video/circular.avi --pnp video2 --csv output/csv/pose_circular.csv`. Preset `video1` is for 1440x1080, `video2` for 1280x1024.
6. Track with the EKF: `./build/robomaster_vision video/circular.avi --track output/csv/track_circular.csv --save output/videos/track_circular.mp4`
7. Simulate the gimbal: `./build/robomaster_vision video/circular.avi --gimbal output/csv/gimbal_circular.csv --save output/videos/gimbal_circular.mp4`
8. Constant-velocity prediction from a pose CSV: `./build/robomaster_vision --predict output/csv/pose_circular.csv`. Then plot or compare with the scripts in `scripts/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zhuiming-rnb/robomaster-vision/blob/master/README.md) | Module list, commands, CSV columns, results and limits (Chinese) |
| [`src/`](https://github.com/zhuiming-rnb/robomaster-vision/tree/master/src) | Command line entry `main.cpp` with the detect, pnp, track, gimbal and predict modes |
| `tasks/auto_aim/` | Core algorithms: Detector, Classifier, Solver, Tracker, Target (EKF), Predictor, GimbalController |
| [`io/`](https://github.com/zhuiming-rnb/robomaster-vision/tree/master/io) | VideoReader and GimbalSender, the interface to replace for a real serial link |
| [`tools/`](https://github.com/zhuiming-rnb/robomaster-vision/tree/master/tools) | Math helpers, drawing, generic extended Kalman filter with NIS statistics, output folder creation |
| [`models/`](https://github.com/zhuiming-rnb/robomaster-vision/tree/master/models) | `tiny_resnet.onnx`, the nine-class digit classifier |
| [`tests/`](https://github.com/zhuiming-rnb/robomaster-vision/tree/master/tests) | Unit tests run by ctest, with synthetic test images in `fixtures/` |
| [`scripts/`](https://github.com/zhuiming-rnb/robomaster-vision/tree/master/scripts) | Python plots, predictor comparison, and a generator for a synthetic translation video |
| [`docs/`](https://github.com/zhuiming-rnb/robomaster-vision/tree/master/docs) | One document per stage, roadmap, assessment criteria; `comparison_report.md` compares the predictors |
| [`AGENTS.md`](https://github.com/zhuiming-rnb/robomaster-vision/blob/master/AGENTS.md) | Contribution rules for commits, tests and documentation |

## Good to know

- Method: light bar detection and pairing, digit classification, IPPE PnP with a yaw prior from plate mounting, a detecting/tracking/temp_lost state machine, and a four-plate EKF that models body yaw and spin rate.
- On the `circular` video (spinning target), one-frame EKF prediction error is 0.100 m RMSE: 44% of the raw PnP baseline and half that of the constant-velocity model.
- On the `camera` video, where plates are detected in only 35.6% of cases, the EKF is 3.3% worse than the baseline because its radius estimate collapses from 0.27 to 0.07. The constant-velocity predictor beats the baseline by 8 to 13% on both videos.
- Simulated gimbal, one frame ahead: predicted aiming gives 0.0464 rad yaw RMSE against 0.0630 rad for raw aiming on `circular`. On `camera` raw aiming is slightly better (0.0663 against 0.0741), though predicted commands are smoother.
- For a real robot, replace the file-based `io::GimbalSender` with a serial version. It now writes 29-byte frames: `SP` header, mode, yaw and pitch with velocity and acceleration fields, CRC16. Live camera input would also have to be added, since the only input is video files.
- Camera intrinsics are two presets tied to the author's videos. The README does not explain how to add your own calibration.
- The README does not mention trajectory compensation, firing logic or processing speed.
- The classifier knows nine standard classes. Non-standard digits get low confidence and may be mislabeled, but the pose solution still works. A first attempt at gating in the predictor missed its goal and was reverted.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The README gives no package install commands. Long videos read through a VM shared folder sometimes end early; copy them into the VM first.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
