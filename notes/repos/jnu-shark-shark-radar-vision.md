# SHARK Radar Vision: single-camera radar station software, Jiangnan University, RM2026

<!-- source: https://github.com/JNU-SHARK/shark-radar-vision -->
<!-- section: vision/radar -->
<!-- about: Python radar station vision from SHARK (Jiangnan University) for RM2026: one Hikrobot camera, YOLOv5 on TensorRT, two-height map projection and a Qt launcher. -->

Python software for the radar station by team SHARK (Jiangnan University, Xiake Bay Campus). One overhead industrial camera finds robots, reads armor plate numbers and outputs positions on a 2800x1500 field map. It includes calibration, a Qt launcher, recording, trained models and 11 test files.

[Repository](https://github.com/JNU-SHARK/shark-radar-vision) · Python · SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · license: MIT · last change 2026-08-13

## What you need

- Ubuntu 22.04 LTS, Python 3.10
- NVIDIA RTX GPU with `h264_nvenc` support
- CUDA 12.8, TensorRT 10.13.3.9
- PyTorch 2.11.0+cu128
- Hikrobot USB3 industrial camera, 4024x3036 (USB cameras and video/image test mode also supported)
- Hikrobot MVS SDK for Linux
- PyQt5 5.15.11
- ROS 2 Humble for the default `radio_ros` transport; not needed for `legacy_serial`

## Build and run

1. Clone the repository, create a virtual environment with `python3 -m venv .venv`, activate it, then run `pip install -r requirements.txt`.
2. Install the Hikrobot MVS SDK for Linux. The start script searches `/opt/MVS/lib`, `/opt/MVS` and `/usr/local/MVS/lib`.
3. Copy `scripts/99-hikrobot-usb.rules` to `/etc/udev/rules.d/`, then run `sudo udevadm control --reload-rules && sudo udevadm trigger`.
4. Rebuild the car and static armor engines on your own GPU with `python3 onnx2engine.py`.
5. Optional batched armor engine: `python3 scripts/build_armor_batch_engine.py --weights models/armor.pt --output models/armor_batch.engine --device 0`.
6. Run `./scripts/start_launcher.sh`. In the Qt window set the camera, recording folder and transport, then save the configuration.
7. Start calibration from the launcher. Choose your team color and click matching camera and map points for the 0 cm and 300 cm layers (6 points each by default).
8. Start the match program from the launcher. If calibration is unchanged, `python3 main.py` starts it directly with the saved files.

## Where things are

| Path | What is there |
|---|---|
| [`config.yaml`](https://github.com/JNU-SHARK/shark-radar-vision/blob/main/config.yaml) | All runtime settings: team color, thresholds, projection, filter, blind zones, camera, transport |
| [`main.py`](https://github.com/JNU-SHARK/shark-radar-vision/blob/main/main.py) | Match program with camera, map and information windows |
| [`launcher.py`](https://github.com/JNU-SHARK/shark-radar-vision/blob/main/launcher.py) | Qt launcher for settings, calibration and match start |
| [`calibration.py`](https://github.com/JNU-SHARK/shark-radar-vision/blob/main/calibration.py) | Manual two-height point calibration |
| [`detect_function.py`](https://github.com/JNU-SHARK/shark-radar-vision/blob/main/detect_function.py) | YOLOv5 inference wrapper for TensorRT |
| [`vehicle_color.py`](https://github.com/JNU-SHARK/shark-radar-vision/blob/main/vehicle_color.py) | Light bar color analysis and team color hold |
| [`tracking/`](https://github.com/JNU-SHARK/shark-radar-vision/tree/main/tracking) | Optional track-based pipeline: tracker, Kalman filter, ROI batching |
| [`referee_transport.py`](https://github.com/JNU-SHARK/shark-radar-vision/blob/main/referee_transport.py) | ROS 2 and direct serial output paths |
| [`models/`](https://github.com/JNU-SHARK/shark-radar-vision/tree/main/models) | Car and armor models as `.pt`, `.onnx` and `.engine` |
| [`images-2026/`](https://github.com/JNU-SHARK/shark-radar-vision/tree/main/images-2026) | 2026 field maps and masks |
| [`scripts/`](https://github.com/JNU-SHARK/shark-radar-vision/tree/main/scripts) | Start script, batch engine builder, USB rule, autostart installer |
| [`tests/`](https://github.com/JNU-SHARK/shark-radar-vision/tree/main/tests) | 11 pytest files that need no real camera |

## Good to know

- Detection has two stages: a 640x640 car model, then all car crops resized to 320x320 and sent to the armor model in one batch of 1 to 16. Without `armor_batch.engine` it falls back to a slower static 4x4 mosaic.
- The supplied `.engine` files are tied to the build machine's GPU and TensorRT version. Regenerate them on any other computer.
- By default vision opens no serial port. It publishes at 20 Hz to `/rm_radar_algorithm/telemetry`, and a separate radio program fuses the data and writes to the referee system at 4.8 Hz. For standalone use, set `legacy_serial`, which uses `/dev/ttyUSB0`.
- This is the `vision/` submodule of JNU-SHARK/shark-radar-system. In the full system, vision is the only source of own-robot positions and the backup for enemy positions when radio data stops.
- Map presets store only the map-side points. Image-side points must be clicked again each time the camera is set up, and a preset must match the configured point count per layer.
- `algorithm.mode` selects `legacy` (default, used in matches) or `hkust_tracker`, an optional pipeline that links detections to vehicle tracks before deciding identity.
- When an enemy enters a blind zone, the program keeps reporting preset key points for its role, such as lob shot or ore exchange spots. Review these points and the maps for a different season or field.
- The README gives no measured accuracy, frame rate or match results, and no training dataset or training steps. Detailed documents on projection, identity and blind-zone prediction are listed as unfinished.
- The README states MIT. The code builds on Ultralytics YOLOv5 and keeps upstream files in `utils/`, `models/` and `export.py`, so check the upstream license terms before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
