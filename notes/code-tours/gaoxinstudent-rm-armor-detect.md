# Code tour: RM-Armor-Detect: four-corner armor plate model training, Reborn (USTB), 2024

<!-- source: https://github.com/gaoxinstudent/RM-Armor-Detect -->
<!-- section: vision/deployment -->
<!-- about: Reborn (USTB) 2024 training code for a YOLOv8-Pose model that outputs four armor plate corners, built on a modified Ultralytics package, with test and OpenVINO export scripts. -->

Python code to train, test and export a YOLOv8-Pose model that finds armor plates and their four light-bar corners. It is a copy of the Ultralytics package plus short scripts. Training ran on a Windows 11 PC, inference on an Intel NUC. It has no robot-side code: the README says the OpenVINO inference part is not ready.

[Repository](https://github.com/gaoxinstudent/RM-Armor-Detect) · Reborn (University of Science and Technology Beijing) · 2024 · license: AGPL-3.0 · commit `8efe29a` of 2024-05-31 · [README notes](../repos/gaoxinstudent-rm-armor-detect.md)

## How it runs

1. Setup (`README`): run `pip install ultralytics`, then replace the `ultralytics` folder in the environment's `site-packages` with the one from this repository.
2. Labels (`README`): each image has a `.txt` file of the same name in `labels`. A line holds class, box `x,y,w,h`, then corners top left, bottom left, bottom right, top right, all normalized to 0-1.
3. Training: `README` says to run `python train.py`. That script is not in the source shown. `ultralytics/data/build.py` builds the `YOLODataset` and the `InfiniteDataLoader`.
4. Network output: `Pose` in `ultralytics/nn/modules/head.py` extends `Detect`. Branch `cv2` predicts boxes, `cv3` classes and `cv4` keypoints; `kpts_decode` turns keypoints into input-image pixels.
5. Test start: `detect.py` loads a `.pt` file with `YOLO("")` and calls `model.predict(source="", show=True, save_txt=False)`. Both paths are blank and must be filled in.
6. Preprocessing: `BasePredictor.preprocess` in `ultralytics/engine/predictor.py` letterboxes the image, converts BGR to RGB, reorders it to BCHW and divides by 255.
7. Postprocessing: `PosePredictor.postprocess` in `ultralytics/models/yolo/pose/predict.py` runs non-max suppression, then scales boxes and keypoints back to the original image.
8. Output: `write_results` and `show` in `ultralytics/engine/predictor.py` draw the result in an OpenCV window. Each `Results` object holds `boxes` and `keypoints`.
9. Export: `README` says `python export.py` writes the OpenVINO files. That script is not in the source shown.

## Read in this order

| File | What is there |
|---|---|
| `README` | Setup steps, hardware and version table, label format, commands. In Chinese. |
| [`detect.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/detect.py) | Short test script: load weights, predict, show the result. |
| [`train.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/train.py) | Training entry point named in the README. Contents not in the source shown. |
| [`export.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/export.py) | OpenVINO export entry point named in the README. Contents not in the source shown. |
| [`ultralytics/models/yolo/pose/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/models/yolo/pose) | Pose task code. `predict.py` turns raw output into boxes and four corners. |
| [`ultralytics/nn/modules/head.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/nn/modules/head.py) | Network heads. `Pose` and its parent `Detect` define the output layout. |
| [`ultralytics/nn/modules/block.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/nn/modules/block.py) | Network blocks. The MobileNetV3 parts `Conv3BN`, `InvertedResidual`, `SELayer` and `h_swish` are at the end. |
| [`ultralytics/nn/modules/__init__.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/nn/modules/__init__.py) | Exports the blocks. The old import list is commented out and replaced by one with `Conv3BN` and `InvertedResidual`. |
| [`ultralytics/cfg/models/v8/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/cfg/models/v8) | 17 YOLOv8 model files. Contents not in the source shown; look here for the model used in training. |
| [`ultralytics/cfg/datasets/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/cfg/datasets) | 22 dataset files. Contents not in the source shown. |
| [`ultralytics/engine/predictor.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/engine/predictor.py) | Inference loop: source loading, preprocessing, display, saving. |
| [`ultralytics/data/build.py`](https://github.com/gaoxinstudent/RM-Armor-Detect/blob/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/data/build.py) | Dataset and data loader construction, input source detection. |
| [`ultralytics/models/yolo/detect/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/models/yolo/detect) | Base trainer, validator and predictor for detection. `PosePredictor` extends `DetectionPredictor`. |
| [`ultralytics/trackers/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/trackers) | ByteTrack and BoT-SORT box trackers. `detect.py` does not use them. |
| [`ultralytics/runs/pose/train/`](https://github.com/gaoxinstudent/RM-Armor-Detect/tree/8efe29a1d55dadb9a2f376e26d77ebea2ac36dd0/ultralytics/runs/pose/train) | Three files in a training run folder. Contents not in the source shown. |
| docs/, tests/, docker/ | Ultralytics documentation, tests and container files. Skip them for armor plate work. |

## To run it on your robot

- `detect.py`: set the `.pt` path in `YOLO("")` and the image, video, folder or camera in `source`. Use `source="0"` for a webcam, as in the commented line.
- Dataset: the README links none, so collect and label your own images. Then write a dataset file with your image paths and class names. The README refers to an example of this file, but its text does not include one.
- Keypoint shape: labels hold four `x,y` pairs with no visibility value, so the model needs `kpt_shape` of 4 by 2. The default in `Pose` (`ultralytics/nn/modules/head.py`) is `(17, 3)`.
- Class numbers: the README gives no list of armor plate classes. Define your own and use the same order in the labels and in the robot code.
- Corner order: top left, bottom left, bottom right, top right. Any pose solver on the robot must list its 3D plate corners in this same order.
- Robot-side inference: write it yourself. Repeat the letterbox, BGR to RGB and divide-by-255 steps from `ultralytics/engine/predictor.py`. Then add non-max suppression and scale boxes and corners back to the original image.
- Versions in the README: Python 3.9, PyTorch 2.3.0 and CUDA 12.1 for training on two NVIDIA 3090 cards; OpenVINO 2023.3 on Ubuntu 22.04 with a 12th-generation Intel NUC.

## Worth reusing

- Label format in `README`: 13 numbers per armor plate, in YOLOv8-Pose layout. It works with any YOLOv8-Pose training setup.
- `PosePredictor.postprocess` in `ultralytics/models/yolo/pose/predict.py`: a reference for a C++ or OpenVINO version. Depends on `ultralytics.utils.ops`.
- `Pose.forward` in `ultralytics/nn/modules/head.py`: shows the exported layout, which is 4 box values, class scores, then keypoints per candidate.
- `Conv3BN` and `InvertedResidual` in `ultralytics/nn/modules/block.py`: MobileNetV3 blocks for a lighter network. They need only PyTorch.
- `BYTETracker` in `ultralytics/trackers/byte_tracker.py`: tracks boxes between frames. Needs `numpy`, `scipy` and `lap`, plus Ultralytics helpers.

## Watch out

- Most of the 1009 files are Ultralytics code and documentation. In the source shown, the visible changes are `detect.py` and the MobileNetV3 blocks with their exports.
- The README numbers the corner values as positions 5-14, but 13 values means positions 5-12. It also says one line per file; YOLO labels use one line per object.
- `pip install ultralytics` has no version number. Replacing the package folder with this 2024 copy can clash with newer dependencies. Use a separate Python environment.
- Replacing the folder in `site-packages` changes Ultralytics for every project in that environment, and a later `pip` upgrade overwrites it.
- The exported `Pose` output has no non-max suppression, and its coordinates are in letterboxed input pixels. The robot code must handle both.
- `detect.py` calls `predict` without `stream=True`, so all results stay in memory. `predictor.py` warns that long videos or camera streams can run out of memory.
- The default confidence threshold in `ultralytics/engine/predictor.py` is 0.25 when none is set. `detect.py` does not set one, so tune it on your own images.
- The Ultralytics code is under AGPL-3.0. Read the license terms before you put this code or a changed copy in your own project.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
