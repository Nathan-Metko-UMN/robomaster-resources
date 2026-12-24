# 2024-zhuxi-radar-test: rework of HUST's 2024 radar station that runs without hardware

<!-- source: https://github.com/GenTiCc/2024-zhuxi-radar-test -->
<!-- section: vision/radar -->
<!-- about: Python rework of HUST's 2024 radar station with YOLOv8, LiDAR positioning, bug fixes, 38 tests and offline replay; not tested on real hardware. -->

Radar station software that finds robots with three YOLOv8 stages, locates them with LiDAR points and reports to the referee system over serial. GitHub user GenTiCc reworked it from HUSTLYRM/Hust-Radar-2024. It runs offline on video; real camera, LiDAR and serial use is untested.

[Repository](https://github.com/GenTiCc/2024-zhuxi-radar-test) · Python · 2024 · license: AGPL-3.0 · last change 2026-12-17

## What you need

- Python 3.10 or 3.11 (checked on 3.11), Windows 10/11 or Linux
- NVIDIA GPU with CUDA recommended; CPU only for debugging. Tested on MX350 2 GB with torch 2.5.1+cu118
- PyPI `ultralytics==8.1.9`, plus NumPy, OpenCV, SciPy, scikit-learn, PySerial, Shapely, ruamel.yaml
- Three weight files (`stage_one.pt`, `stage_two.pt`, `stage_three.pt`), downloaded by script
- Live use: Hikvision industrial camera with the MVS SDK
- Live use: Livox LiDAR with its ROS driver
- Live use: USB-to-serial link to the referee system
- Optional: `open3d` for the point cloud benchmark, `rosbags` to convert ROS1 bags

## Build and run

1. Clone the repository, create a virtual environment, and install PyTorch for your CUDA version, e.g. `pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118`.
2. Run `pip install -r requirements.txt`. Optionally run `pip install -e .` to get the `zhuxi-radar` command.
3. Run `python scripts/download_weights.py` to fetch the weights into `weights/` and check their SHA256. Set `HTTPS_PROXY` if you need a proxy.
4. Self-check: `python -m unittest discover -s tests` (38 tests expected), then `python scripts/run_smoke_test.py` (should print PASS).
5. Offline video: set `runtime.video_path` in `configs/main_config.yaml` or pass `--video`, then run `python main.py --comm-off --lidar none --headless --no-debug --max-frames 100`.
6. Point cloud replay: run `python scripts/rosbag_to_npy.py --bag your.bag --topic /livox/lidar --out data/frame.npy`, set `lidar.source: replay` and `lidar.replay_path`, then run `python main.py --comm-off --headless`.
7. Live setup: set `runtime.mode: camera`, the `camera` login fields, `lidar.source: ros`, `communication.enabled: true` and `communication.port`. Calibrate camera to LiDAR and the four field points.
8. Live start: run `python main.py`. For the first test, use a static daytime scene with `--no-debug --max-frames 20`.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/GenTiCc/2024-zhuxi-radar-test/blob/main/main.py) | Entry point: single-threaded main loop with selectable data sources |
| [`pipeline/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/pipeline) | Main chain from image to serial report, config loading, drawing |
| [`configs/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/configs) | YAML files: `main_config.yaml`, detector, tracker, camera, and `converter_config.yaml` for calibration |
| [`detect/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/detect) | Three-stage detection, tracking, ROI cropping, Hikvision image capture |
| [`Lidar/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/Lidar) | Point cloud input (Livox ROS, replay or none) and coordinate projection |
| [`Car/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/Car) | Vehicle management, alpha-beta position filter, jump gate, speed estimate |
| [`communication/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/communication) | Referee system frame parsing, serial transport and dry-run mode |
| [`Tools/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/Tools) | Geometry, clustering, fusion, minimap and calibration tools |
| [`scripts/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/scripts) | Weight download, smoke test, detector benchmark, ROS bag conversion |
| [`tests/`](https://github.com/GenTiCc/2024-zhuxi-radar-test/tree/main/tests) | 38 unit and integration tests |
| `docs/CHANGELOG.md` | Full list of changes from upstream, including the 20 bug fixes |
| [`NOTICE.md`](https://github.com/GenTiCc/2024-zhuxi-radar-test/blob/main/NOTICE.md) | Source and copyright statement for the upstream project |

## Good to know

- Not tested on real hardware: camera capture, Livox ROS callback, serial timing and field calibration accuracy. The author had none of these devices. The ROS bag converter only passed a syntax check.
- Detection accuracy is unknown. The author had no labeled match video, so there is no mAP or robot number accuracy.
- Vision time on an MX350 2 GB: 34.4 ms median for stage one; 208.3 ms for stages two and three on 6 ROIs at 640 px, or 81.4 ms at 320 px (all FP16). Check number recognition before using 320 px.
- CPU point cloud time against the upstream method: slower at 15k points (2.81 vs 1.72 ms), 2.1 times faster at 120k (21.64 vs 46.51 ms). The largest position difference between the two was 0.91 cm.
- Listed fixes include wrong enemy HP offsets, use of frames that failed CRC, a filter that ran several times per frame, busy-waiting in the communication thread, and no reconnect after a serial timeout.
- The main chain no longer needs CuPy, Open3D or ROS. ROS is still needed for live Livox input. If the serial port fails to open, the program switches to dry-run mode, so check the log before a match.
- For another setup, redo the camera-to-LiDAR and field calibration; the supplied values are upstream defaults. Without a field calibration file, offline video runs in detection-only mode.
- Weights are not in the repository. They come from the upstream GitHub repository, so if upstream moves them you must place the three `.pt` files in `weights/` by hand.
- Released under AGPL-3.0. The README says upstream has no license file of its own, only an AGPL-3.0 Ultralytics fork inside it. The author asks reusers to credit both repositories.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
