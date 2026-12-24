# ARPS: single-camera radar station with Unity ray casting, Alliance (NJUST)

<!-- source: https://github.com/Alliance-Algorithm/ARPS -->
<!-- section: vision/radar -->
<!-- about: Archived ROS 2 radar station that locates robots with one camera, two YOLOv5 networks and Unity ray casting, without LiDAR; you supply the models. -->

Radar station software by one member of the Alliance team. It finds robots in one camera image with two YOLOv5 networks, gets their field position by ray casting into a Unity field model, and sends it to the referee system over serial. Archived, and the author calls it incomplete.

[Repository](https://github.com/Alliance-Algorithm/ARPS) · C++ · Alliance (Nanjing University of Science and Technology) · license: not stated · last change 2024-11-15

## What you need

- Ubuntu 22.04 LTS with ROS 2 Humble
- Docker, with VS Code Dev Containers
- Unity, listed as 2023.3.13f103
- NVIDIA GPU: RTX 3070 Laptop (about 40 FPS) or GTX 1660S (about 20 FPS) reported
- NVIDIA driver and NVIDIA Container Toolkit
- CUDA 11.7, cuDNN 8.6.0, TensorRT 8.4.3.1 (example versions)
- YOLOv5 v7.0 and the matching tensorrtx branch, for model conversion
- One camera (model not stated); no LiDAR
- USB-to-TTL serial adapter, default `/dev/ttyUSB0`

## Build and run

1. Clone the repository, build the image from `Dockerfile`, and enter the container with GPU access (`--gpus=all`).
2. Install CUDA, cuDNN and TensorRT inside the container, following the README appendix. Pick versions your GPU driver supports.
3. Train two YOLOv5 models, one for robots and one for armor plates. Copy `gen_wts.py` from tensorrtx and each `.pt` into the YOLOv5 folder, then run `python gen_wts.py -w your_model_name.pt`.
4. In tensorrtx, set `CLASS_NUM` in `src/config.h` and the TensorRT paths in `CMakeLists.txt`, then build. Copy the `.wts` into `build` and run `./yolov5_det -s your_model_name.wts your_model_name.engine s`.
5. Put `car_identfy.engine` and `armor_identfy.engine` (spelled this way) in `radar_ws/resources/models`.
6. Edit `radar_ws/resources/config.json`: `VIDEO_STREAM_MODE` (`VIDEO` or `CAMERA`), `FRIEND_SIDE`, `serial_port`, and the model and video paths.
7. Build with `cd radar_ws` and `./rebuild.sh` (about 20 s).
8. Start with `./launch.sh` and also run the `ROS_TCP_Endpoint` node, which links ROS to Unity. The Unity program must run too, with its camera aligned by hand to the real image.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/ARPS/blob/main/README.md) | Architecture, setup, configuration and a long TensorRT installation guide, in Chinese |
| [`Dockerfile`](https://github.com/Alliance-Algorithm/ARPS/blob/main/Dockerfile) | Container image definition |
| [`.devcontainer/`](https://github.com/Alliance-Algorithm/ARPS/tree/main/.devcontainer) | VS Code Dev Container setup |
| `radar_ws/launch.sh` | Start script |
| `radar_ws/rebuild.sh` | Build script |
| `radar_ws/resources/config.json` | Thresholds, input mode, team color, model paths and serial port |
| `radar_ws/src/detector` | Reads the camera and runs the two-stage YOLOv5 detection |
| `radar_ws/src/updater` | Receives positions from Unity and sends them to the referee system over serial |
| `radar_ws/src/ROS_TCP_Endpoint` | ROS side of the TCP link to Unity |
| `radar_ws/src/radar_bringup` | Launch package |
| `radar_ws/src/ros2_serial` | ROS 2 serial communication package |
| `radar_ws/src/serial_util` | Serial helpers, including CRC checks |

## Good to know

- The README says this repository is outdated and neither maintained nor run any more. It points to a replacement: https://github.com/Lisiiii/ARPS-unity
- Design idea: cast a ray from the virtual camera through the detected pixel until it hits the 3D field model. This gives a position without distance measurement or camera-LiDAR calibration.
- Distant armor plates are often misread or missed because of lens focal length and camera resolution, even after training on 60,000 images for nearly 300 epochs.
- The Unity camera pose is matched to the real image by hand. The author found that PnP pose error ruined accuracy for distant targets, so accuracy depends on careful manual alignment.
- The author claims regional marking accuracy second only to Harbin Institute of Technology's three-camera and LiDAR system, with no error in meters. 2023 radar video: https://www.bilibili.com/video/BV1LW4y1Q7ab
- The README lists only the ROS side in its project tree. It does not say where to get the Unity project or field model, or how to start them. Check the replacement repository.
- Trained models must be supplied by you, and the README gives no download link for weights or the dataset.
- The README advises against cuDNN 9.0.0 and TensorRT 10.0 because they lead to a TensorRT version too new for tensorrtx. There is no GUI, only OpenCV debug windows.
- No license is stated, so reuse terms are unknown. Ask the authors before copying code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
