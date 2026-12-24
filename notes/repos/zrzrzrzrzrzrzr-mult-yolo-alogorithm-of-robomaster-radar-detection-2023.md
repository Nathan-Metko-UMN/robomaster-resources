# GMaster (XJTLU) radar station armor plate detection with YOLOv7/YOLOv8, 2023 season

<!-- source: https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023 -->
<!-- section: vision/radar -->
<!-- about: YOLOv7 and YOLOv8 training code with C++ TensorRT inference for detecting armor plates from the radar station, plus a link to about 11,200 images, by GMaster (XJTLU), 2023. -->

Training and C++ inference code that finds small armor plates in radar station camera images. Written by a vision group member of team GMaster, Xi'an Jiaotong-Liverpool University, for RMUC 2023. It covers detection only: the inference code is a simple example that you must connect to your own radar program.

[Repository](https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023) · Python · GMaster (Xi'an Jiaotong-Liverpool University) · 2023 · license: Apache-2.0 · last change 2023-08-30

## What you need

- Ubuntu 20.04.5 (training and inference machines)
- NVIDIA GPU for TensorRT; the team ran inference on an RTX 3060 12 GB with an i7-12700 and 16 GB RAM
- Team training machine: 8 x NVIDIA A5000, 80 GB RAM
- CUDA 11.3 (training), 11.8 (inference)
- Python 3.8.6 and PyTorch 1.11.0 (training); Python 3.10.8 (inference)
- ONNX 1.13.0
- gcc/g++ 9.4.0, CMake 3.16.3
- TensorRT (version not stated in the main README)
- OpenVINO, optional, for Intel CPU/GPU with the anchor-based model only

## Build and run

1. Choose a model type: `anchor_base/` (YOLOv7) or `anchor_free/` (YOLOv8). Training, post-processing and inference differ, so read the README in each part you use. The `dev` branch is newer but may be unstable.
2. Get the dataset from the Baidu Pan link in the README (code `XPGM`), or label your own images with labelImg in YOLO format. The team split its data 8:1:1 into train, validation and test.
3. If your class order differs, remap the labels with `pre-processing_script/change_change_label.py`.
4. Train the YOLOv7 version on one GPU: `python train.py --workers 8 --device 0 --batch-size 8 --data data/armor-radar.yaml --img 640 640 --cfg cfg/GMaster/yolov7_4anchor.yaml --weights '' --name yolov7 --hyp data/hyp.scratch.tiny.yaml`
5. For 8 GPUs, start with `python -m torch.distributed.launch --nproc_per_node 8 train.py --workers 64 --batch-size 64`. Test: `python detect.py --weights yolov7_armor.pt --conf 0.25 --img-size 640 --source yourvideo.mp4`
6. Export to ONNX with the official YOLOv7 method. For TensorRT, the author advises the deploy training mode because it exports more easily. Set the anchors before export.
7. For TensorRT, on the inference machine: `/usr/src/tensorrt/bin/trtexec --onnx=your_models.onnx --saveEngine=your_models.FP32.trtmodel`
8. For OpenVINO (anchor-based only): `mo --input_model /path/to/your_models.onnx --output_dir /path/to/out_dir`, then keep the xml, bin and mapping files in one folder.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023/blob/main/README.md) | Hardware and software versions, dataset link, class list, training and export commands |
| [`anchor_base/`](https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023/tree/main/anchor_base) | Anchor-based version (YOLOv7): training framework, TensorRT and OpenVINO C++ inference |
| [`anchor_free/`](https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023/tree/main/anchor_free) | Anchor-free version (YOLOv8): training framework and TensorRT C++ inference |
| [`pre-processing_script/`](https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023/tree/main/pre-processing_script) | Dataset scripts, including label remapping and `change_anchor.py` for editing anchors |
| [`show_pic/`](https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023/tree/main/show_pic) | Pictures, by its name; contents not described |
| [`LICENSE`](https://github.com/zRzRzRzRzRzRzR/Mult-YOLO-alogorithm-of-RoboMaster-Radar-Detection-2023/blob/main/LICENSE) | Apache-2.0 license text |

## Good to know

- The README gives no accuracy, frame rate or latency figures and mentions no pretrained weights for download, so expect to train and measure the model yourself.
- The dataset has about 11,200 images: 6,100 from a drone imitating the radar view, 800 from a campus radar station, 2,260 from the 2023 northern regional and 2,060 from the 2023 national finals.
- The README says 14 classes, but its table lists 16 (0 to 15): for each color, armor plates 1 to 5, outpost, sentry, and the base's dart target. Check the data yaml and labels before training.
- Up-down and left-right flip augmentation is turned off. Other YOLOv7/YOLOv8 hyperparameters stay close to the defaults, apart from some preprocessing changes.
- Anchors are fixed in the exported TensorRT model and cannot be changed later. With OpenVINO, anchors must be adjusted by hand for your scene using `change_anchor.py`.
- The team stopped using OpenVINO in November 2022 and does not maintain that code. For an anchor-free OpenVINO version, the README points to the YOLOX demo.
- ONNX advice is unclear: 13.0 for OpenVINO and 15.0 to 17.0 for TensorRT. These look like opset numbers, not package versions; the listed ONNX package is 1.13.0.
- The main README describes no camera, robot position calculation, map display or referee system link. C++ build steps are left to the README in each inference folder, which were not read for this note.
- The repository is archived, last changed in August 2023, and its author has retired from the team. The license file is Apache-2.0; check the terms of the upstream YOLOv7 and YOLOv8 code separately.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
