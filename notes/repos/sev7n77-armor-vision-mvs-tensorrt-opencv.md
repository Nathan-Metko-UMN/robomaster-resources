# Armor-Vision: armor plate detector for Hikvision cameras with TensorRT and OpenCV

<!-- source: https://github.com/sev7n77/Armor-Vision-MVS-TensorRT-OpenCV -->
<!-- section: vision/armor-detection -->
<!-- about: C++ armor plate detector using a YOLO26n-pose TensorRT model on Hikvision camera, video or image input, at about 43 FPS in a 60-frame 1080p test; detection only. -->

C++ program by GitHub user sev7n77 (team not stated) that finds armor plates in a live Hikvision camera feed, a video or an image. It draws boxes, classes and 4 keypoints and logs timing. The README calls it an assignment framework; it covers detection only, with no aiming or robot control described.

[Repository](https://github.com/sev7n77/Armor-Vision-MVS-TensorRT-OpenCV) · C++ · license: not stated · last change 2026-11-14

## What you need

- Ubuntu 24.04, native or WSL2
- NVIDIA GPU with CUDA 13.4 runtime in `/usr/local/cuda-13.4` (GPU model not stated)
- TensorRT 11.4.0.106 in `/opt/TensorRT-11.4.0.106`
- Hikvision MVS Linux SDK in `/opt/MVS`
- OpenCV 4.6 (`libopencv-dev`)
- CMake 3.20 or newer and g++ 13
- Hikvision industrial camera for live use; tested with MV-CS016-10UC (USB)

## Build and run

1. Install the MVS SDK, CUDA, TensorRT and OpenCV. If TensorRT is elsewhere, run `export TENSORRT_DIR=/path/to/TensorRT-11.4.0.106`.
2. From the repository root, build: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j$(nproc)`.
3. On WSL2, pass a USB camera through with `usbipd attach --wsl`. Check that `lsusb` shows a `2bdf:` device.
4. List cameras: `./build/armor_vision --list-cameras`.
5. Run live: `./build/armor_vision --engine models/best.engine --camera 0 --exposure 2000 --gain 6 --pixel-format bayer --fps 30 --display`.
6. Without a camera: `./build/armor_vision --video YOUR_VIDEO.mp4 --max-frames 300 --display --record outputs/video_demo.mp4`, or use `--image PATH`.
7. In the display window, keys 1 to 3 set exposure, 4 to 6 set gain, `b` switches pixel format, `f` cycles frame rate, `s` saves a frame and `q` quits.
8. If `libnvinfer.so.11` is not found, add `/opt/TensorRT-11.4.0.106/lib` to `LD_LIBRARY_PATH`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/sev7n77/Armor-Vision-MVS-TensorRT-OpenCV/blob/main/README.md) | Setup, all command options, model layout, troubleshooting and test results (Chinese) |
| [`CMakeLists.txt`](https://github.com/sev7n77/Armor-Vision-MVS-TensorRT-OpenCV/blob/main/CMakeLists.txt) | Build configuration |
| `src/main.cpp` | Program entry, signal handling and cleanup |
| `src/MvsCamera.cpp` | Camera listing, opening, exposure, gain, pixel format, frame capture and Bayer to BGR conversion |
| `src/YoloTensorRT.cpp` | Engine loading, CUDA buffers, letterbox resize, inference, pose decoding and NMS |
| `src/Visualizer.cpp` | Drawing of boxes, classes, confidence and keypoints |
| `src/Logger.cpp` | Console and file logs plus per-frame CSV metrics |
| `include/armor/` | Header files, including shared types in `Types.h` |
| [`models/`](https://github.com/sev7n77/Armor-Vision-MVS-TensorRT-OpenCV/tree/main/models) | TensorRT engine files; `best.engine` should link to `best.linux.engine` |
| [`scripts/`](https://github.com/sev7n77/Armor-Vision-MVS-TensorRT-OpenCV/tree/main/scripts) | Build, camera and video helper scripts |

## Good to know

- The model is YOLO26n-pose with 640 x 640 input. It has six classes: B1, B2, B3, R1, R2, R3 (blue and red, 1 to 3). Other armor plate numbers and the sentry have no listed class.
- Author's test on 1920x1080 video: about 43 FPS average over 60 frames, 4 to 8 ms inference per frame, R3 detected at about 88% confidence. The GPU is not named.
- Live detection was not shown to work. The camera held about 29 FPS for 150 frames, but it faced a dark ceiling and detected nothing.
- TensorRT engine files do not move between Windows and Linux. The Linux engine was rebuilt from `best.onnx`, which the README does not list in the repository. Ask the author for it if you need to rebuild.
- Set a frame rate limit when using USB/IP on WSL. Unlimited capture ran near 100 FPS, lost packets and gave `MV_E_NODATA`. The program exits after 10 failed grabs in a row.
- BGR8 needs about 3 times the USB bandwidth of BayerRG8, about 140 MB/s at 30 FPS. The README advises 15 FPS for BGR8 on WSL. BayerRG8 adds a conversion step on the computer.
- The README describes no pose solving, tracking, trajectory calculation or serial link to an embedded controller. A team would have to add these for auto-aim.
- Training data, training code and accuracy figures over a dataset are not given. The README mentions `scripts/run_experiments.sh`, but its own directory tree does not list it.
- No license is stated, so ask the author about reuse terms. The last change was on 2026-11-14.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
