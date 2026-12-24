# K-Vision: armor plate keypoint detector training pipeline (team not stated, 2026)

<!-- source: https://github.com/Kielas520/K-Vision -->
<!-- section: vision/armor-detection -->
<!-- about: Python pipeline that trains, exports and demos a 416x416 armor plate corner detector and classifier from ROS2 bag data, with no published accuracy or speed results. -->

Python pipeline by GitHub user Kielas520 that trains a neural network to find the four corners of an armor plate and classify its color and number. It runs from ROS2 bag extraction to ONNX/TorchScript export and a live camera demo. It covers detection only: the README describes no pose solving, tracking or gimbal control.

[Repository](https://github.com/Kielas520/K-Vision) · Python · 2026 · license: MIT · last change 2026-05-15

## What you need

- Python 3.11 with the `uv` package manager
- torch >=2.5.0 and torchvision >=0.19.0; on Windows `uv sync` pulls a cu128 preview build
- CUDA GPU for the default config (`device: "cuda"`, batch size 128); GPU model and memory not stated
- onnxruntime or onnxruntime-gpu >=1.18,<1.24; onnx, onnxscript, onnxsim 0.4.36
- opencv-python <4.11, numpy <2.0, cvbridge3 >=1.1
- Hikvision industrial camera (USB or GigE) with the MVS SDK, or a USB webcam
- Your own ROS2 bags with armor plate labels

## Build and run

1. Run `pip install uv`, then `uv sync`. Activate with `.venv\Scripts\activate` on Windows or `source .venv/bin/activate` on Linux/macOS.
2. In `config.yaml` set `kielas_rm_train.downloader.type` to `"background"`, then run `python tools/downloader.py` to fetch about 5000 MIT indoor images. The README's sample config has it on `"negative"`.
3. Put bags in `ros2_bag/`, in folders named like `hero_blue_data`, `infantry_red_data` or `sentry_blue_data`, then run `python tools/extract_ros2_bag.py`.
4. Optional negatives: `python tools/labels.py` to label look-alikes from a video (set `video_path` first), or `python tools/negative.py` to batch-convert a folder of images.
5. Run `python main.py` and choose 1 to clean, balance and split the data 80/20 into `data/datasets/`.
6. Run `python main.py` and choose 2 to train. Weights and curves go to `model_res/`. If that folder is not empty, you can resume or start over.
7. Run `python main.py` and choose 3, or `python -m src.training.export`, to write ONNX and TorchScript models to `export_res/`.
8. Set `camera_type` to `"hik"` or `"usb"` under `kielas_rm_demo`, then run `python -m src.demo.demo`. W/S change Hikvision exposure in 500 us steps; Q quits.

## Where things are

| Path | What is there |
|---|---|
| [`config.yaml`](https://github.com/Kielas520/K-Vision/blob/main/config.yaml) | All settings for data, augmentation, training, export and demo |
| [`main.py`](https://github.com/Kielas520/K-Vision/blob/main/main.py) | Interactive menu that starts each stage |
| `src/data_process/process.py` | Controls the clean, balance and split steps |
| `src/training/train.py` | Training loop with EMA weights, mixed precision and early stopping |
| `src/training/src/model.py` | Network, output decoding and keypoint-distance NMS |
| `src/training/src/loss.py` | Combined classification and corner loss |
| `src/training/src/augment.py` | CPU geometric and GPU photometric augmentation |
| `src/training/export.py` | ONNX and TorchScript export |
| `src/demo/demo.py` | Live camera inference demo |
| `src/demo/src/detector.py` | Detector class to reuse in your own code |
| `tools/extract_ros2_bag.py` | Bag extraction; `folder_map` links folder names to class IDs |
| `tools/hik_camera/` | Hikvision camera driver wrapper, environment check and standalone test |

## Good to know

- The README gives no accuracy, frame rate or latency results, and mentions no pretrained weights or armor plate dataset. Expect to collect data and train before you can judge it.
- There are 13 classes: blue and red plates 1, 2, 3, 4, 5 and 7 (sentry), plus a negative class for lamps and reflections. Negatives affect only the classification loss.
- The sample config enables only IDs 0, 2, 5, 6, 8, 11 and 12: hero, number 3 infantry, sentry and negatives. For other plates, extend `train.data.class_id` and `folder_map`.
- Color conflict in the README: the class table makes IDs 0 to 5 blue, but the demo section says IDs below 6 are drawn red. Check the color mapping before using it to select targets.
- The network takes 416x416 input, uses depthwise separable convolutions with an FPN+PAN neck, and predicts at strides 8, 16 and 32. Each corner coordinate is a distribution over 16 bins.
- Duplicates are removed by corner distance instead of box overlap: if any corners of two detections are within 15 px, the lower score is dropped. Closely overlapping plates could lose a detection.
- The Hikvision SDK is not in the repository. Add `hik_lib/` and `MvImport/` under `tools/hik_camera/` yourself, then run `python tools/hik_camera/env.py`. The README names a Windows DLL and gives no Linux camera steps.
- Validation score is 0.65 x corner accuracy within 5 px + 0.35 x class accuracy. Training runs up to 200 epochs and stops after 60 without improvement.
- MIT license. The README lists a `uv.lock` file, but it is absent from the top-level file list, so installed dependency versions may differ from the author's.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
