# Code tour: PFA_radar-2025: single-camera radar station in Python, PFA (Xiamen Univ. of Tech.), 2025

<!-- source: https://github.com/Y-Tomorrow/PFA_radar-2025 -->
<!-- section: vision/radar -->
<!-- about: Python radar station for one Hikrobot or USB camera: YOLOv5 detection, two-layer map calibration, position filtering, blind-spot guesses and a referee system serial link. -->

Python program for a Windows or Linux PC. It finds enemy robots in one camera image with YOLOv5, maps them to field coordinates and exchanges data with the referee system over serial. It has calibration and mask tools, and looks like a working match program. About 19,800 characters of `main.py` were not visible for this tour.

[Repository](https://github.com/Y-Tomorrow/PFA_radar-2025) · PFA (Xiamen University of Technology) · 2025 · license: GPL-2.0 · commit `5722518` of 2025-09-09

## How it runs

1. Calibrate first: in `calibration.py`, press the start button to freeze the image, then click 4 matching points on the image and map for each of 2 height layers. It computes perspective matrices and saves `arrays_test_red.npy` or `arrays_test_blue.npy`.
2. Start `main.py`: it reads `config.yaml`, opens the serial port (COM14, 115200 baud), then loads the matrices and map for your color `state`. If the port fails to open, it prints the error and runs without serial.
3. Image input in `main.py`: `camera_mode` picks a still image (`test`), a Hikrobot camera (`hik`) or a USB camera (`video`). `hik_camera_get()` fills the global `camera_image`, using helpers from `hik_camera.py`.
4. Detection: `YOLOv5Detector.predict()` in `detect_function.py` returns a list of (class name, [x, y, w, h], confidence). `config.yaml` names two models, `car.pt` and `armor.pt`. The calls in `main.py` are in the part not shown.
5. Projection in `main.py`: `M_ground` covers the ground and highway layer, `M_height_r` the central highland. The painted `map_mask.jpg` is used to judge where a point lands. The selection code is not shown.
6. Filtering in `main.py`: `create_filter()` picks `SlidingWindowFilter` (default, mean of the last 5 points, no output until it has 5) or `KalmanFilterWrapper`. A robot unseen for more than 2.0 s is dropped and its `guess_list` flag is set to True.
7. Blind-spot prediction in `main.py`: hero, engineer and sentry (1, 2, 7) each have 2 guess points in `config.yaml`. `guess_value` and `guess_value_now` compare mark progress to judge a guess. The switching loop is not shown.
8. Serial output: `build_data_radar_all()` in `RM_serial_py/ser_api.py` packs x and y as uint16 for enemy robots 1, 2, 3, 4, 5, 7 (24 bytes). `build_send_packet()` adds the 0xA5 header, CRC8 and CRC16.
9. Serial input: `receive_packet()` in `ser_api.py` checks one frame for one command ID. `Radar_decision()` reads the double-vulnerability chances (bits 0-1) and active state (bit 2). `build_data_decision()` builds the trigger request.
10. Display: `main.py` opens three windows, `information_ui`, `map` and `img`, and prints the fps. `draw_information_ui()` in `information_ui.py` draws the mark progress bars, highlighted above 100.

## Read in this order

| File | What is there |
|---|---|
| [`config.yaml`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/config.yaml) | All main settings: team color, camera mode, serial port, filter, file paths, exposure, blind-spot points, window sizes |
| [`main.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/main.py) | Match program: start-up, camera thread, both filters, blind-spot prediction, serial use, map drawing |
| [`calibration.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/calibration.py) | PyQt5 tool to click 4 image and map point pairs for each of 2 height layers and save the matrices |
| [`make_mask.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/make_mask.py) | Mouse tool to paint green and blue regions on the map; saves `images-2025/map_mask.jpg` |
| [`detect_function.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/detect_function.py) | `YOLOv5Detector`: model loading, pre-processing, inference and NMS |
| [`RM_serial_py/ser_api.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/RM_serial_py/ser_api.py) | Referee system frames: CRC tables, packet building, packet parsing, radar station payloads |
| [`RM_serial_py/example_send.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/RM_serial_py/example_send.py) | Small serial send test for the double-vulnerability request |
| [`RM_serial_py/example_receive.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/RM_serial_py/example_receive.py) | Small serial receive test that prints payload bytes for one command ID |
| [`information_ui.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/information_ui.py) | Draws the mark progress panel for the enemy robots |
| [`hik_camera.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/hik_camera.py) | Hikrobot helpers: `get_Value`, `set_Value`, `image_control`, start and close functions |
| MvImport/ and MvImport_Linux/ | Hikrobot camera SDK Python wrappers for Windows and Linux |
| `arrays_test_red.npy, arrays_test_blue.npy` | Saved calibration matrices for each team color |
| yaml/armor.yaml, yaml/car.yaml | YOLOv5 dataset files. The armor file has 12 classes: B1-B5, B7, R1-R5, R7 |
| [`onnx2engine.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/onnx2engine.py) | Converts `models/armor.onnx` and `models/car.onnx` to TensorRT `.engine` files |
| [`export.py`](https://github.com/Y-Tomorrow/PFA_radar-2025/blob/572251886dbacd22a0bebd250f86fe2a23e88718/export.py) | Stock YOLOv5 export script, with defaults changed to `yaml/car.yaml`, `models/best.pt` and `engine` |
| models/ and utils/ | Bundled YOLOv5 library code; inference uses only part of it |

## To run it on your robot

- `config.yaml`: set `state` to your own color (`R` or `B`, default `B`), `camera_mode` to `hik` or `video` (default `test`), and `serial.port` (default `COM14`).
- Run `calibration.py` again for every camera position and for each color. The saved `.npy` matrices only fit the original camera placement.
- Camera exposure and gain: `config.yaml` has `exposure_time` 16000.0 and `gain` 17.9, but `calibration.py` hard-codes the same two values. Change both files.
- Camera SDK: `main.py` and `calibration.py` load it in every `camera_mode`. Windows: fixed `MvCameraControl.dll` path in `MvImport/MvCameraControl_class.py`. Linux: set the environment variable `MVCAM_COMMON_RUNENV`.
- USB camera: `calibration.py` opens `cv2.VideoCapture(1)`. Change the index if your camera is device 0, and check the matching code in `main.py`.
- New season map: replace the images in `images-2025/`, repaint the mask with `make_mask.py`, and update `blind_zone.points` in `config.yaml`.
- Field size: `map_size` is [2800, 1500] in `config.yaml`, but the drawing code in `main.py` also hard-codes 2800 and 1500. Change both for another field.
- Referee system protocol: compare the payload layouts, sender IDs (9 red, 109 blue) and sub-command 0x0121 in `ser_api.py` with the current season's protocol document.

## Worth reusing

- `RM_serial_py/ser_api.py`: referee system framing with CRC8 and CRC16. Uses only the Python `struct` module; the example scripts also need pyserial.
- `calibration.py`: two-layer point-click calibration. Needs PyQt5, OpenCV, numpy, `config.yaml` and the map images. It imports the Hikrobot SDK even in `test` mode.
- `make_mask.py`: region painting tool. Needs only OpenCV, numpy and a map image.
- `YOLOv5Detector` in `detect_function.py`: short wrapper for `.pt`, `.onnx` or `.engine` models. Needs PyTorch and the `models/` and `utils/` folders.
- `SlidingWindowFilter` in `main.py`: per-robot average with outlier rejection and timeout. Remove its writes to the global `guess_list` first.

## Watch out

- Restart `main.py` before every round. A comment says `chances_flag` must count up from 1 and the referee system resets it each round.
- `SlidingWindowFilter` compares the outlier limit 100000.0 with squared distance (about 316 map pixels). `KalmanFilterWrapper` compares its default limit, also 100000.0, with plain distance, which no jump on this map can reach.
- `calibration.py`: the load-coordinates button does nothing yet. Unclicked points stay at (0, 0) and saving does not check them, so click all 4 pairs on both layers. The program exits after saving.
- `receive_packet()` leaves the 2 command ID bytes out of its length check. `example_receive.py` splits frames at the next 0xA5, so a payload containing that byte is cut and lost.
- `example_send.py` writes each packet twice and `example_receive.py` listens for 0x0303, although their comments describe other messages. Both hard-code `COM19`.
- `information_ui.py` has names for 5 robots per color, but `main.py` starts with 6 progress values. The sixth row is labeled `None`.
- `onnx2engine.py` imports `platform` from `sys` and then calls `platform.system()`, which crashes if TensorRT is not installed. The conversion also runs as soon as the file is imported.
- The index lists the license as GPL-2.0, while the bundled YOLOv5 files have GPL-3.0 headers. Check this before publishing. `README.en.md` is an unfilled template with no setup steps.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
