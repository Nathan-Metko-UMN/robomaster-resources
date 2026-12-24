# radar_26: ROS 2 radar station with camera, Livox LiDAR and SDR (team not stated)

<!-- source: https://github.com/Ruakker/radar_26 -->
<!-- section: vision/radar -->
<!-- about: ROS 2 radar station software that locates all 12 robots with a camera and Livox LiDAR, decodes radio data with an ADALM-PLUTO, and aims at drones. -->

Radar station software that estimates the positions of all 12 robots on the field, sends coordinates and double-damage decisions through the referee system, and aims a gimbal at drones. It covers detection, LiDAR, radio, referee link and UI. The README names no team; its directory tree is titled HERO_Radar.

[Repository](https://github.com/Ruakker/radar_26) · C++ · license: MIT · last change 2026-12-06

## What you need

- Ubuntu with ROS 2 Humble and colcon
- Hikrobot 20 MP industrial camera and the Hikrobot MVS SDK
- Livox LiDAR (model not stated)
- ADALM-PLUTO SDR with GNU Radio and SoapySDR / IIO
- NVIDIA GPU with CUDA and TensorRT (versions not stated)
- OpenCV 4, Eigen3, Ceres, PCL, Open3D
- Python: PyTorch, Ultralytics, PyQt5; see `src/camera_detector/requirements.txt`
- Boost.Asio and ZeroMQ
- Referee system serial link at 115200 baud; gimbal with its own MCU on a second serial link

## Build and run

1. Install ROS 2 Humble, the Hikrobot MVS SDK, CUDA, TensorRT, GNU Radio and the C++ libraries listed under needs.
2. Create a `.venv` for the Python programs `camera_detector` and `radar_ui`, using `src/camera_detector/requirements.txt`.
3. From the repository root, build the workspace: `colcon build --symlink-install`
4. Set the Python path: `export PYTHONPATH=$PWD/src:$PYTHONPATH`
5. Choose modules with the environment variables `ENABLE_AERIAL_LOCKER`, `ENABLE_CAMERA_DETECTOR`, `ENABLE_REFEREE_COMM` and `ENABLE_SDR`, and set `SDR_SIDE` to RED or BLUE.
6. Start everything in tmux, with automatic restart after a crash: `scripts/start_all`. Logs go to `~/projects/record/logs/<timestamp>/`.
7. To debug one module, run `scripts/run_aerial_locker` or `scripts/run_camera_detector`.
8. Stop everything: `scripts/stop_all`

## Where things are

| Path | What is there |
|---|---|
| `src/camera_detector/` | Python camera detection, ray casting onto the field mesh and multi-target tracking; entry point is `main.py` |
| `src/lidar_detector/` | C++ LiDAR localization, moving-object detection and offline map builder |
| `src/aerial_locker/` | C++ anti-drone auto-aim: `armor_detector`, `armor_solver`, `camera_driver`, `serial_ec` and helpers |
| `src/referee_comm/` | C++ referee system protocol, double-damage decision and coordinate distribution to teammates |
| `src/sdr/` | GNU Radio flowgraphs for the RED and BLUE sides |
| `src/radar_interfaces/` | Custom ROS 2 messages shared by the modules |
| `src/radar_ui/` | PyQt5 operator panel with field map, status display and interactive calibration |
| `src/livox_driver/` | Third-party Livox ROS 2 driver |
| [`scripts/`](https://github.com/Ruakker/radar_26/tree/main/scripts) | Start, stop, bag recording, calibration and debug scripts |
| [`colcon_defaults.yaml`](https://github.com/Ruakker/radar_26/blob/main/colcon_defaults.yaml) | Default colcon build options |
| [`CLAUDE.md`](https://github.com/Ruakker/radar_26/blob/main/CLAUDE.md) | Top-level file; contents not reviewed for this note |

## Good to know

- Camera detection has three stages: YOLO vehicle detection at 1280x1280, armor plate detection at 192x192, then MobileNetV2 number classification at 64x64 (FP16). Output is 15 classes: B, R and G groups, each with 1 to 4 and S (sentry).
- Robot positions come from casting a camera ray onto a PLY mesh of the field, so steps and slopes are handled without a flat-ground assumption. For a new season, replace the PLY file.
- Tracking uses Hungarian matching plus image-space and world-space Kalman filters over 10 robot slots. When a robot is lost, its position is guessed from its last velocity. LiDAR data overrides the camera for the drone slot.
- LiDAR localization aligns 20 accumulated frames to a prebuilt PCD map with GICP. Moving objects are found by subtracting that map; the node reports the drone position and whether the dart gate is open. Build the map first with `map_builder`.
- The SDR module demodulates 2GFSK on 3 switchable frequencies. `referee_comm` selects the frequency over ZeroMQ port 5555; information and jamming frames return on ports 5556 and 5557.
- Anti-drone aiming offers a classical light-bar detector or a YOLO-pose model. An angle-space EKF outputs gimbal commands at 250 Hz, and the serial node runs at 1 kHz. Manual control has priority over tracking, then scanning.
- Double damage is triggered by thresholds on remaining time or base health, combined with the mark count. `virtual_referee_comm_node` simulates the referee link, so the software can be tested without a real robot.
- The README gives no accuracy, range or match results, and does not say whether trained models, the field mesh or the LiDAR map are included. It has no wiring guide or detailed calibration steps.
- The team's own code is MIT. The Livox driver, Hikrobot SDK and `RefSystem_V2` are third-party parts under their own terms. The repository was created and last changed on 2026-12-06, so it shows no maintenance history.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
