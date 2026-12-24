# CombatRadar2026: single-camera radar station program, NJUST Jiangyin Combat, 2026

<!-- source: https://github.com/KellenCevo122/CombatRadar2026 -->
<!-- section: vision/radar -->
<!-- about: Python radar station program for 2026 that locates robots with one camera and YOLOv5, maps them to the field, and talks to the referee system. -->

Main positioning program for a RoboMaster radar station by team Combat (Nanjing University of Science and Technology, Jiangyin). It detects robots and armor plates in one camera image, maps them to field positions, and exchanges data with the referee system and a separate radio process.

[Repository](https://github.com/KellenCevo122/CombatRadar2026) · Python · Team Combat (Nanjing University of Science and Technology, Jiangyin Campus) · 2026 · license: MIT · last change 2026-05-27

## What you need

- Hikvision industrial camera (MV-CS060-10UC-PRO, USB, recommended) or a USB webcam
- Lens 5-12 mm, 6 mm preferred
- USB serial adapter wired to the referee system user serial port
- Computer with a GPU, RTX 3060 or better recommended
- Windows 10 or Linux (Ubuntu supported; other distributions may need adapting)
- Python 3.9 per the requirements section, but the Conda command uses 3.10
- Packages in `requirements.txt`, with GPU builds of torch and ONNX
- Hikvision MVS client/SDK when using a Hikvision camera
- CUDA, cuDNN and TensorRT 8.6.1 with Python bindings for faster inference

## Build and run

1. Create the environment: `conda create -n radar python=3.10`, `conda activate radar`, then `pip install -r requirements.txt`.
2. Install the Hikvision MVS client for your system and check that the camera works in it first.
3. Optional speedup: install TensorRT 8.6.1, run `onnx2engine.py`, then change line 621 of `main.py` to load the engine models.
4. Set your side on line 1 of `yaml/debug.yaml` (`R` red, `B` blue) and the capture mode on line 388 of `calibration.py` (`test`, `hik` or `video`).
5. Before each match run `calibration.py`, aim the camera and start calibration. Click four matching point pairs (camera view and map) on the ground, then switch height.
6. Repeat with four pairs on the highway and trapezoid high ground, switch height, do four pairs on the central high ground, then save.
7. Set the serial port name in `yaml/debug.yaml`, or set `serial_enabled` to false to test without the referee system.
8. Set `camera_mode` on line 1 of `yaml/camera.yaml` (`test`, `hik` or `video`), then start `main.py`. Test mode only works as blue.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/main.py) | Entry point: threads, detection flow, map projection, serial link, display and logging |
| [`calibration.py`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/calibration.py) | Point-clicking tool that produces the camera-to-map matrices |
| [`detect_function.py`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/detect_function.py) | YOLOv5 loading and detection wrapper with several inference backends |
| [`hik_camera.py`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/hik_camera.py) | Hikvision camera discovery, streaming and image conversion |
| [`information_ui.py`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/information_ui.py) | Draws the match status overlay |
| [`RM_serial_py/ser_api.py`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/RM_serial_py/ser_api.py) | Referee serial protocol: CRC checks, packet parsing and building; send and receive examples are alongside |
| [`yaml/`](https://github.com/KellenCevo122/CombatRadar2026/tree/main/yaml) | Run settings (`debug.yaml`), camera settings (`camera.yaml`) and class lists for the car and armor models |
| [`models/`](https://github.com/KellenCevo122/CombatRadar2026/tree/main/models) | Car and armor plate models as `.onnx` and `.engine`, plus YOLOv5 model code |
| [`images/`](https://github.com/KellenCevo122/CombatRadar2026/tree/main/images) | Field maps and the mask used to decide which zone a point falls in |
| [`onnx2engine.py`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/onnx2engine.py) | Converts the ONNX models to TensorRT engines |
| [`arrays_test_red.npy`](https://github.com/KellenCevo122/CombatRadar2026/blob/main/arrays_test_red.npy) | Saved red-side calibration matrices; the blue file is `arrays_test_blue.npy` |
| [`MvImport_Linux/`](https://github.com/KellenCevo122/CombatRadar2026/tree/main/MvImport_Linux) | Hikvision Python interface for Linux; `MvImport/` is the Windows version |

## Good to know

- Based on the 2024 single-camera radar station algorithm from team PFA (Xiamen University of Technology).
- Positions come from separate affine mappings at three height levels, so calibration takes 12 point pairs and must be redone before every match.
- The radio side is not explained: the README only says the program communicates with a radio process, and no radio code is evident in the file list.
- Mark progress is coarse because the 2026 referee data only shows whether your own passes 50 and the enemy's passes 100. The display shows 0 below those thresholds, 50 or 100 above, and -1 with no serial link.
- The program triggers the double-vulnerability effect on its own as soon as a chance is available.
- At about 1 fps, check that the GPU builds of torch and ONNX are installed; if that does not help, convert the models to TensorRT.
- The included `.engine` files must match your TensorRT version and setup. Regenerate them from the ONNX models if they do not load.
- No accuracy, range or normal frame rate figures are given. The README tree lists two dataset description files that are missing from the repository, and no training script or images are listed.
- MIT license. For another season or field, expect to replace the map images and zone mask and to check the serial protocol.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
