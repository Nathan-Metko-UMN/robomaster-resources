# rdk-x5-yolov5-opt: faster YOLOv5 armor plate detection on the RDK X5 board

<!-- source: https://github.com/abing-coder/rdk-x5-yolov5-opt -->
<!-- section: vision/deployment -->
<!-- about: Python YOLOv5 detector for red and blue armor plates on the RDK X5 board, measured by its author at 12.24 ms per image (about 82 FPS) on one test image. -->

Python project that runs a 2-class YOLOv5 model (blue and red armor plates) on the D-Robotics RDK X5. It reworks the official sample to cut CPU time before and after inference. By GitHub user abing-coder, team not stated. The supplied script processes one image file per run; the README describes no aiming or robot control.

[Repository](https://github.com/abing-coder/rdk-x5-yolov5-opt) · Python · license: not stated · last change 2026-09-06

## What you need

- D-Robotics RDK X5 board (BPU Platform 1.3.6)
- Ubuntu on the board with the Horizon runtime
- Python 3.x (exact version not stated)
- `hbm_runtime`, supplied with the board SDK
- `numpy` and `opencv-python`
- Tested runtime: HorizonRT 1.24.3, DNN Runtime 1.24.5 (HBRT 3.15.55)
- Quantized YOLOv5 `.bin` model with 640x640 packed NV12 input

## Build and run

1. Copy the code and model to the RDK X5. The BPU `.bin` model cannot run on a PC.
2. Check that `model/yolov5.bin` is present, then run `python3 main.py` from the project folder. This uses the default test image, 3 warmup runs and 10 timed runs.
3. Open `images/result_yolov52.jpg` to see the drawn detections.
4. For another image or model: `python3 main.py --test-img images/xxx.jpg --model-path model/yolov5.bin --score-thres 0.25 --nms-thres 0.45`
5. Set `--resize-type` to match training and export: `1` is letterbox (default), `0` is direct stretch.
6. To call it from your own code, create `YOLOv5Detect(YOLOv5Config(...))` from `yolov5_det.py` and call `predict(image)` on a BGR image. Each result is (class_id, score, x1, y1, x2, y2).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/abing-coder/rdk-x5-yolov5-opt/blob/main/README.md) | Chinese documentation: options, optimizations, timing log and model format |
| [`main.py`](https://github.com/abing-coder/rdk-x5-yolov5-opt/blob/main/main.py) | Entry point: loads the model, times each stage and saves the result image |
| [`yolov5_det.py`](https://github.com/abing-coder/rdk-x5-yolov5-opt/blob/main/yolov5_det.py) | `YOLOv5Config` and `YOLOv5Detect`, the classes to reuse in other code |
| [`utils/py_utils/preprocess.py`](https://github.com/abing-coder/rdk-x5-yolov5-opt/blob/main/utils/py_utils/preprocess.py) | Letterbox resize and BGR to packed NV12 conversion |
| [`utils/py_utils/postprocess.py`](https://github.com/abing-coder/rdk-x5-yolov5-opt/blob/main/utils/py_utils/postprocess.py) | Sigmoid and box coordinate restoration |
| [`model/`](https://github.com/abing-coder/rdk-x5-yolov5-opt/tree/main/model) | Location of `yolov5.bin`, the quantized 2-class model |
| [`classes.names`](https://github.com/abing-coder/rdk-x5-yolov5-opt/blob/main/classes.names) | Class names: `Blue_Target` and `Red_Target` |
| [`images/`](https://github.com/abing-coder/rdk-x5-yolov5-opt/tree/main/images) | Test images and result images |
| [`uart.py`](https://github.com/abing-coder/rdk-x5-yolov5-opt/blob/main/uart.py) | Serial port self-test, not connected to detection |

## Good to know

- Author's average over 10 runs on one image: 2.77 ms preprocessing, 5.79 ms BPU inference, 3.68 ms postprocessing, 12.24 ms total (about 82 FPS). Image loading, saving and drawing are excluded.
- Single timed runs ranged from 10.76 to 16.34 ms. No detection accuracy over a dataset is reported, only one example detection with a score of 0.969.
- The author warns against claiming it beats the official YOLOv5s, since the models differ. The official 12 ms postprocessing figure is for 80 classes; this model has 2.
- Main postprocessing gain: cells whose objectness is too low to pass the score threshold are dropped before any sigmoid is computed. This also works for models with more classes.
- Preprocessing reuses its letterbox canvas and NV12 buffer instead of allocating them per frame. Padding value is 114, as in Ultralytics YOLOv5; the official sample uses 127.
- The model gives only plate color and a bounding box. It has no plate number classes and outputs no plate corner points.
- To use your own model, convert it with `hb_mapper` to packed NV12 input. It needs three NHWC output heads at strides 8, 16 and 32. The class count is read from the output channels.
- The README does not cover the training data, training steps or model conversion commands. It also describes no live camera input.
- GitHub shows no license for the repository. The README says the inference wrapper is adapted from a D-Robotics sample under Apache License 2.0, but gives no explicit terms for the author's own changes, model and images.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
