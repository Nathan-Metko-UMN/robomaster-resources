# JLU-wind: YOLOv5-6.0 power rune 5-keypoint detector, working repo (2023)

<!-- source: https://github.com/changshanzhao/JLU-wind -->
<!-- section: vision/energy-rune -->
<!-- about: YOLOv5-6.0 keypoint network adapted from an SJTU armor plate model to detect 5 points on the power rune, with training scripts and data folders but no rune documentation. -->

Python training and export code that adapts a 4-corner armor plate keypoint network, credited to SJTU, to find 5 keypoints on the power rune. One author's 2023 working copy, about 2 GB, which the author calls a junk heap with many unused files. The README documents only the armor plate version.

[Repository](https://github.com/changshanzhao/JLU-wind) · Python · 2023 · license: GPL-3.0 · last change 2023-08-19

## What you need

- Python 3.6.0 or newer (from the stock YOLOv5 README text)
- PyTorch 1.7 or newer (same source)
- Packages in `requirements.txt`
- GPU with enough memory for the batch size; the README example uses batch 16 at 640 px
- COCO `unlabeled2017` images as negative samples (used in the example training command)
- OpenVINO or TensorRT for deployment
- NVIDIA AGX or NX for the README's speed figures; NX needs power mode 8 (flash version 4.6.2+)

## Build and run

1. Clone the repository (about 2 GB) and run `pip install -r requirements.txt`.
2. Write a dataset yaml with `train`, `val`, `nc`, `np`, `colors`, `tags` and `names`. The README example is for armor plates: `np: 4`, 4 colors, 9 tags, 36 classes. No rune example is given.
3. Train: `python3 train.py --weights '' --cfg models/yolov5s.yaml --data <dataset.yaml> --hyp data/RM.armor.yaml --epochs 500 --batch-size 16 --img-size 640 --noval --adam --workers 16 --negative-path <COCO folder>`.
4. Test on images or video: `python3 detect.py --weights runs/train/exp/weights/best.pt --source <path> --img-size 640 --view-img`.
5. Export: `python3 models/export.py --weights runs/train/exp/weights/best.pt --img-size 384 640`. The file list shows `export.py` at the top level, so check which path works.
6. Export writes two ONNX files: `*_trt.onnx` for TensorRT and `*_cv.onnx` for OpenVINO. The README advises simplifying them with onnx-simplify before deployment.
7. Skip `cut.py`. The README marks it as deprecated because output size is now set in the dataset yaml.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/changshanzhao/JLU-wind/blob/main/README.md) | Armor network change log, dataset yaml and commands in Chinese, then the stock YOLOv5 README |
| [`train.py`](https://github.com/changshanzhao/JLU-wind/blob/main/train.py) | Training script |
| [`detect.py`](https://github.com/changshanzhao/JLU-wind/blob/main/detect.py) | Inference on images or video |
| [`export.py`](https://github.com/changshanzhao/JLU-wind/blob/main/export.py) | ONNX export for TensorRT and OpenVINO |
| [`models/`](https://github.com/changshanzhao/JLU-wind/tree/main/models) | Network definitions; the README places the modified `Detect` class in `yolo.py` here |
| [`data/`](https://github.com/changshanzhao/JLU-wind/tree/main/data) | Configuration files; the README's training command uses `RM.armor.yaml` from here |
| [`wind-data-keypoint5/`](https://github.com/changshanzhao/JLU-wind/tree/main/wind-data-keypoint5) | Rune data folder, 5-point version by its name |
| [`wind-data-keypiont4/`](https://github.com/changshanzhao/JLU-wind/tree/main/wind-data-keypiont4) | Rune data folder, 4-point version by its name (spelling as in the repository) |
| [`keypoint_5to4.py`](https://github.com/changshanzhao/JLU-wind/blob/main/keypoint_5to4.py) | By its name, converts 5-point labels to 4-point |
| [`neg/`](https://github.com/changshanzhao/JLU-wind/tree/main/neg) | Probably negative sample images, judging by the name |
| [`runs/`](https://github.com/changshanzhao/JLU-wind/tree/main/runs) | YOLOv5 output folder; the README's commands read trained weights from here |

## Good to know

- The README never describes the rune changes: no 5-point label order, rune class list, dataset size or accuracy. Expect to read the code and data folders to learn them.
- Armor design: targets are 4 corner points instead of a box, with a modified loss and data loader. Color and tag are classified separately.
- `val.py` was not adapted to the 4-point model, so the README trains with `--noval`. You need your own accuracy check.
- The README reports a stable 100 fps on AGX and NX with the YOLOv5s-size armor model, and 15% less TensorRT time on AGX than the same size in YOLOv5-5.0. These are not rune results.
- INT8 deployment is not used because its accuracy was abnormal.
- Training options include erasing the background around the plate (`edge_clip`, probability 0.0 to 1.0), COCO images as gray-area filler, and red dot and large projectile occlusion.
- The README warns that using the 4 points for both box IoU loss and keypoint loss may converge poorly on large, scarce targets such as ore under 180-degree rotation, but may be more precise once converged.
- Items with Chinese names: a folder named "power rune" (contents not listed), two test videos, a simulation test video, a dataset validity check script and an unsimplified 4-point OpenVINO model folder. No 5-point model is identifiable from the top-level list.
- License is GPL-3.0. The last change was 2023-08-19. The name suggests Jilin University (JLU), but the text does not confirm a team.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
