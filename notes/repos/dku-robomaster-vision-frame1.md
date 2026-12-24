# vision_frame1: infantry vision framework for PC and Jetson, DKU RoboMaster, season 2027

<!-- source: https://github.com/dku-robomaster/vision_frame1 -->
<!-- section: vision/auto-aim -->
<!-- about: Unfinished infantry vision framework from DKU RoboMaster with PC calibration, detection and Blender simulation tools, plus a C++ TensorRT pipeline for Jetson. -->

Vision framework for an infantry robot from DKU RoboMaster (Duke Kunshan University). PC tools cover camera capture, calibration, YOLO pose detection, PnP and Blender simulation; a C++ pipeline runs on a Jetson. It is unfinished: the repository keeps its own list of open work.

[Repository](https://github.com/dku-robomaster/vision_frame1) · Python · DKU RoboMaster (Duke Kunshan University) · 2027 · license: not stated · last change 2026-12-22

## What you need

- Hikvision MV-CS016-10UC camera (USB3, 1440x1080, BGR8)
- NVIDIA Jetson for the C++ pipeline (model not stated in the main README)
- TensorRT on the Jetson, matching the version used to build the supplied engine file (version not stated in the main README)
- PC with a Python environment that the authors call `tts0`
- Blender, for the simulator

## Build and run

1. Run all commands from the repository root. The authors' root is a Windows folder on drive E, so check for paths that need changing.
2. On the PC, open `pc/README.md` first. It lists each module, its commands and its output folders.
3. Set the environment variable `RM_JETSON_PASSWORD` to the Jetson login password before using the tools in `pc/deploy/`.
4. For the Jetson, follow `jetson/QUICKSTART.md`. The folder supplies `CMakeLists.txt`, `build.sh` and `run_camera.sh`; the main README does not give the exact command lines.

## Where things are

| Path | What is there |
|---|---|
| `pc/README.md` | Overview of the PC side: what each module does and where its commands are |
| `jetson/README.md` | Description of the C++ pipeline; `QUICKSTART.md` beside it has the on-board commands |
| `jetson/config/` | With `src/` and `include/` beside it: source code, master parameter source and the only definition of the frame format |
| `pc/camera/` | Camera capture, photo self-check and camera manual |
| `pc/calib/` | Calibration scripts, checks, chessboard files, reports and guides |
| `pc/vision/` | Inference, corner checks, PnP and validation tools; its `docs/` folder holds the 2027 armor plate notes |
| `pc/models/` | `best.pt`, `best.onnx` and the ONNX export script |
| `pc/simulation/` | Blender simulator: rendering, detection, ground truth and trajectory |
| `pc/protocol/` | Protocol library, byte stream decoder, document and header generation, cross-device checks, interface document |
| `pc/monitor/` | PC monitoring display, function acceptance checks and overlay video |
| `pc/deploy/` | PC tools to deploy, compile, probe and transfer files on the Jetson |
| `pc/docs/` | Build outline with status, and the list of unfinished work with implementation steps |

## Good to know

- Read the unfinished work list in `pc/docs/` before you plan around this code. The main README does not say which functions are incomplete.
- `jetson/models/best_fp16.engine` is tied to the chip and TensorRT version it was built with. On other hardware, expect to build a new engine; `best.onnx` is in `pc/models/`.
- The GitHub description lists EKF, ballistics and MPC as well as PnP. The main README gives no accuracy, frame rate, latency or hit rate for any of them.
- Input data, run outputs and calibration captures are not in Git. You must supply your own images and calibrate your own camera.
- The Blender simulator is meant for work without the physical hardware.
- The camera, calibration checks and some offline tools need only the PC. The pure C++ checks and on-board inference run on the Jetson.
- The repository includes research notes on the 2027 dot-matrix armor plate, while its official armor plate drawings are in a 2026 folder.
- Serial communication can be checked on the Jetson with `jetson/tools/uart_probe.py`. The main README does not name the embedded controller.
- No license is stated. The documentation is in Chinese, and some folder and file names contain Chinese characters. The repository was created and last changed on 2026-12-22.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
