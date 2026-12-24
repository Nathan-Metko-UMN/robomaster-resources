# ArmorNet: rotated-box armor plate detection with YOLO11-OBB, PHOENIX (Hangzhou Dianzi)

<!-- source: https://github.com/LIN-LOUIS/hdu_rm_ArmorNet -->
<!-- section: vision/armor-detection -->
<!-- about: YOLO11-OBB source tree adapted to detect tilted armor plates, with a digit classifier and export code, but no usage steps or measured results. -->

A modified Ultralytics YOLO11 source tree for detecting tilted armor plates as oriented boxes, for auto-aim vision. It adds a digit classifier and test scripts. This is a fork of the HDU-PHOENIX team repository. The README lists features and folders but gives no usage steps or results.

[Repository](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet) · Python · PHOENIX (Hangzhou Dianzi University) · license: MIT (README badge only) · last change 2026-01-24

## What you need

- Python; the committed cache files come from CPython 3.10
- Python packages listed in `requirements.txt`; the README names torch, opencv-python, ultralytics and openvino, without versions
- Optional inference backends: OpenVINO, TensorRT or Triton; a Triton C++ example is in `ultralytics-obb/examples/YOLO11-Triton-CPP/`
- Target computers named in the README: Jetson or an industrial PC, no model given

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/readme.md) | Project overview in Chinese with an annotated folder tree |
| [`requirements.txt`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/requirements.txt) | Python dependency list |
| [`yolo11n-obb.pt`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/yolo11n-obb.pt) | YOLO11 oriented-box model weights; a file of the same name is in `ultralytics-obb/test/` |
| [`ultralytics-obb/cfg/armor_obb.yaml`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/ultralytics-obb/cfg/armor_obb.yaml) | Armor plate configuration, by its name for the OBB model or dataset |
| [`ultralytics-obb/main.py`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/ultralytics-obb/main.py) | Main script; the README calls it the future single entry point |
| [`ultralytics-obb/ultralytics/models/yolo/obb/`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/tree/main/ultralytics-obb/ultralytics/models/yolo/obb) | Oriented-box train, predict and validate code, plus `predict_dual.py`, which is not in the README |
| [`ultralytics-obb/ultralytics/models/digit_classifier.py`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/ultralytics-obb/ultralytics/models/digit_classifier.py) | Digit classifier code added to the Ultralytics tree |
| [`ultralytics-obb/digit_classifier.pt`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/ultralytics-obb/digit_classifier.pt) | Digit classifier weight file |
| [`ultralytics-obb/tools/`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/tree/main/ultralytics-obb/tools) | `make_digits_dataset.py` and `make_digits_from_gt.py`, by name for building the digit dataset |
| [`ultralytics-obb/test/`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/tree/main/ultralytics-obb/test) | Test scripts, by name for region crops, digits and a dual step |
| [`ultralytics-obb/ultralytics/engine/exporter.py`](https://github.com/LIN-LOUIS/hdu_rm_ArmorNet/blob/main/ultralytics-obb/ultralytics/engine/exporter.py) | Model export to ONNX, TensorRT and OpenVINO |
| images/, runs/ | 1501 files in `images/` and an output folder `runs/`; the README describes neither |

## Good to know

- The README has no install, training, inference or export commands. Start from `requirements.txt`, `ultralytics-obb/main.py` and the scripts in `ultralytics-obb/test/`.
- Real-time operation is claimed, but no frame rate, latency, accuracy or test hardware is given.
- `yolo11n-obb.pt` has the same name as the stock Ultralytics weight file. The README does not say it was trained on armor plates, so check its class names before relying on it.
- The digit classifier, `predict_dual.py` and the digit dataset tools are not explained in the README. File names suggest a second stage that reads the number on a detected plate.
- The README tree does not match the files: it shows `requirements.core.txt` and a top-level `main.py`, but the repository has `requirements.txt` and `ultralytics-obb/main.py`.
- Most of the code is the general Ultralytics framework, including segmentation, pose, SAM and RT-DETR modules that armor detection does not need.
- The README describes detection only. It mentions no camera driver, pose solving, target prediction or serial link to an embedded controller, so plan to supply those parts.
- No license is stated for this repository. Check the terms of the bundled Ultralytics code and ask the authors before reusing it.
- This is a personal fork with 0 stars, last changed 2026-01-24. Compare it with the HDU-PHOENIX team repository before choosing one.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
