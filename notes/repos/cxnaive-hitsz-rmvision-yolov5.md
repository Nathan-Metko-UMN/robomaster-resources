# HITSZ_RMVISION_YOLOV5: auto-aim and power rune code, HIT Shenzhen, 2021 season

<!-- source: https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5 -->
<!-- section: vision/auto-aim -->
<!-- about: HIT Shenzhen 2021 C++ auto-aim and power rune code for infantry and sentry, using a TensorRT detection network on a Xavier NX with a Daheng camera. -->

C++ vision program from Harbin Institute of Technology, Shenzhen for the RoboMaster 2021 season. It finds armor plates and the power rune in camera images and sends aiming angles to the gimbal's main controller. The README says it was installed on infantry and sentry robots.

[Repository](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5) · C++ · Critical HIT (Harbin Institute of Technology, Shenzhen) · 2021 · license: MIT · last change 2021-08-01

## What you need

- Nvidia Xavier NX onboard computer
- One Daheng industrial camera; the range figure is for a 5 mm lens
- One USB-to-TTL serial adapter
- Ubuntu 18.04 (JetPack 4.4.1) on the robots; Ubuntu 20.04 also listed
- OpenCV 4.5.1 with opencv_contrib 4.5.1
- TensorRT (version not stated)
- Daheng camera driver
- GLOG
- CMake 3.16 and build-essential

## Build and run

1. Install the Daheng camera driver, OpenCV 4.5.1 with opencv_contrib, TensorRT and GLOG.
2. In the project folder, run `mkdir build`, `cd build`, `cmake ..`, then `make -j6`.
3. Connect the camera, and connect the main controller through the USB-to-TTL adapter.
4. Start the program from `build` with `sudo ./rmcv`.
5. Check lens focus and cleanliness, then adjust camera exposure or gain until the plate numbers are clearly readable.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/blob/master/README.md) | Chinese documentation: setup, class table, detection methods, serial data structures |
| [`main.cpp`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/blob/master/main.cpp) | Main function; edit this to make a sentry-only build |
| [`armor/`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/tree/master/armor) | Auto-aim algorithm, headers in include and source in src |
| [`energy/`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/tree/master/energy) | Power rune detection and aim prediction |
| [`net/`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/tree/master/net) | Detection network code, including CUDA code |
| [`com/`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/tree/master/com) | Communication with the embedded controller or another program |
| [`config/`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/tree/master/config) | Configuration and runtime code |
| [`others/`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/tree/master/others) | Camera, JSON, serial port and other third-party code |
| [`cam_calibrate/`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/tree/master/cam_calibrate) | `cam_pre.py` computes camera intrinsics; `cam_run.py` shows the undistorted result |
| [`calibrate_get_imgs.cpp`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/blob/master/calibrate_get_imgs.cpp) | By its name, captures calibration images; not described in the README |
| [`test_mcu_send.cpp`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/blob/master/test_mcu_send.cpp) | By its name, a test for the serial link; not described in the README |
| [`CMakeLists.txt`](https://github.com/cxnaive/HITSZ_RMVISION_YOLOV5/blob/master/CMakeLists.txt) | CMake build file |

## Good to know

- Reported auto-aim rate is 120 fps, which is the camera's maximum. Range is about 8 m with a 5 mm lens and varies with the environment. All images are processed at 640x640.
- Auto-aim: a network (YOLOv5, per the repo name) gives plate class and position, a target is picked by priority, then light bars are extracted inside that region. Distance comes from PnP or a formula, and trajectory compensation is added.
- Power rune: HSV color filtering and contours find the target blade, its plate and the center R. The large rune's aim point is rotated ahead; the small rune's is the plate itself. An extra PID loop runs before sending.
- Received serial data: gimbal yaw and pitch, mode (auto-aim, large rune, small rune), angle marker, anti-spinning flag, enemy color and rune x/y offsets. Each frame ends with a newline character.
- Sent serial data: start byte `s`, int16 yaw, int16 pitch, uint16 shoot delay, end byte `e`. Angles are degree offsets scaled as angle / 100 * 32767. The code fills a uint8 array instead of using the struct, so check byte order in `com/`. No baud rate is given.
- Anti-spinning mode only handles a robot spinning in place, and the operator must aim at its center by hand. The team says it had little value in matches and lists automatic shooting at moving spinners as future work.
- Plate number recognition needs good lighting. In dim conditions, adjust camera exposure or gain until the numbers are readable.
- The README does not cover training, the dataset, where the network weights are, or how to set robot-specific parameters. Check `resources/` and `config/` before committing to it.
- MIT license. Last change was 2021-08-01, so expect work to move it to newer JetPack or TensorRT versions and to check the rune logic against current rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
