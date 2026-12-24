# Armor-training: YOLOv5s four-corner armor plate detector training code (season 2027)

<!-- source: https://github.com/L1124sq/Armor-training -->
<!-- section: vision/armor-detection -->
<!-- about: YOLOv5s training code that detects armor plate corners, color and class for auto-aim, with ONNX export; baseline on old 2023 plates, no dataset or weights included. -->

Training, validation and ONNX export code for an auto-aim model that finds armor plates and outputs four corners, color and class. It is an overlay on official YOLOv5 by GitHub user L1124sq (team not stated). The current model is a baseline trained on old GMaster2023 plates; no dataset or trained weights are listed.

[Repository](https://github.com/L1124sq/Armor-training) · Python · 2027 · license: AGPL-3.0 · last change 2026-11-18

## What you need

- Python with the packages in `requirements.txt` (includes onnx, onnxruntime, openvino)
- Official YOLOv5 source, cloned at a fixed commit by `setup_upstream.sh`
- Pretrained `yolov5s.pt` from the YOLOv5 v7.0 release
- GPU: batch 8 fits in 8 GB of video memory
- About 5 GB of RAM when training with `--cache`
- Your own labeled armor plate dataset
- OpenVINO for deployment (CPU inference was measured)

## Build and run

1. Run `./setup_upstream.sh` to clone official YOLOv5, check out the fixed commit and copy in the files from `overrides/`.
2. Run `pip install -r requirements.txt`.
3. Run `cd upstream`, then download `yolov5s.pt` from https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5s.pt into that folder.
4. Create `datasets/` with `images/`, `labels/`, `train.txt`, `val.txt`, `test.txt` and `data.yaml` (path, train, val, test, nc: 9, names: sentry, hero, engineer, three, four, five, outpost, base, not_armor).
5. Write one label line per plate: `class color x1 y1 x2 y2 x3 y3 x4 y4 [flag]`. Coordinates are 0 to 1: top-left, bottom-left, bottom-right, top-right. `flag=1` means the corner order is unverified.
6. Train: `python train_kpt.py --model yolov5s --weights yolov5s.pt --data datasets/data.yaml --epochs 200 --batch 8 --cache --name kpt_s`. Lower the batch if memory runs out.
7. Validate: `python val_kpt.py --weights runs/kpt_s/best.pt --data datasets/data.yaml --split val`.
8. Export: `python export_kpt_onnx.py --weights runs/kpt_s/best.pt --out runs/kpt_s/kpt_s.onnx`. The robot code loads OpenVINO `.xml/.bin` files; the README gives no command for that conversion.

## Where things are

| Path | What is there |
|---|---|
| [`setup_upstream.sh`](https://github.com/L1124sq/Armor-training/blob/main/setup_upstream.sh) | Fetches official YOLOv5 at a fixed commit and applies the overrides |
| `overrides/models/yolo.py` | `DetectKpt` head; the only upstream file that was modified |
| `overrides/models/yolov5s-kpt22.yaml` | Model configuration for the 22-channel output |
| `overrides/data/hyps/hyp.kpt22.yaml` | Training hyperparameters |
| `overrides/utils/kpt/` | Four-corner dataset and augmentation, target assignment and loss, metrics |
| `overrides/train_kpt.py` | Training script: SGD, warmup, cosine schedule, AMP, EMA, early stopping, resume |
| `overrides/val_kpt.py` | Validation script |
| `overrides/export_kpt_onnx.py` | ONNX opset 13 export with an output shape check |
| [`results/`](https://github.com/L1124sq/Armor-training/tree/main/results) | `metrics.json`, `metrics.csv` and 5 prediction images |

## Good to know

- On 579 validation images (1251 targets): F1 87.5%, median corner error 1.21 px, class accuracy 95.6%, color accuracy 98.9%. The author trusts this set more than the test set.
- On 40 test images (77 targets), F1 is 91.7% against 64.4% for the older YOLOv5n model, and median corner error 0.76 px against 2.56 px. About 42% of these images nearly duplicate training frames, so absolute values are optimistic.
- OpenVINO CPU inference in bf16 takes about 12.3 ms per image, against about 4.5 ms for the older YOLOv5n model. The CPU model is not given, so measure on your own computer.
- Training data had no sentry or not_armor samples, 2 base samples and 4 unlit plates, so the model mostly cannot recognize these. New 2027 plates or classes need new labels and fine-tuning from `best.pt`, which is not in the file list.
- Input is 1x3x640x640. Output is `[1,25200,22]`: channels 0-7 corners, 8 objectness, 9-12 color (blue, red, off, purple), 13-21 class. Corners are already decoded to pixels in the 640 image.
- Preprocessing must match training: scale the longest side to 640, place the image at the top left and pad with black. Evaluation used confidence 0.7 and NMS 0.3, which the team's robot code hard-codes in `yolov5.hpp`.
- The output fits `yolov5.cpp` in the author's 2027 auto-aim repository, which is not linked. Another team must write or adapt a parser for the 22 channels.
- The script that converts LabelMaster labels to the training format is internal and not included. Flip augmentation is left out on purpose because mirrored numbers are not valid plates.
- License is AGPL-3.0, as a YOLOv5 derivative. Tested only on GMaster match video frames; simulation, new cameras and real robots are not fully validated, and there is no ablation study.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
