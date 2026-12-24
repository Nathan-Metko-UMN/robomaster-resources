# Radar26: RM2026 radar station with three-stage YOLOv11 and height-layer mapping, NEXT-E

<!-- source: https://github.com/Nidhogg-max/Radar26 -->
<!-- section: vision/radar -->
<!-- about: Python radar station program from NEXT-E for RM2026 that detects and identifies enemy robots with three YOLOv11 stages, maps them across three height layers and sends positions over serial. -->

Python program for the radar station's onboard computer, by a NEXT-E team member. It finds enemy robots in a camera image, reads their IDs, maps them to field coordinates and sends them over serial. The README covers the full pipeline, but trained models are listed as something you must supply.

[Repository](https://github.com/Nidhogg-max/Radar26) · Python · NEXT E (Xi'an University of Technology) · 2026 · license: Apache-2.0 · last change 2026-05-07

## What you need

- Hikrobot industrial camera with the MVS driver and SDK, or a USB camera
- NVIDIA Jetson or discrete NVIDIA GPU with matching CUDA/cuDNN
- Python 3.8 or newer (3.9 recommended)
- PyTorch 2.0.0 or newer, GPU build
- Ultralytics 8.3.x (YOLOv11)
- TensorRT 8.6 or newer (optional)
- OpenCV-Python 4.5.0+, NumPy 1.21.0+, Matplotlib 3.3.0+
- pyserial 3.5+ and a serial link to the embedded controller
- PyQt5 5.15+ for the calibration UI and mask editor

## Build and run

1. Create a Python 3.9 virtual environment and install PyTorch; the README example uses CUDA 11.8: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118`.
2. Run `pip install ultralytics opencv-python numpy matplotlib pyserial PyQt5`. Install TensorRT and its Python bindings separately if you want `.engine` models.
3. For a Hikrobot camera, install MVS. On Linux put `libMvCameraControl.so` in `MvImport_Linux/`; on Windows make sure the DLL can be found.
4. Train with `python3 train.py` (starts from `yolo11n.pt`), after splitting data with `devide.py` and setting paths in `yaml/`. Export with `python3 onnx2engine.py`.
5. Put `car_1280_best.engine`, `armorm_192_best.engine` and `cls_64_best.engine` in `V1/modelEEE/`.
6. Record at least 9 image-to-map point pairs per height layer, run `biao.py` for each, and save `arrays_test.npy`, `arrays_test_red.npy` and `arrays_test_blue.npy` in `V1/`.
7. Put the 2800x1500 field maps in `V1/images/`. Draw the height-layer masks with `PNG_draw.py` and save them there as `map_mask.jpg` (red side) and `2025map_mask.png` (blue side).
8. Edit the top of `main.py`: `STATE` (R or B), `USART`, `USER_COM`, `USER_MODE` (`hik`, `video` or `test`), exposure and gain. Then run `cd V1` and `python3 main.py`. Press `q` to quit, `r` to reset trackers, `p` to pause.

## Where things are

| Path | What is there |
|---|---|
| [`Radar26_final/`](https://github.com/Nidhogg-max/Radar26/tree/main/Radar26_final) | Probably the final version the README describes; the README spells it Radar26_Final |
| [`Radar26/`](https://github.com/Nidhogg-max/Radar26/tree/main/Radar26) | Second code folder; the README does not explain how it differs |
| `V1/main.py` | Entry point, with the configuration block at the top (V1/ paths are as given in the README tree) |
| `V1/detect_function_yolov11.py` | Wrapper for the YOLOv11 detectors and classifier |
| `V1/hik_camera.py` | Hikrobot camera wrapper for Windows and Linux |
| `V1/guess_plt.py` | Prediction of hidden robot positions |
| `V1/biao.py` | Calculates the calibration matrix from 9 points |
| `V1/PNG_draw.py` | PyQt5 editor for height-layer masks |
| `V1/train.py` | Model training script |
| `V1/onnx2engine.py` | TensorRT engine export |
| `V1/RM_serial_py/` | Serial communication module |
| `V1/teat.py` | Offline test on video or images |

## Good to know

- Detection runs in three stages: car at 1280x1280, armor plate at 192x192, then number at 64x64. The result is a full ID such as R1 or B3.
- A pixel is first mapped with the ground matrix. The mask color at that map point then selects the matrix: black for ground, green or blue for the two raised layers.
- The README is inconsistent about the raised layers: it calls them R-shaped and ring highlands in one place, red and blue highlands in another. Check the code before you calibrate.
- Tracking uses a 2D Kalman filter (position and velocity) with Hungarian matching. Hidden robots are predicted by scoring preset points against the last direction of travel.
- The README claims over 60 FPS with TensorRT FP16 on a Jetson or discrete GPU, but names no exact hardware. It gives no detection accuracy or position error.
- The README says export produces fixed 640/192/64 engines, but the car detector is described as 1280. Check the size in `onnx2engine.py` before exporting.
- Without TensorRT, `.pt` weights can be used after changing `weights_path` in `main.py` and removing the `.engine` logic.
- Serial output carries enemy IDs and map coordinates; input carries referee system progress, double-vulnerability state and dart target. The byte layout is not in the README; see `build_data_radar_all()`.
- The code is Apache-2.0; Ultralytics and the Hikrobot SDK keep their own licenses. The map files are named 2025, so check them against the current field.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
