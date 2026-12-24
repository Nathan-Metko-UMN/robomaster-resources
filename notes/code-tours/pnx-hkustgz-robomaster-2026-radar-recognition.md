# Code tour: RoboMaster 2026 Radar Recognition: single-camera radar station, PnX HKUST(GZ)

<!-- source: https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition -->
<!-- section: vision/radar -->
<!-- about: Python radar station code that detects robots with one Hikrobot camera and YOLO, maps them to field coordinates, predicts blind zones and sends positions to the referee system. -->

Python program that finds robots with one Hikrobot camera, maps them to 2800 x 1500 cm field coordinates and sends them to the referee system. Runs on a Linux PC, NVIDIA GPU recommended. The README says it is the code used at the venue. `main.py` was not among the files read, so its exact loop is unconfirmed.

[Repository](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition) · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2026 · license: GPL-2.0 · commit `dd394aa` of 2026-06-15 · [README notes](../repos/pnx-hkustgz-robomaster-2026-radar-recognition.md)

## How it runs

1. Start: `python main.py` reads `config.yaml`, or the file named in `RADAR_SINGLECAM_CONFIG`. The step order below follows the README, because the source of `main.py` was not visible.
2. Input: `hik_camera.py` wraps the Hikrobot MVS SDK. `image_control()` converts raw frames to OpenCV images. `global.camera_mode` selects `hik` or `video`; `paths.video` names the recording.
3. Detection: `detect_function.py` has `YOLOv5Detector`, used with a car model and then an armor plate model. `predict()` returns (class, [x, y, w, h], confidence). `UltralyticsDetector` runs the optional drone model.
4. Label smoothing: `class_history_smoothing.py` tracks car boxes by IoU (0.25) and votes over 10 labels with decay. A label is stable after 2 hits or one hit at 0.85 confidence. `select_unique_stable_results()` keeps one robot per label.
5. Mapping: perspective matrices saved by `calibration.py` turn image points into map points. `field_coordinates.py` then converts map pixels to field cm, with both axes reversed when `state` is `R`.
6. Filtering: `position_filters.py` builds a Kalman or sliding-window filter through `create_filter()`. `get_snapshot()` gives position, velocity and last update time. Tracks expire after 2.0 s.
7. Blind zones: `blind_zone_prediction.py` reports the measurement up to 0.4 s old, holds the last position until 1.2 s, then picks one preset point per robot from `blind_zone.points`.
8. Outpost: `outpost_status.py` measures the green ratio in a small image square once per second. 3.0 s without green means destroyed. `gateway/sentry.py` builds the message to the sentry with data ID `0x0201`.
9. Default output (`legacy_serial`): `RM_serial_py/ser_api.py` packs 24 little-endian uint16 values (48 bytes): x, y for enemy 1, 2, 3, 4, 6, 7, then the same allied slots. Missing robots are sent as 0, 0. The README gives command `0x0305`.
10. Other output (`rm2026_round`): `rm2026_protocol.py` builds frames `0x0A01` to `0x0A05` (135 bytes, nine 15-byte air payloads). In strict mode, `evaluate_rm2026_readiness()` needs every slot and the referee data to be at most 1200 ms old.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/README.md) | Pipeline, folder list, run, calibration and test commands (Chinese) |
| [`config.yaml`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/config.yaml) | All runtime settings: team color, camera, model paths, serial port, filters, blind-zone points, output mode |
| Two RM2026 Markdown files in the root | Chinese guides, by file name: switching parameters before a match, and match parameter notes. Contents not read |
| [`main.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/main.py) | Match entry point. Contents not visible for this tour |
| [`calibration.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/calibration.py) | PyQt5 tool: click matching image and map points, save two perspective matrices per team color |
| [`detect_function.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/detect_function.py) | `YOLOv5Detector` and `UltralyticsDetector` wrappers |
| [`class_history_smoothing.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/class_history_smoothing.py) | `ArmorClassHistorySmoother`: stable robot labels over time |
| [`field_coordinates.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/field_coordinates.py) | Map pixels and velocities to field cm and cm/s |
| [`position_filters.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/position_filters.py) | Kalman and sliding-window position filters |
| [`blind_zone_prediction.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/blind_zone_prediction.py) | `BlindZoneManager`: TRACKING, LOST_HOLD and GUESSING states |
| [`RM_serial_py/`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/tree/dd394aac09c36aead4c74de6426f5865786b43cd/RM_serial_py) | `ser_api.py` referee frame packing and parsing, plus send and receive examples |
| [`rm2026_protocol.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/rm2026_protocol.py) | RM2026 information round frames, readiness check, artifact files |
| [`rm2026_preflight_check.py`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/blob/dd394aac09c36aead4c74de6426f5865786b43cd/rm2026_preflight_check.py) | Pre-match check of the config and the last saved output |
| outpost_status.py and gateway/ | Outpost light detection and messages to the sentry and dart |
| uav_projection.py and uav_ground_calibration.py | Optional drone position: projects a detection down onto a hand-marked ground route |
| [`tests/`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Recognition/tree/dd394aac09c36aead4c74de6426f5865786b43cd/tests) | Unit tests for smoothing, blind zones, coordinates, filters, outpost, drone projection and both payload formats |

## To run it on your robot

- `config.yaml`: set `camera.serial_number` to your camera, or clear it to use index 0. With a wrong serial, `calibration.py` raises an error in its camera thread and keeps waiting for an image.
- `config.yaml`: set `global.state` to your own team color (`R` or `B`) before each match. It selects the calibration file, map image, enemy labels and axis direction.
- Run `calibration.py` for each color and camera position. It overwrites `arrays_test_red.npy` or `arrays_test_blue.npy`. `--state` overrides the color for this tool only.
- `config.yaml`: set `serial.port` (`/dev/ttyACM0`, 115200 baud) and tune `camera_params` (`exposure_time` 50000, `gain` 0.43) for your camera and venue light.
- `config.yaml`: set `outpost_status.roi_center` ([147, 177]) and `roi_radius_px` (12) for your view. They are image pixels, so any camera move breaks them. Check the green HSV limits too.
- `config.yaml`: replace `blind_zone.points` (field cm per robot label) and the map images in `images-2026/` when the field changes. `make_mask.py` draws a new `map_mask.jpg`.
- `models/car.engine` and `models/armor.engine` depend on the GPU, CUDA and TensorRT version. Use the `.pt` files (the default), or rebuild from `.onnx` with `onnx2engine.py`.
- Install the Hikrobot MVS SDK first. On Windows, `MvImport/MvCameraControl_class.py` loads the DLL from a fixed path under `C:\Program Files (x86)`.

## Worth reusing

- `blind_zone_prediction.py`: guesses where a lost robot went. Standard library only, with unit tests. Needs your own candidate points.
- `class_history_smoothing.py`: steadies flickering armor plate labels per car box. Standard library only, with unit tests.
- `rm2026_protocol.py`: CRC8, CRC16, `build_referee_frame()` and RM2026 information round packing. Standard library only. Its byte-match test needs a reference file that is not in the file list, so it is skipped.
- `RM_serial_py/ser_api.py`: builds and parses referee frames, including the 48-byte radar position payload. Needs only `struct`. The length check in `receive_packet()` omits the 2 command bytes.
- `outpost_status.py`: on/off detection of a colored light with a confirm time. Needs OpenCV, NumPy and the `gateway` package.
- `calibration.py`: point-clicking tool for two-layer perspective calibration. Needs PyQt5, OpenCV, NumPy, PyYAML, `hik_camera.py` and the MVS SDK.

## Watch out

- The shipped `config.yaml` fails `rm2026_preflight_check.py`: it sets `output.mode: legacy_serial`, but the check requires `rm2026_round`. The check also needs output files from an earlier run.
- `BlindZoneManager` stamps held and guessed positions with the current time and never times out a guess. Downstream age checks can treat a guess as fresh; look at `source` or `stale_age_sec` instead.
- Blind-zone score is 0.003 x direction match + 0.997 x exp(-0.01 x distance in cm). The nearest point wins at short range. Beyond about 600 cm the distance term drops below 0.003, so direction matters more.
- If no drone position is given, `rm2026_protocol.py` fills in [1400, 750] cm with age 0, so a missing drone never blocks the ready state. Drone detection and projection are both off by default.
- `uav_ground_refs_red.yaml` has no points, so `load_uav_ground_refs()` raises `ValueError` on red (it needs 4 per route). First set `uav_projection.calibration_enabled` to true and run `uav_ground_calibration.py`.
- Kalman jump rejection uses a distance limit of 100000 by default, so it rejects almost nothing. The sliding-window filter compares squared distance with its 100000 limit, about 316 units.
- Outpost logic cannot tell a blocked view from a dead light: 3.0 s without enough green in the square reports the outpost as destroyed.
- Licenses are mixed: the repository is listed as GPL-2.0, while the YOLOv5 file headers say GPL-3.0. Also, `yaml/armor.yaml` uses the training images as the validation set.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
