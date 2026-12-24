# hikrobot_mvs_ws: Python and C++ wrapper for Hikrobot cameras, Nova-Tech, season 2027

<!-- source: https://github.com/not-Coo/hikrobot_mvs_ws -->
<!-- section: vision/camera-calibration -->
<!-- about: Python and C++ wrapper for the Hikrobot MVS camera SDK on Ubuntu, with buffer handling, reconnects, pixel conversion, image saving and test tools. -->

A Python package, C++ static library and command line tools over the Hikrobot MVS SDK, for grabbing, converting and saving frames on Ubuntu. Written by a vision group member of Nova-Tech (Linyi University). It is a camera layer only, with no auto-aim, and is fully tested on one USB3 camera model.

[Repository](https://github.com/not-Coo/hikrobot_mvs_ws) · C++ · Nova-Tech (Linyi University) · 2027 · license: MIT · last change 2026-10-19

## What you need

- Ubuntu 24.04 LTS, x86_64 (tested system)
- Hikrobot MVS 5.1.0 for Linux, machine vision SDK 4.8.2.2, installed separately, default path `/opt/MVS`
- Hikrobot USB3 or GigE camera; tested with MV-CU013-A0UC (USB3, 1280x1024, BayerGB8)
- Python 3.10 or newer (tested 3.10.12)
- NumPy (tested 2.2.6)
- OpenCV, optional (tested 4.13.0), for fast conversion, preview and recording
- Pillow, optional, saves images when OpenCV is missing
- g++ with C++17 and CMake 3.20+ for the C++ library

## Build and run

1. Install the MVS SDK for Linux from the Hikrobot website and check that `/opt/MVS/include/MvCameraControl.h` exists. For another path, set `MVCAM_SDK_PATH`.
2. Give your user camera access: `sudo usermod -aG plugdev "$USER"`, then log in again.
3. From the repository root: `python3 -m venv .venv`, `source .venv/bin/activate`, `python -m pip install -U pip -r requirements.txt`.
4. In each new terminal run `source ./env.sh`. It must be sourced, not executed.
5. Test without a camera: `python python/tests/selftest_grab.py`. Add `--camera` to test the connected camera too.
6. List cameras and save frames: `python python/tools/camera_bringup.py --list`, then `python python/tools/camera_bringup.py --frames 30 --save 3 --exposure 5000 --gain 10`.
7. Open the live preview: `python python/tools/camera_view.py --convert cv2 --grab-strategy latest`. Keys: `q` quit, `s` snapshot, `r` record.
8. Build C++ with `./build.sh`, test with `./build.sh test`, install with `./build.sh install ~/.local`, then use `find_package(mvs_camera REQUIRED)` and link `mvs::mvs_camera`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/not-Coo/hikrobot_mvs_ws/blob/main/README.md) | Setup, API tables, tool commands, troubleshooting and known limits |
| `docs/basics/` | Introduction to industrial cameras and a glossary |
| `docs/python/quickstart.md` | First frame in Python; full API in the README.md beside it |
| `docs/cpp/quickstart.md` | First C++ program; full API in the README.md beside it |
| `docs/cheatsheet.md` | Python and C++ calls side by side |
| `python/mvs_camera/` | Python package: core, imaging and runtime modules, plus DESIGN.md on the thread model |
| `python/tools/` | Frame grabbing, live preview and frame rate benchmark |
| `python/demos/` | Minimal example and a 17-chapter feature demo |
| `cpp/include/mvs/` | Public C++ headers |
| `cpp/examples/` | minimal_grab.cpp and a find_package example in consume/ |
| [`env.sh`](https://github.com/not-Coo/hikrobot_mvs_ws/blob/main/env.sh) | Sets the SDK variables and Python path |
| [`start_camera.sh`](https://github.com/not-Coo/hikrobot_mvs_ws/blob/main/start_camera.sh) | Shortcut launcher for the Python and C++ tools |

## Good to know

- Only the MV-CU013-A0UC over USB3 was fully tested on hardware. GigE is implemented but has no hardware test record; ARM, other models and hardware trigger are also unverified.
- Measured on that camera at 9 us exposure with the frame rate cap off: about 158 fps at 1280x1024 and about 355 fps at 320x240 ROI. Full-resolution speed is limited by camera readout.
- Bayer to BGR conversion with OpenCV took about 0.09 ms per frame. The wrapper reduces copying on the host but cannot exceed camera or USB3/GigE limits.
- `grab()` returns SDK buffers automatically. `acquire()` avoids a copy, but its array is invalid after the `with` block; use `frame.to_numpy(copy=True)` to keep it.
- `recover()` reopens a disconnected camera and reapplies exposure, gain, pixel format and ROI. The `latest` strategy keeps only the newest frame for lower delay.
- PFNC and OpenCV name Bayer layouts in opposite ways: camera `BayerGB8` needs `COLOR_BayerGR2BGR`. The library handles this; your own conversion code must too, or red and blue swap.
- Cameras open in exclusive mode, so close the MVS client first. Error `0x80000204` means busy, `0x80000203` means no permission. Stop the stream before changing pixel format or image size.
- The README and the short error hints are in Chinese, but function names, options and error code names are in English. The README does not mention a ROS node.
- The wrapper is MIT licensed. The Hikrobot SDK and its Python bindings are not included and have their own license. This is not an official Hikrobot project.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
