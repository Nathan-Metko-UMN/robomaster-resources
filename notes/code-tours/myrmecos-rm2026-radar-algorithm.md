# Code tour: RM2026 Radar Algorithm: radar station code, HKUST ENTERPRIZE 2025, edited for 2026

<!-- source: https://github.com/Myrmecos/RM2026_Radar_Algorithm -->
<!-- section: vision/radar -->
<!-- about: HKUST's 2025 radar station code edited for the 2026 field: YOLO car and armor plate detection, ray casting to 3D, tracking of 10 robots, and referee system output. -->

Python program for the radar station PC (Ubuntu 22.04, NVIDIA GPU). One camera finds robots, ray casting onto a field mesh gives positions, and results go to the referee system by serial. The full pipeline is present, but the default config runs a video file and no weights folder is listed.

[Repository](https://github.com/Myrmecos/RM2026_Radar_Algorithm) · 2026 · license: MIT · commit `db88b4d` of 2026-05-19 · [README notes](../repos/myrmecos-rm2026-radar-algorithm.md)

## How it runs

1. Start: `main.py` takes `--config` and `--device_config`, calls `rclpy.init()`, then picks `mock_hik.py` (video file) or `hik.py` (Hikvision camera) in `driver/hik_camera/` according to `debug.inference_video`.
2. Referee link: `RefereeCommManager` in `driver/referee/referee_comm.py` opens the serial port at 115200 baud. Threads receive frames and send messages. `ROBOT_DATA` (0x0201) sets the team colour: robot ID below 100 is red.
3. Setup: `MainEventLoop` in `main_event_loop.py` builds `PixelToWorld` and `CascadeMatchTracker`, then runs `warmup(warmup_num=20)`. `launch()` in `interface/core.py` opens the GUI.
4. Calibration: per the README, the user marks field points in the GUI and the loop then starts. `PnPSolver.solve()` in `transform/solvepnp.py` gives camera R and t; `set_calibrated_param()` passes them to the tracker.
5. Car detection: `PredictorWithTracker` in `model/yolov12/predictor_with_tracker.py` resizes the frame to 1280x1280 and runs YOLO with BoT-SORT, which gives each car box a `bot_id`.
6. Armor plates: `TwoStepArmorDetectorClassifier` in `model/armor_detector.py` finds one plate per car crop at 192 px, then a MobileNet on 64 px crops reads the pattern (1, 2, 3, 4, S, Q). Q is the outpost and is skipped.
7. Position: `xyxy2pos3d()` in `tracker/CascadeMatchTracker/detector.py` sends the bottom centre of the car box to `pixel_to_world()` in `transform/ray_renderer.py`. `solidwork2uwb()` converts the result to field coordinates.
8. Tracking: `tracker/CascadeMatchTracker/tracker.py` matches detections to 10 fixed robot slots with the Hungarian method. Slots move through INACTIVE, TENTATIVE, CONFIRMED and LOST, with Kalman filters for box and 2D position.
9. Lost robots: `PointGuesser` in `tracker/CascadeMatchTracker/guess_pts.py` picks a preset point from `config/guess_pts.yaml`, scored by distance and direction of travel. `main_event_loop.py` reports it as a valid position.
10. Output: `main_event_loop.py` packs `Radar2ClientMessage` (cm, 0 if unknown) and `Radar2SentryMessage` (m, -8888 if unknown). `message_daemon()` in `referee_comm.py` sends them and the double-vulnerability request.

## Read in this order

| File | What is there |
|---|---|
| [`config/params.yaml`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/config/params.yaml) | Main settings: weights, thresholds, camera matrix, field mesh, keypoints, serial port, video or live camera |
| [`main.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/main.py) | Entry point: arguments, camera, referee link, event loop, GUI |
| [`main_event_loop.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/main_event_loop.py) | `MainEventLoop`: main loop and packing of messages for the operator map and the sentry |
| [`tracker/CascadeMatchTracker/detector.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/tracker/CascadeMatchTracker/detector.py) | `BaseDetector`: car boxes, armor plate crops, 3D position for each car |
| [`tracker/CascadeMatchTracker/tracker.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/tracker/CascadeMatchTracker/tracker.py) | `CascadeMatchTracker`: match score, Hungarian matching, track states, thresholds |
| [`tracker/CascadeMatchTracker/type.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/tracker/CascadeMatchTracker/type.py) | `SingleDetectionResult`, `BotIdTrack` (class history), `TrackingState` (one per robot) |
| [`tracker/CascadeMatchTracker/kalman.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/tracker/CascadeMatchTracker/kalman.py) | Kalman filters for image boxes and 2D field position |
| [`tracker/CascadeMatchTracker/guess_pts.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/tracker/CascadeMatchTracker/guess_pts.py) | `PointGuesser`: likely position of a lost robot; points are in `config/guess_pts.yaml` |
| [`transform/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/transform) | Ray casting (`ray_renderer.py`), camera pose (`solvepnp.py`), field frame conversion (`solidwork2uwb.py`), keypoint files |
| [`model/armor_detector.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/model/armor_detector.py) | Two-step detector (used) and older three-step detector for plate, colour and number |
| [`model/yolov12/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/model/yolov12) | Ultralytics wrappers, with and without built-in tracking |
| [`model/digit_classifier/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/model/digit_classifier) | Armor pattern classifier: dataset builder, training, prediction |
| [`driver/referee/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/driver/referee) | Serial link, CRC, message definitions (`serial_protocol.py`), send schedule (`referee_comm.py`) |
| [`driver/hik_camera/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/driver/hik_camera) | Hikvision camera driver and `mock_hik.py` for video files |
| [`interface/core.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/db88b4dc1f91bebbcf0948fb8457ee2e7a171e36/interface/core.py) | GUI and calibration; source not shown for this tour |
| train/, training_data/ | YOLO training scripts (`armor_train.py` starts from `yolov8n.pt`, not YOLOv12) and the car and armor datasets |

## To run it on your robot

- Camera: in `config/params.yaml` replace `transform.K` and `dist_coeffs`. The current values are the demo camera (focal length 2500 px, zero distortion). HKUST's real 2025 camera values are in `config/params_old.yaml`.
- Live input: in `config/params.yaml` set `debug.inference_video` to false for the real camera, or point `video_source` to your own file. Camera driver settings are in `config/device.yaml`.
- Field: set `mesh_path` and `keypoints` in `config/params.yaml` as a matching pair. The 2026 mesh now uses `keypoint_6.txt`, the README's 2025 nationals file, so check the points. The GUI map image is hardcoded in `interface/core.py`.
- Lost-robot points: rewrite `config/guess_pts.yaml` for the current field (28 x 15 m, mirrored about (14, 7.5) for blue). `guess_pts.py` names slots 0-4 as red, but the tracker uses 0-4 for blue, so check which points each robot gets.
- Serial port: set `referee.port` in `config/params.yaml` (now `/dev/ttyUSB0`) and keep 115200 baud.
- Referee protocol: compare message IDs and structs in `driver/referee/serial_protocol.py` with the current season's protocol manual. The sentry must also handle the team-defined sub-commands 0x0233 and 0x0222.
- Paths: change `recording_save_root_dir` in `driver/referee/serial_comm.py` and `path` in both dataset `config.yaml` files; they point to the author's home folder. The log folder is made at start-up, so an unwritable path stops the program.
- Weights: supply `weights/car.engine`, `weights/armor.engine` and `weights/armor_pattern.pth`. `utils/convert_pt2tensorrt.py` converts YOLO `.pt` files to TensorRT.

## Worth reusing

- `driver/referee/crc.py`: CRC8 and CRC16 for referee system frames, in plain Python with no dependencies.
- `driver/referee/serial_comm.py`: serial receiver with port scan, reconnect and frame logs. Needs `pyserial`, `rclpy`, `crc.py`, `serial_protocol.py` and `usb.py`.
- `transform/ray_renderer.py`: pixel to 3D field position by ray casting. Needs a field mesh, camera matrix and pose; the README demo needs Open3D.
- `tracker/CascadeMatchTracker/`: tracker with fixed robot slots. Needs `filterpy`, `scipy`, `solidwork2uwb.py` and car track IDs. It inherits `BaseDetector`, so other detectors need a new base class.
- `training_data/`: YOLO-format labels for a car dataset (1 class) and an armor dataset (disabled, red, blue). The file tree shows no `train/images` folder, which the configs expect, so find the images first.
- `tracker/CascadeMatchTracker/guess_pts.py`: small scorer that picks a likely point for a lost robot. Needs only PyYAML, a point list and a 2D Kalman state.

## Watch out

- Likely bug: when the team is blue, `pack_radar2clientmsg()` in `main_event_loop.py` swaps ally and opponent for engineer, infantry and sentry but not for the hero. The two hero positions go out reversed.
- Check colours: the armor dataset has 1 = red, 2 = blue, but `TwoStepArmorDetectorClassifier` maps 1 to the B slots and 2 to the R slots. Weights trained on this dataset may label teams the wrong way round.
- `MainEventLoop` always reads `config/params.yaml`, even if `--config` names another file. The camera, serial port and GUI would then use different settings from the tracker.
- If a ray misses the mesh, `xyxy2pos3d()` returns (0, 0, 0) and the code treats it as a real position. If camera frames stop, `message_daemon()` keeps sending the last positions.
- If the set port fails, `serial_comm.py` takes the first scanned serial port it can open, without checking for referee data. An unknown team colour is handled as red.
- `message_daemon()` has 5 of 7 slots, 0.13 s apart, for the operator map: up to about 5.5 Hz. The code comment for 0x0305 gives a 5 Hz limit. Drone fields exist but are never filled.
- `BotIdMatchTracker` cannot be used: `botidtracker.py` is not in the tracker folder. `PnPSolver.solve()` is defined twice and the later one, without point matching, wins, so click points in file order.
- ROS 2 (`rclpy`) is required but missing from the README's core dependency list. `main_event_loop.py` adds the YOLOv5 path one folder too high, so `from models.common` may fail unless `PYTHONPATH` is set. Training configs carry an AGPL-3.0 header.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
