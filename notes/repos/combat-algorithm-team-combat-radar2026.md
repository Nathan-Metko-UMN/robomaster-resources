# Combat_radar2026: HKUST ENTERPRIZE 2025 radar station code, repackaged for 2026

<!-- source: https://github.com/Combat-Algorithm-Team/Combat_radar2026 -->
<!-- section: vision/radar -->
<!-- about: Copy of HKUST's 2025 radar station code with Docker, WSL and training notebook files: YOLOv12 detection, plate ID reading and 3D positioning by ray casting on a field mesh. -->

Radar station software that finds robots in a camera image, identifies them, and computes their 3D field positions. Written by HKUST ENTERPRIZE for the 2025 season and copied by Combat Algorithm Team, which appears to have added container files, WSL scripts, camera checks and training notebooks.

[Repository](https://github.com/Combat-Algorithm-Team/Combat_radar2026) · Python · 2026 · license: MIT · last change 2026-01-13

## What you need

- GPU: RTX 3060 or better; RTX 3060, RTX 4060 and RTX 5070 laptops tested at about 10 fps
- Camera: Hikrobot MV-CS200-10UC, 20 MP, USB 3.0 (HKUST's setup; any high-resolution industrial camera is suggested)
- Lens: Hikrobot 25 MP, printed in the README as `MVL-KF1224M-25MP1624c`; check the part number before buying
- Competition computer: MECHREVO Jiaolong 16 Pro 2025 laptop with RTX 5070
- Ubuntu 22.04 LTS (recommended)
- Python 3.10.0, PyTorch 2.7.1+cu128, TensorRT 10.12.0.36
- Ultralytics 8.3.163, onnx 1.17.0
- OpenCV 4.12.0, NumPy 2.1.2, Open3D 0.19.0

## Build and run

1. Set up the environment by following `docs/env.md`. `dockerfile`, `dockerfile.gpu` and `.devcontainer/` are also present, but the README does not explain them.
2. Train the car and armor plate detectors through Ultralytics, using `config/car_training_config.yaml` and `config/armor_training_config.yaml` as references.
3. Train the plate ID classifier: `python -m model.digit_classifier.train --dataset-path /path/to/your/dataset --batch-size 32`. Make your own train/val split with one folder per class (B1, R1 and so on).
4. Convert the trained YOLO models to TensorRT: `python -m utils.convert_pt2tensorrt`.
5. Edit `config/params.yaml`: camera matrix, distortion, field mesh path and keypoints. Choose `inference_video` for a recorded video or `streaming_video` for the live camera.
6. Run `chmod +x run_scripts/*.sh`, then `./run_scripts/run.sh`. Inference starts after you calibrate the camera pose in the UI.
7. Optional positioning demo: `pip install open3d`, switch `config/params.yaml` to the demo values given in its comments, then run `python -m transform.ray_renderer`. Left click casts a ray, right click draws a track.

## Where things are

| Path | What is there |
|---|---|
| [`docs/`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/tree/main/docs) | Environment guide `env.md`; the README also links the HKUST 2025 radar report (PDF) here |
| `config/params.yaml` | Main configuration: camera, field mesh, keypoints, input source |
| [`main.py`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/blob/main/main.py) | Program entry point |
| [`main_event_loop.py`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/blob/main/main_event_loop.py) | Inference loop, started after calibration succeeds in the UI |
| `transform/ray_renderer.py` | Ray casting from image pixel to 3D field position, with interactive demo |
| `transform/solvepnp.py` | Camera pose calibration; field points are in `keypoint_6.txt` (national finals) and `keypoint_6_region.txt` (regional) |
| `tracker/CascadeMatchTracker/` | Combined detector, Hungarian matching tracker, Kalman filters and position guessing for unseen robots |
| [`model/`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/tree/main/model) | YOLOv12 detectors, armor plate detector and plate ID classifier with training code |
| [`driver/`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/tree/main/driver) | Hikrobot camera driver, mock camera and referee system serial communication |
| [`field/`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/tree/main/field) | 2D map image and RMUC 2025 field meshes (PLY) for the regional and national finals |
| [`colab_train.ipynb`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/blob/main/colab_train.ipynb) | Training notebook for Colab; `local_train.ipynb` is the local version |
| [`test_camera.py`](https://github.com/Combat-Algorithm-Team/Combat_radar2026/blob/main/test_camera.py) | Camera test script; `diagnose_camera.py` and `reset_camera.py` sit beside it |

## Good to know

- The README is still HKUST's 2025 text and does not list what Combat Algorithm Team changed. The listed field meshes and keypoints are for RMUC 2025, so a different field needs a new mesh and new keypoints.
- Detection has three stages: YOLOv12-s finds robots at 1280x1280, YOLOv12-n finds armor plates at 192x192, and MobileNetV2 reads the plate ID at 64x64. HKUST claims 99.99% classifier accuracy.
- Position comes from intersecting a camera ray with a 3D field mesh, so steps and slopes work without a flat-ground assumption. Calibration uses 6 points, 4 at minimum.
- Accuracy depends on the mesh, calibration and detection noise. It is worst below the opponent's high ground, where HKUST reports error under 1.6 m after tuning.
- The tracker keeps a fixed pool of 10 robot slots, matches with the Hungarian algorithm, and uses a constant-velocity Kalman filter to predict through short occlusions.
- HKUST reports, for its 2025 matches, an average of 1618.3 s of total vulnerability time per game, a best game of 1912.1 s, and 420.2 extra damage. These are not results from Combat Algorithm Team.
- HKUST's datasets are on SharePoint, password 987654321: 3022 robot, 3504 armor plate and 3528 plate ID samples. HKUST advises adding your own labeled data. The links were not checked.
- The README does not mention ready-made model weights, so plan on training. It also gives no instructions for the WSL scripts `run_wslg.sh` and `run_vcxsrv.sh`.
- MIT license. HKUST asks users to credit the HKUST ENTERPRIZE RoboMaster 2025 radar project as the source.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
