# Hikrobot Industrial Camera Driver: C++ camera library with GPU path, Horizon, 2026

<!-- source: https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver -->
<!-- section: vision/camera-calibration -->
<!-- about: C++ driver library and demo for two Hikrobot USB3 cameras on the MVS SDK, with optional CUDA/NPP demosaicing that keeps frames on the GPU for inference. -->

C++ library and demo program that read frames from Hikrobot USB3 industrial cameras through the MVS SDK and pass them to a detector on the CPU or directly in GPU memory. From team Horizon (North China University of Science and Technology). It covers capture, demosaicing, undistortion and resizing, with no auto-aim code.

[Repository](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver) · C · Horizon (North China University of Science and Technology) · 2026 · license: AGPL-3.0 · last change 2026-11-08

## What you need

- Camera: Hikrobot MV-CS016-10UMUC (USB3.0, 1440x1080, Bayer RG8) or MV-CS200-10UMUC (USB3.0, 5472x3648, Bayer GB8)
- Hikrobot MVS SDK; the build examples expect it at /opt/MVS
- Ubuntu 22.04 LTS (recommended)
- OpenCV 4.x; a CUDA build of OpenCV is optional
- For the GPU path: NVIDIA GPU with CUDA 12 or newer; NPP comes with the CUDA Toolkit
- Optional: TensorRT, for the downstream inference engine
- Tested on: Core i9-12900H, RTX 3060 Mobile, Ubuntu 22.04.5, CUDA 13.0, TensorRT 10.14.1, system OpenCV 4.5.4

## Build and run

1. Install the MVS SDK, then create a build folder: `mkdir -p build && cd build`.
2. CPU-only configure: `cmake .. -DMVS_ROOT=/opt/MVS -DHIK_CAMERA_ENABLE_CUDA=OFF -DHIK_CAMERA_ENABLE_NPP=OFF`
3. Or GPU configure: `cmake .. -DMVS_ROOT=/opt/MVS -DHIK_CAMERA_ENABLE_CUDA=ON -DHIK_CAMERA_ENABLE_NPP=ON`
4. If NVCC reports a compute architecture error, add `-DCMAKE_CUDA_ARCHITECTURES=86` with your GPU's number (86 for RTX 3060 to 3090, 87 for Jetson Orin, 89 for RTX 4080/4090).
5. Compile: `make -j$(nproc)`
6. Edit `config/config.yaml`: camera selection, exposure limits, trigger, frame rate, ROI and `bayer_pattern` (RG is advised for the MV-CS016).
7. Run the demo from the build folder: `./hik_camera_demo --config ../config/config.yaml --show`
8. In your own code, call `HikCamera::read(Frame*, timeout_ms)` or register `HikCamera::setFrameCallback(cb)`. Do not use both together.

## Where things are

| Path | What is there |
|---|---|
| [`include/hik_camera/hik_camera.h`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/include/hik_camera/hik_camera.h) | Public interface of the library; start here to integrate it |
| [`examples/main.cpp`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/examples/main.cpp) | Demo program |
| [`config/config.yaml`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/config/config.yaml) | Default settings for the camera, output, reconnect and GPU options |
| [`config/ost.yaml`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/config/ost.yaml) | Lens calibration file in ROS YAML format, used for undistortion |
| [`config/camera.mfs`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/config/camera.mfs) | Camera parameter file in MVS format |
| [`src/hik_camera.cpp`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/src/hik_camera.cpp) | Device management and parameter setup |
| [`src/hik_camera_config.cpp`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/src/hik_camera_config.cpp) | Config loading and path resolution |
| [`src/hik_camera_frame.cpp`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/src/hik_camera_frame.cpp) | Frame construction and CPU processing |
| [`src/hik_camera_gpu.cpp`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/src/hik_camera_gpu.cpp) | GPU pipeline and demosaicing |
| [`src/gpu_demosaic_npp.cu`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/src/gpu_demosaic_npp.cu) | Demosaicing implementation using NVIDIA NPP |
| [`doc/`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/tree/main/doc) | Datasheets for the two supported cameras |
| [`CMakeLists.txt`](https://github.com/BreCaspian/Hikrobot-Industrial-Camera-Driver/blob/main/CMakeLists.txt) | Build file with the MVS path and the CUDA and NPP switches |

## Good to know

- To cut CPU copies, frames go into a preallocated buffer pool that can be registered as pinned memory, and OpenCV CUDA or NPP converts Bayer to BGR on the GPU. The README gives no latency or frame rate measurements.
- With `gpu_output_only=1`, use `Frame::gpu_bgr_ptr` and `Frame::gpu_stream`; `Frame::bgr` may be empty. Combining this mode with `--show` is the usual cause of a black window at a normal frame rate.
- With `zero_copy_enable=1`, `bgr_ptr` is valid only until the next frame overwrites it. `copy_raw=0` works only in callback mode, because `read()` always copies the raw data.
- If the frame rate stays below the rated value, USB bandwidth is the likely limit. Set a smaller ROI to raise it, turn off `--show`, and keep heavy work out of the capture thread.
- Undistortion on the CPU needs `undistort_enable=1` and a `calib_path`. Replace the supplied calibration with one made for your own camera and lens.
- GPU undistort, 180 degree rotation and resize need OpenCV built with CUDA. Resize also needs `gpu_output_only=1`. NPP demosaicing works without OpenCV CUDA.
- Log lines confirm which GPU features are active: `Pinned pool enabled`, `GPU demosaic active (opencv/npp)` and `GPU post-process active`.
- Only the two listed camera models are stated as supported. The README does not mention a ROS node, although calibration files in ROS YAML format are accepted.
- The license is AGPL-3.0, a copyleft license. Read its source-sharing terms before you combine this code with your own.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
