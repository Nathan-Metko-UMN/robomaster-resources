# Storm Energy: YOLOv8s-Pose power rune corner detector with INT8 OpenVINO (2026)

<!-- source: https://github.com/Wenyu2405/Storm_Energy_RM -->
<!-- section: vision/deployment -->
<!-- about: Python scripts to train a YOLOv8s-Pose power rune model with 8 corner points, quantize it to INT8 and run it in OpenVINO; no dataset or weights listed. -->

Python scripts that train and run a YOLOv8s-Pose model for the power rune. It finds the fan blade to hit and the center R mark, plus 8 corner points for a later PnP pose solve. Covers label conversion, training, INT8 quantization and video tests. No PnP, aiming or robot code. Team not stated.

[Repository](https://github.com/Wenyu2405/Storm_Energy_RM) · Python · 2026 · license: MIT · last change 2026-07-23

## What you need

- Ubuntu 22.04 (author's system)
- Python 3.10
- PyTorch 2.6.0 with CUDA 12.4 (as written in the README)
- Ultralytics 8.3.85
- OpenVINO 2024.6.0
- NNCF for INT8 quantization
- opencv-python and numpy
- Training GPU used by the author: NVIDIA RTX 4050 Laptop, 6 GB
- Inference CPU used by the author: Intel Core i5-13500H

## Build and run

1. Install packages: `pip install ultralytics`, `pip install openvino==2024.6.0`, `pip install nncf`. The README lists Ultralytics 8.3.85, so pin that version to match.
2. Supply your own labeled images. The README expects `pic/` for images, `good/` for new labels and `good_old/` for old labels. Edit the path variables at the top of each script.
3. Convert labels to YOLO pose format with `python3 Aconvert_to_yolo_pose.py`. Then check them visually with `python3 check_labels.py` (optional).
4. Train and export the OpenVINO FP16 model with `python3 train.py`.
5. Quantize to INT8 with `python3 quantize.py`.
6. Copy `metadata.yaml` from `best_openvino_model/` to `best_int8_openvino_model/`, both under `runs/power_rune/train_v3_no_rotation/weights/`. Without it Ultralytics does not recognize a pose model.
7. Compare FP16 and INT8 accuracy and speed with `python3 deploy.py`.
8. Run on a video and draw boxes, classes and corners with `python3 infer_openvino_video.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/README.md) | Chinese README: changes from the old version, model parameters, results, workflow and thresholds |
| [`Aconvert_to_yolo_pose.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/Aconvert_to_yolo_pose.py) | Converts raw labels to YOLO pose format with clockwise corners; `REMAP_OLD` renumbers corners of the old dataset |
| [`convert_to_yolo_pose.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/convert_to_yolo_pose.py) | Counterclockwise version of the corner conversion |
| [`check_labels.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/check_labels.py) | Draws labels on images so they can be checked |
| [`train.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/train.py) | Training and OpenVINO export |
| [`quantize.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/quantize.py) | INT8 quantization with NNCF |
| [`deploy.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/deploy.py) | Accuracy and speed comparison of FP16 and INT8 |
| [`infer_openvino_video.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/infer_openvino_video.py) | Frame-by-frame video inference with the native OpenVINO API and drawn corners |
| [`infer_openvino.py`](https://github.com/Wenyu2405/Storm_Energy_RM/blob/main/infer_openvino.py) | OpenVINO inference script; listed in the repository but not described in the README |

## Good to know

- The file list shows no dataset, images or trained weights, although the README shows `good/`, `good_old/` and `pic/` folders. You must collect and label your own data before anything runs.
- Accuracy on 198 validation images (396 instances), FP16 to INT8: box mAP50 0.9950 to 0.9933, box mAP50-95 0.9428 to 0.7168, pose mAP50 for the `box` class 0.995 for both.
- The author warns that validation data closely resembles training data, so the near-perfect scores may not hold on a robot. Judge it on real video.
- Speed on an i5-13500H: about 60 ms per image for FP16 (22 MB) and 26 ms for INT8 (11 MB). Video at 1280x1024 through the native OpenVINO API takes about 13 ms per frame, or 77 FPS.
- Input is 480x480. Output is (1, 30, N): 4 box values, 2 classes, and x, y, confidence for 8 corners. Corner confidence already has sigmoid applied. Post-processing maps corners back to original image pixels.
- Classes are `box` (blade waiting to be activated) and `R` (center mark). Older 3-class models with 31 output channels do not work with this code; retrain and quantize again.
- Suggested thresholds: `CONF_THRESH` 0.25, `R_CONF_THRESH` 0.6, `KCONF_THRESH` 0.3. A box threshold near 0.5 misses frames and makes the drawn boxes flicker.
- There is no smoothing between frames. Corner filtering, PnP, rotation prediction and gimbal control are left to your own code.
- MIT license. The GitHub description says YOLO11, but the README says YOLOv8s-Pose throughout; check `train.py` for the base model actually used.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
