# Training a YOLOv8 pose model for the power rune on a rented AutoDL GPU

<!-- source: https://github.com/flairziv/Visual-Group-Training -->
<!-- section: vision/energy-rune -->
<!-- about: Beginner walkthrough for training a YOLOv8 pose model on power rune data with a rented cloud GPU, with exact training and export commands. -->

A 22-page screenshot walkthrough (V1.0, dated 2025-09-17) written for vision group trainees of the 2026 season. It covers renting a cloud GPU, setting up YOLOv8, training a power rune keypoint model and exporting it. The file does not name the team.

[Chinese PDF](https://raw.githubusercontent.com/flairziv/Visual-Group-Training/main/YOLOv8_RoboMaster_Training.pdf) · [Repo](https://github.com/flairziv/Visual-Group-Training) · 22 pages · 2026

## Key points

- The power rune is treated as a keypoint task: training starts from the pretrained yolov8n-pose.pt and uses YOLOv8's pose mode, not a plain box detector.
- Training settings: 500 epochs, batch 32, image size 640, IoU 0.7, max 10 detections, keypoint objectness gain (kobj) 10, rectangular batches on, 16 workers.
- Hardware is a rented AutoDL cloud instance with one 24 GB RTX 4090, which the author considers sufficient. Choose a region near you so dataset uploads are faster.
- The software base is Ubuntu 22.04 with Python 3.8 and PyTorch 1.8.1 (CUDA 11.1 build), chosen for stability over newer versions. Readers should already have Anaconda installed and know basic conda commands.
- Install OpenVINO only after training is finished, because its installer may force numpy down to an older version. The setup commands in the same section do not make this order clear.
- The dataset is a YOLOv8-format zip uploaded to AutoDL file storage and unpacked into the project folder. The dataset path in buff.yaml must then be edited before training.
- Before downloading packages, run source /etc/network_turbo to turn on AutoDL's download acceleration. If YOLO cannot download its font, upload Arial.ttf yourself and move it to /root/.config/Ultralytics/.
- Newer VS Code versions download about 100 MB to the remote machine on first SSH connection, which can make login fail even with the right password. The author uses an older version; AutoDL's own terminal also works.
- Export goes from best.pt to ONNX (opset 13, fixed input size, half precision, simplified), then to OpenVINO IR with the mo tool. Only the commands are given; trainees are told to look up the details online.
- There are no accuracy or speed results, no labeling or keypoint layout guidance, and no inference code. The title and goal mention prediction, but no step covers it.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Goal, prerequisites and package list |
| 4-6 | Renting the AutoDL instance and uploading the dataset |
| 6-12 | VS Code remote SSH setup, step by step |
| 13-16 | Unpacking the dataset, installing PyTorch and Ultralytics, folder layout |
| 17-19 | Editing buff.yaml, training command and font fix |
| 20-21 | Downloading best.pt through Jupyter |
| 22 | ONNX and OpenVINO export commands |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
