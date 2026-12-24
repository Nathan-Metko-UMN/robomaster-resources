# auto_aim_exp: infantry auto-aim test build in C++ (team not stated, 2027 season)

<!-- source: https://github.com/striken-delta/auto_aim_exp -->
<!-- section: vision/auto-aim -->
<!-- about: C++ infantry auto-aim test build for 2027 with YOLO26 detection, PnP, 8-state EKF, fire control, offline replay and debug views; model weights and hand-eye calibration are missing. -->

Six-thread C++ auto-aim program for an infantry robot: YOLO26 armor plate detection, PnP, 8-state EKF, ballistic fire control, quintic trajectory and serial commands. The author, striken-delta, calls it an early test version; the season version and model weights are not included.

[Repository](https://github.com/striken-delta/auto_aim_exp) · C++ · 2027 · license: MIT · last change 2026-10-21

## What you need

- Ubuntu 22.04 (mini PC, g++ 11.4) or 26.04 (WSL2 development machine, g++ 15.2)
- x86 computer; author tested Ultra 7 255HX, i7-13620H and i5-8259U
- Daheng camera with system library libgxiapi (optional; video files also work as input)
- OpenCV 4.5.4 or 4.10, Eigen3, Ceres 2.x, yaml-cpp, fmt, spdlog, GoogleTest
- onnxruntime 1.29.0, fetched by script into third_party
- OpenVINO 2024.6.0 on the mini PC; falls back to onnxruntime if absent
- CMake, Ninja, pkg-config; ncurses for the optional tuning panel
- An armor plate detection model you supply yourself
- Optional: PlotJuggler, rerun viewer

## Build and run

1. Install the apt packages listed in the README build section, then run `bash tools/fetch_onnxruntime.sh`.
2. Configure with `cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release`. The first run downloads Arrow 18.0.0 source for rerun; add `-DRM_WITH_RERUN=OFF` when offline.
3. Build with `cmake --build build -j$(nproc)` and test with `ctest --test-dir build --output-on-failure`.
4. Get a detection model and set `detector.model_path`, `input_size` and `output_format` in `config/detector.yaml`.
5. Test offline: `./build/replay --video /path/to/raw.mp4 --out out`. It writes annotated video, a command CSV and latency statistics.
6. Calibrate the camera: `./build/calibrate_camera --video chessboard.mp4 --pattern 9x7 --size-mm 25`. Aim for under 0.3 px reprojection error and copy the result to `config/coord.yaml`.
7. Run live with `./build/auto_aim --config config --camera daheng`, then open `http://<ip>:8080` for the annotated picture.
8. For matches, start with `--match` or send `kill -USR1 <pid>` to suspend all debug output.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/striken-delta/auto_aim_exp/blob/main/README.md) | Build, run, configuration, performance and model notes (Chinese) |
| Root .md files with Chinese names | Design plan (the authoritative design document), math basics, learning path, RM open-source survey |
| [`src/`](https://github.com/striken-delta/auto_aim_exp/tree/main/src) | C++ source code |
| [`config/`](https://github.com/striken-delta/auto_aim_exp/tree/main/config) | Default YAML files: camera, detector, coord, ekf, fire, rules, serial |
| [`config_trad/`](https://github.com/striken-delta/auto_aim_exp/tree/main/config_trad) | Alternative configuration set; by its name, for traditional (non-neural) detection |
| [`config_hybrid/`](https://github.com/striken-delta/auto_aim_exp/tree/main/config_hybrid) | Alternative configuration set; by its name, for combined detection |
| [`config_sim/`](https://github.com/striken-delta/auto_aim_exp/tree/main/config_sim) | Alternative configuration set; by its name, for simulation |
| [`tools/`](https://github.com/striken-delta/auto_aim_exp/tree/main/tools) | Helper scripts, including the onnxruntime download, PlotJuggler start and INT8 quantization |
| [`tests/`](https://github.com/striken-delta/auto_aim_exp/tree/main/tests) | Tests, run through ctest |
| [`test_images/`](https://github.com/striken-delta/auto_aim_exp/tree/main/test_images) | Test images |
| [`docs/`](https://github.com/striken-delta/auto_aim_exp/tree/main/docs) | Further documents; contents not described in the README |
| [`CMakeLists.txt`](https://github.com/striken-delta/auto_aim_exp/blob/main/CMakeLists.txt) | Build definition |

## Good to know

- Reported end-to-end rates: 150 fps with YOLO26 plus traditional refinement on Ultra 7 255HX; on i7-13620H, 80 fps with YOLO26 and 200 fps traditional only; 97 fps (p50 25 ms) with the praysky INT8 model at 640 input on i5-8259U.
- No weights are included. The setup described as deployed uses the praysky INT8 model from the AT_NN project (Hebei University of Science and Technology), which outputs color and 12 classes. The author's own model is YOLO26n-pose with 416 input.
- Not ready for a robot: hand-eye extrinsics in `config/coord.yaml` are placeholders, no hand-eye calibration tool exists yet, and the geometry constants in `config/rules.yaml` still need checking against real 2026 parts.
- Serial link is incomplete: real parsing of IMU attitude from the C board is not enabled, and full time synchronization is still on the to-do list. The documented runs use a mock serial port.
- Commands are 20-byte frames sent at 250 Hz or more: header 0xA5, sequence number, `p/v` data (not explained in the README), fire flag, CRC8. Your embedded controller must match this format. Loss-of-link protection is included.
- INT8 pitfall: the Ultralytics OpenVINO INT8 export drops the YOLO26 end-to-end output and breaks the C++ decoder. The author uses `tools/quantize_int8_e2e.py` instead, but that model lost detections in dark or unfamiliar scenes.
- The praysky model orders its keypoints opposite to the author's model. The decoder remaps them, so check keypoint order whenever you change models.
- The reprojection-based EKF and the outpost-specific model exist only in a development branch that is not in this repository.
- Project code is MIT. The praysky model is listed as AGPL-3.0, with the README noting personal study or in-team use only. The design, math and learning-path documents are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
