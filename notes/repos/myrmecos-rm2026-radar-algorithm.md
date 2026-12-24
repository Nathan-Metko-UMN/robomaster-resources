# RM2026_Radar_Algorithm: HKUST ENTERPRIZE 2025 radar station code, adapted for 2026

<!-- source: https://github.com/Myrmecos/RM2026_Radar_Algorithm -->
<!-- section: vision/radar -->
<!-- about: HKUST ENTERPRIZE's 2025 radar station code adapted for 2026: YOLOv12 car and armor plate detection, ray casting for 3D position, and Hungarian tracking at about 10 fps. -->

Radar station software that finds robots in a camera image, identifies them by armor plate and outputs 3D field positions. It is a copy of HKUST ENTERPRIZE's 2025 competition code, adapted for the 2026 field. The team behind the adaptation is not stated.

[Repository](https://github.com/Myrmecos/RM2026_Radar_Algorithm) · Python · 2026 · license: MIT · last change 2026-09-27 · **[Code tour](../code-tours/myrmecos-rm2026-radar-algorithm.md)**

## What you need

- NVIDIA GPU, RTX 3060 or better; HKUST competed with an RTX 5070 laptop
- Hikrobot MV-CS200-10UC industrial camera, 20 MP, USB 3.0 (HKUST's reference camera)
- Hikrobot MVL-KF1224M-25MP1624c lens (HKUST's reference lens)
- Ubuntu 22.04 LTS (recommended)
- Python 3.10.0, PyTorch 2.7.1+cu128
- TensorRT 10.12.0.36, onnx 1.17.0
- Ultralytics 8.3.163
- OpenCV 4.12.0, NumPy 2.1.2
- Open3D 0.19.0

## Build and run

1. Read `ReadMe_adapted.md` for the notes on the 2026 changes, then set up the environment with `docs/env.md`.
2. Edit `config/params.yaml`: camera matrix `transform.K`, distortion `transform.dist_coffs`, `mesh_path` and `keypoints`. Choose `inference_video` for a recorded video or `streaming_video` for the live camera.
3. Train the car and armor plate detectors with Ultralytics, using `config/car_training_config.yaml` and `config/armor_training_config.yaml` as references.
4. Train the armor pattern classifier: `python -m model.digit_classifier.train --dataset-path /path/to/your/dataset --batch-size 32`. Make your own train and val folders, one subfolder per class (B1, R1 and so on).
5. Convert the trained YOLO models to TensorRT: `python -m utils.convert_pt2tensorrt`.
6. Optional check of 3D positioning: set the demo values in `config/params.yaml`, then run `python -m transform.ray_renderer`. Left click casts a ray, right click draws a path.
7. Start the program: `chmod +x run_scripts/*.sh`, then `./run_scripts/run.sh`.
8. Calibrate in the user interface by marking 6 known field points (4 at minimum). The inference loop starts after calibration succeeds.

## Where things are

| Path | What is there |
|---|---|
| [`ReadMe_adapted.md`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/master/ReadMe_adapted.md) | English notes on training, setup and swapping in the 2026 field model; read this first |
| [`docs/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/master/docs) | Environment setup guide `env.md` and the HKUST 2025 radar report (PDF) |
| `config/params.yaml` | Main settings: camera, field mesh, keypoints, video or live input |
| [`main.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/master/main.py) | Program entry point |
| [`main_event_loop.py`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/blob/master/main_event_loop.py) | Main inference loop, started after calibration |
| [`model/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/master/model) | Car detector, armor plate detector and armor pattern classifier |
| `tracker/CascadeMatchTracker/` | Hungarian matching tracker, Kalman filters and position guessing for lost robots |
| [`transform/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/master/transform) | Ray casting, camera pose calibration and field keypoint files |
| [`field/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/master/field) | Field meshes and the map image for the user interface |
| [`driver/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/master/driver) | Hikrobot camera driver and referee system serial communication |
| [`interface/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/master/interface) | User interface code |
| [`train/`](https://github.com/Myrmecos/RM2026_Radar_Algorithm/tree/master/train) | Training folder; the main README does not describe it |

## Good to know

- Detection has three stages: YOLOv12-s finds cars at 1280x1280, YOLOv12-n finds armor plates at 192x192, and MobileNetV2 classifies the plate pattern at 64x64.
- Position comes from casting a ray from the camera through the pixel onto a 3D field mesh, so steps and slopes work without layered calibration. The mesh must match your field.
- HKUST reports about 10 fps on RTX 3060, RTX 4060 and RTX 5070 laptops.
- Position accuracy is worst below the opponent's high ground, where the projection is ambiguous. HKUST says tuning still brings the error there under 1.6 m.
- HKUST's 2025 results: 1618.3 s average vulnerable time per game, 1912.1 s best single game. These belong to the original code, not to this 2026 adaptation.
- The main README still describes the 2025 version and gives no 2026 test results. The repository also holds the 2026 rule manual V1.4.2 and communication protocol V1.3.0 as PDFs.
- HKUST shares 3022 car, 3504 armor plate and 3528 pattern samples through SharePoint links in the README (password 987654321). It advises adding your own labeled data.
- The README does not mention ready-to-use trained weights, so check `model/` and `runs/` or plan to train.
- MIT license. HKUST asks users to credit the ENTERPRIZE RoboMaster 2025 radar station project.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
