# qdu-rm-ai: mini-PC vision and sentry AI code, WeiLai team, Qingdao University (2023)

<!-- source: https://github.com/qdu-rm-cv/qdu-rm-ai -->
<!-- section: vision/auto-aim -->
<!-- about: Unfinished C++ mini-PC code from Qingdao University (2023) with OpenCV armor plate and power rune detection, auto-aim and a behavior-tree sentry AI. -->

C++ code for the onboard computer of several robot types: OpenCV detection of armor plates and the power rune, auto-aim, and a behavior-tree sentry AI. Written by the WeiLai team of Qingdao University. The README calls it early-stage, with only the core vision part finished.

[Repository](https://github.com/qdu-rm-cv/qdu-rm-ai) · C++ · WEILAI (Qingdao University) · 2023 · license: GPL-3.0 · last change 2023-07-15

## What you need

- Ubuntu, or WSL2 (industrial cameras do not work under WSL2)
- Hikrobot industrial camera SDK (MVS)
- OpenCV 4.5.0 to 4.5.4
- BehaviorTree.CPP 3.3.0 to 3.8.1
- Ceres Solver (only 2.1.0 tested) and Eigen (3.3.7 at most)
- oneTBB (only 2020.1 tested) or `libtbb-dev`
- spdlog 1.6.0 to 1.11.0, Google Test 1.8.0 to 1.10.0
- libusbp
- Optional: CUDA, TensorRT, ninja-build

## Build and run

1. Clone with submodules: `git clone --recursive https://github.com/qdu-rm-cv/qdu-rm-ai`
2. Install the dependencies by hand and run `sudo ldconfig`, or clone `https://github.com/qdu-rm-cv/environment`, enter it, run `sudo chmod 777 ./shell/*`, then `./shell/env_dep_install.sh` and `./shell/code_dep_install.sh`.
3. Build: `cd qdu-rm-ai && mkdir build && cd build && cmake .. && make -j8 && make install`. Set the `-j` number to suit your CPU.
4. Optional, for neural networks, from the folder that contains the clone: `pip3 install -r qdu-rm-ai/requirements.txt` and `pip3 install -r qdu-rm-ai/third_party/yolov5/requirements.txt`
5. Optional, prepare the DJI ROCO dataset: `cd qdu-rm-ai/utils`, then `python3 roco2x.py --dji-roco-dir=<path to DJI ROCO>`. The scripts use relative paths, so stay in this folder.
6. Optional, train and export the model from the same folder: `sh ./train_vision.sh`
7. Start from the runtime folder: `cd qdu-rm-ai/runtime`, then run the program for your robot, for example `auto-aim`. The README also names sentry and radar programs.

## Where things are

| Path | What is there |
|---|---|
| `src/apps/app` | Main programs: sentry, auto-aim, radar station and others |
| src/apps/demo, src/apps/tests | Small example programs and unit tests |
| `src/behavior` | Behavior-tree library for the sentry AI |
| `src/component` | Shared algorithms and data structures |
| `src/vision/detector` | Detectors for armor plates, the power rune and other targets |
| `src/vision/classifier` | Armor plate classifier |
| `src/vision/compensator` | 3D solving, ranging and trajectory compensation |
| `src/vision/predictor` | Filters and the predictors built on them |
| `src/vision/process` | Pipelines that combine the vision modules |
| `src/device` | Abstractions for external devices |
| [`runtime/`](https://github.com/qdu-rm-cv/qdu-rm-ai/tree/2023/runtime) | Files needed at run time and files the programs produce |
| [`utils/`](https://github.com/qdu-rm-cv/qdu-rm-ai/tree/2023/utils) | Scripts, including `roco2x.py` and `train_vision.sh` |

## Good to know

- The roadmap still lists fixes to ranging and trajectory compensation, and completion of the filters and predictor. Expect to do your own work before using it for moving targets.
- Ore recognition for the engineer and dart control are listed as future work.
- Neural network status is unclear: the introduction claims accelerated inference on the mini-PC, but the roadmap still lists adding YOLOv5, ONNX export, TensorRT on Jetson, OpenVINO on NUC and Int8. The TensorRT result picture is marked TODO.
- One project serves several robot types: shared vision, device and component libraries sit under separate application programs.
- The README gives no measured results: no frame rate, latency, detection accuracy or hit rate.
- The README does not explain camera calibration, parameter files, the link to the embedded controller, or which camera and mini-PC models were used. Look for these in the source.
- The quick-setup instructions run `sudo chmod 777` on shell scripts from a separate repository. Read those scripts before running them.
- License is GPL-3.0, so distributed derivative works must also be released under GPL-3.0 with source.
- Last change was 2023-07-15. The README also links a Gitee copy at `https://gitee.com/qdu-rm-2022/qdu-rm-ai`.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
