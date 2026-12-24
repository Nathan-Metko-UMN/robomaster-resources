# GMaster 2023 YOLOv7 keypoint training code for armor plates and power rune (XJTLU)

<!-- source: https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023 -->
<!-- section: vision/armor-detection -->
<!-- about: YOLOv7-based training, export and OpenVINO inference code for 4-point armor plate, 5-point power rune and vision marker models by GMaster (XJTLU), 2023 season, archived. -->

YOLOv7-based code from team GMaster (Xi'an Jiaotong-Liverpool University) for auto-aim vision: a 4-point armor plate model, a 5-point power rune model and a vision marker detector. It covers label conversion, training, ONNX export and a simple C++ OpenVINO inference example. Archived after the 2023 season.

[Repository](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023) · Python · GMaster (Xi'an Jiaotong-Liverpool University) · 2023 · license: Apache-2.0 · last change 2023-08-30 · **[Code tour](../code-tours/zrzrzrzrzrzrzr-yolo-of-robomaster-keypoints-detection-2023.md)**

## What you need

- Training PC as used by the team: Ubuntu 20.04.5, 8 x NVIDIA A5000, 80 GB RAM
- Training software: CUDA 11.3, PyTorch 1.11.0, Python 3.8.6, ONNX 1.13.0
- Inference PC as used by the team: 11th gen Intel NUC (11350H, Xe integrated graphics), 8 GB RAM
- Inference software: Ubuntu 20.04.5, OpenVINO 2022.2, Python 3.10.8, ONNX 1.15.0
- Build tools: gcc/g++ 9.4.0, cmake 3.16.3 (inference PC)
- Labeling tools: labelImg for boxes, plus Labelme or LabelRoboMaster for corner points
- Starting weights `yolov7.pt`

## Build and run

1. Label boxes with labelImg in YOLO format, then label the corners with Labelme in this order: top left, bottom left, bottom right, top right, plus the R center mark for the rune.
2. Convert Labelme JSON with `pre-processing_script/change_json.py`, then merge box and corner files with `pre-processing_script/move_label.py`. LabelRoboMaster output only needs the merge step.
3. Put pictures in `images` and same-named text files in `labels`. Label line: class, box x y w h, then corner x y pairs, normalized (13 values for armor, 15 for rune). Split 8:1:1 into training, validation and test sets.
4. Train on one GPU: `python train.py --workers 8 --device 0 --batch-size 32 --data data/armor/armor_detect.yaml --img 640 640 --cfg cfg/armor/yolov8-0.5-SimAM-armor.yaml --weights 'yolov7.pt' --name yolov7 --hyp data/hyp.armor.yaml`
5. Test on a video or image: `python detect.py --weights yolov7_armor.pt --conf 0.25 --img-size 640 --source yourvideo.mp4`
6. Export to ONNX (the example uses 416, not the training size 640): `python export.py --weights yolov7_armor.pt --simplify --iou-thres 0.65 --conf-thres 0.7 --img-size 416 416 --max-wh 416`
7. Convert to OpenVINO: `mo --input_model /path/to/your_models.onnx --output_dir /path/to/out_dir`. Keep the xml, bin and mapping files in one folder.
8. Connect the converted model to the example in `C++_inference_openvino_kpt/`. If the image size changes, update size and anchors in the C++ code; `pre-processing_script/change_anchor.py` handles the anchors.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/main/README.md) | Label format, class tables, and training and export commands (Chinese) |
| [`train.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/main/train.py) | Training entry point for one or several GPUs |
| [`detect.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/main/detect.py) | Runs a trained model on images or video |
| [`export.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/main/export.py) | ONNX export; README lists versions 12 to 15 as supported |
| [`cfg/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/main/cfg) | Network definitions, including `cfg/armor/yolov8-0.5-SimAM-armor.yaml` |
| [`data/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/main/data) | Dataset and hyperparameter files, including `data/armor/armor_detect.yaml` and `data/hyp.armor.yaml` |
| [`pre-processing_script/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/main/pre-processing_script) | Scripts to convert and merge labels, reorder classes and change anchors |
| [`C++_inference_openvino_kpt/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/main/C%2B%2B_inference_openvino_kpt) | Basic C++ keypoint inference with OpenVINO on x86 |
| [`DH_camera_read/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/main/DH_camera_read) | Not explained in the README; the name suggests camera reading code |
| [`models/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/main/models) | Model code |
| [`requirements.txt`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/main/requirements.txt) | Python packages |

## Good to know

- The armor model has 14 classes: plates 1 to 5, outpost and sentry, each in blue (0 to 6) and red (7 to 13). If your dataset has another order, use the relabeling script, which the README calls `pre-processing_script/change_change_label.py`.
- The rune model has 4 classes: blade to hit and blade already hit, for red (0, 1) and blue (2, 3). The marker model has 4 classes: boards A and D, for blue (0, 1) and red (2, 3); it was trained on 2,000 images.
- The rune dataset of about 3,000 images is on Baidu Pan: https://pan.baidu.com/s/1ayRI1MMw40ae4kuFZCXK_Q?pwd=XPGM (code XPGM).
- The README gives about 20,500 armor images in total, but no armor dataset link appears in the text. It says the 4-point set is small because of limited labeling time; the YOLO-format set should be used for class and box only.
- Vertical and horizontal flip augmentation is turned off. Other YOLOv7 training settings are mostly unchanged, apart from some preprocessing values.
- The README reports no accuracy, frame rate or latency. It does not say where to get the trained `yolov7_armor.pt`, so plan to train your own model.
- The C++ code does simple inference only and must be integrated into your own project. The main README has no C++ build steps and points to README files for each function.
- The multi-GPU command in the README has `-cfg` where the single-GPU command has `--cfg`. Check this if the command fails.
- Apache-2.0 license. The author has retired from the team and no longer maintains the code. The `only-detect` branch holds detection-only code; radar station detection is in a separate repository by the same author.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
