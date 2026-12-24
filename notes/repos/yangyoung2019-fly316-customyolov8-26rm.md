# FLY316 armor plate detector (custom YOLOv8), CUGB Lingxiao team, 2026 season

<!-- source: https://github.com/Yangyoung2019/FLY316-customYOLOV8-26RM -->
<!-- section: vision/armor-detection -->
<!-- about: YOLOv8-based armor plate detector with corner, color and pattern outputs, training code and weights from a small dataset, by the CUGB Lingxiao team. -->

PyTorch network for auto-aim that finds armor plates in an image and gives four corners, light color and pattern ID in one pass. By the Lingxiao team, China University of Geosciences (Beijing). Version v1.0.0 has model code, training code and weights; the authors say real video results are poor.

[Repository](https://github.com/Yangyoung2019/FLY316-customYOLOV8-26RM) · Python · 2026 · license: MIT · last change 2026-12-18

## What you need

- Python 3.10 or newer
- PyTorch 2.5 or newer and torchvision 0.20 or newer, CPU or CUDA build
- ultralytics 8.4.190
- Pillow, numpy, opencv-python, onnx
- Optional: onnxruntime or onnxruntime-gpu for ONNX inference and speed tests
- For C++ video postprocessing: g++, pkg-config, libopencv-dev
- Your own labeled dataset for training and evaluation

## Build and run

1. Check first that `fly316.py`, `test.py`, `requirements.txt` and `demo.avi` are in the repository root. The README commands need them, but the top-level file list does not show them.
2. Install PyTorch for your device, for example `python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu`.
3. Install the rest with `python -m pip install -r requirements.txt`. Add `onnxruntime` if you want ONNX inference.
4. Run the demo with `python test.py --limit 60`. Without the limit it processes all 687 frames. The result is saved as `runs/demo_yolo.mp4`.
5. Put JPG images and TXT files of the same name in `FLY316-dataset/labelmaster/`. Each line has 10 columns: x y for LT, LB, RB, RT (scaled 0 to 1), pattern ID, color ID. An empty TXT means a background image.
6. Check the data and create the split with `python fly316.py check --data FLY316-dataset`.
7. Fine-tune with `python fly316.py train --weights weights/Fly316_armordet_best.pt --device cuda --batch 32 --output runs/fly316_tune`. The output folder must be new. Use `--scratch` to train from zero.
8. Export with `python fly316.py export --weights weights/Fly316_armordet_best.pt --output runs/Fly316_armordet_best.onnx`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Yangyoung2019/FLY316-customYOLOV8-26RM/blob/main/README.md) | Network design, losses, training settings, output format and commands, in Chinese |
| `Fly316_armordet/model.py` | Backbone, plate candidate detector, full network and weight loading |
| `Fly316_armordet/reader.py` | Plate validity and pattern branch, contrast channel, light bar color features |
| `Fly316_armordet/loss.py` | Joint loss and negative sample selection |
| `Fly316_armordet/training.py` | Training loop, learning rates, augmentation, fine-tuning setup |
| `Fly316_armordet/data.py` | Image resize and padding, dataset loading |
| `Fly316_armordet/annotations.py` | Check of the 10-column labels and JPG/JSON conversion |
| `Fly316_armordet/inference.py` | PyTorch and ONNX inference, ONNX export, drawing |
| `Fly316_armordet/postprocess.cpp` | OpenCV C++ filtering, coordinate restore, NMS and drawing |
| `Fly316_armordet/config.py` | Input size, corner order, colors and weight paths |
| [`weights/`](https://github.com/Yangyoung2019/FLY316-customYOLOV8-26RM/tree/main/weights) | Pretrained PyTorch and ONNX weights with checksums, according to the README |
| [`docs/`](https://github.com/Yangyoung2019/FLY316-customYOLOV8-26RM/tree/main/docs) | Preview pictures and JSON evaluation results for the validation and test sets, according to the README |

## Good to know

- The ONNX model takes RGB `[1,3,640,640]`, scaled 0 to 1 with gray padding (114), and returns `[1,16,21]`: 16 candidates with 8 corner values, 1 raw confidence logit, 4 color scores and 8 pattern scores. Batch size is fixed at 1.
- Pattern IDs: 0 sentry, 1 hero, 2 engineer, 3 to 5 infantry 3 to 5, 6 outpost, 7 base. Color IDs: 0 blue, 1 red, 2 gray, 3 purple.
- The authors blame weak real video results on a small, uniform dataset. They say it still needs more scenes, lighting, color combinations and background images.
- The 15,560 labeled plates are unbalanced: 69.51% red, 23.88% blue, only 10 purple. Infantry 5 has 1 sample and engineer plus infantry 3 make up about 60%. Expect to retrain with your own images.
- The training dataset is not included. The authors' split was 7,221 training, 902 validation and 902 test images.
- It uses the Shanghai Jiao Tong University armor label format. The authors warn that it does not work with Shenzhen University deployment, and note that large armor plates were removed.
- Default decoding uses confidence 0.45, checks that the corners form a convex shape in the right order, then applies NMS at IoU 0.5. The README says the Python and C++ versions follow the same rules.
- The README gives no accuracy or speed figures in its text. It points to JSON results in `docs/` and a `benchmark` command. It describes no camera input, ROS node, tracking or aiming code.
- The repository is marked MIT, but the README says basic modules come from `ultralytics` and asks users to follow its AGPL-3.0 license, or replace those modules, when publishing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
