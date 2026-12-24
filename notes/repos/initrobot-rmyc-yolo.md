# RMYC-yolo: YOLOv8 armor plate detection for RoboMaster EP on Orange Pi 5 Plus (2024)

<!-- source: https://github.com/InitRobot/RMYC-yolo -->
<!-- section: vision/deployment -->
<!-- about: Unfinished guide and Python code for YOLOv8 armor plate detection on RoboMaster EP video with an Orange Pi 5 Plus, about 2 fps before NPU acceleration. -->

Python code and a setup guide for detecting armor plates with YOLOv8 in the RoboMaster EP video stream, running on an Orange Pi 5 Plus. By GitHub user InitRobot for RMYC. Marked as in development: the guide ends at NPU setup and describes no aiming or firing step.

[Repository](https://github.com/InitRobot/RMYC-yolo) · Python · 2024 · license: AGPL-3.0 (README says GPLv3) · last change 2024-07-18

## What you need

- RoboMaster EP robot
- Orange Pi 5 Plus (RK3588)
- Separate Ubuntu computer, or WSL on Windows, for RKNN model conversion
- YOLOv8 v8.1.0 (copy included in `yolov8/`)
- PyTorch with a CUDA build that matches your GPU (README example: 11.8)
- RoboMaster SDK for Python
- `libavcodec-dev` and `libswscale-dev` 7:4.4.1-3ubuntu5, `libopus-dev`, `cmake`, `pybind11`
- labelme for labeling images
- rknn-toolkit2 and rknn_model_zoo

## Build and run

1. Set up YOLOv8 from the Ultralytics quickstart and `yolov8/pyproject.toml`. Install the RoboMaster SDK, then check it with `RMSDK/00_SDK_test.py`.
2. Label images in labelme. Put the JSON files in the `json_here` folder under `json2txt`, set `name2id` on line 5 of `transfer.py` to your classes, and run it. Labels appear in `txt_here`.
3. Arrange the data under `yolov8/dataset` like the example folder, set `names` in `detect.yaml`, then run `yolov8/train.py` (training arguments are on line 9).
4. Test the model with `yolov8/detect.py` (saves results) or `yolov8/detect_video.py` (live display).
5. On the Orange Pi, give `usb0` the static address 192.168.42.3, netmask 255.255.255.0. Run `RMSDK/01_rndis_test.py`, then `02_SDK_code.py`; a reply of `ok` means the EP is connected.
6. In `RMSDK/03_decoder_install`, install the listed packages and run `./build.sh`. Move `output` to your Python site-packages as `DJIdecoder`, and move `robot_network` there too.
7. Install `python3-pyaudio` and `python3-numpy`. Run `liveviex.py` (README spelling) in `04_video_stream_test` to check the video, then `05_detect_test.py` to see armor plate detections.
8. For the NPU: in a new conda env, export with the airockchip YOLOv8 fork (opset 19). On Ubuntu, install rknn-toolkit2, then run `python3 convert.py best.onnx rk3588 i8 best.rknn` in the model zoo's `examples/yolov8/python`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/InitRobot/RMYC-yolo/blob/main/README.md) | Full setup guide, in Chinese |
| [`RMSDK/00_SDK_test.py`](https://github.com/InitRobot/RMYC-yolo/blob/main/RMSDK/00_SDK_test.py) | Check that the RoboMaster SDK is installed |
| [`RMSDK/01_rndis_test.py`](https://github.com/InitRobot/RMYC-yolo/blob/main/RMSDK/01_rndis_test.py) | Check the USB network (RNDIS) link to the EP |
| [`RMSDK/02_SDK_code.py`](https://github.com/InitRobot/RMYC-yolo/blob/main/RMSDK/02_SDK_code.py) | Send typed SDK commands to the EP |
| [`RMSDK/03_decoder_install/`](https://github.com/InitRobot/RMYC-yolo/tree/main/RMSDK/03_decoder_install) | H.264 and Opus decoder source with build script; includes a copy of pybind11 |
| [`RMSDK/03_decoder_install/ubuntu/`](https://github.com/InitRobot/RMYC-yolo/tree/main/RMSDK/03_decoder_install/ubuntu) | Second copy of the decoder source with its own build script |
| [`json2txt/`](https://github.com/InitRobot/RMYC-yolo/tree/main/json2txt) | Converts labelme JSON labels to text labels for training |
| [`yolov8/`](https://github.com/InitRobot/RMYC-yolo/tree/main/yolov8) | YOLOv8 v8.1.0 code plus the training and detection scripts |
| [`yolov8/dataset/`](https://github.com/InitRobot/RMYC-yolo/tree/main/yolov8/dataset) | Training data location, with an example folder layout (per the README) |
| [`Picture/README/`](https://github.com/InitRobot/RMYC-yolo/tree/main/Picture/README) | Orange Pi 5 Plus board PDF (V11, 2023-05-19) and RK3588 user manual v1.6 |

## Good to know

- Measured speed before NPU acceleration is about 2 fps, which the author calls unsatisfactory. No NPU speed is given.
- The NPU section stops after installing `rknnlite` on the Orange Pi. The README gives no step for running the converted model on the live EP stream.
- The README describes detection only. It gives no gimbal control, target tracking, trajectory compensation or firing steps, so do not expect a complete auto-aim.
- The README mentions no ready-trained weights or full dataset. Plan to label and train your own; the file list seen here was cut short, so check `yolov8/` for weights.
- The SDK link and video decoder are specific to the RoboMaster EP. A custom-built robot would need its own camera input and control link; the training and RKNN conversion steps carry over.
- The author found that the Orange Pi seemed to need a power cable connection to the EP before RNDIS worked, and was unsure whether this was a fault of that one machine.
- The export command says `format=rknn`, but the README says it produces an ONNX file, which `convert.py` then turns into RKNN. `i8` selects int8 quantization and `fp` selects fp16.
- The README sets the gateway to 192.168.1.1, outside the 192.168.42.x subnet of `usb0`, and opens the folder `/etc/network/` without naming a file. Check both before copying.
- License conflict: GitHub lists AGPL-3.0, while the README asks users to follow GPLv3. Creation and last change are both dated 2024-07-18.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
