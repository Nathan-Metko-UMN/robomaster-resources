# UsbCamerasDriver: Linux driver for one or many USB cameras, RobotPilots (Shenzhen University)

<!-- source: https://github.com/SZURPVision/UsbCamerasDriver -->
<!-- section: vision/camera-calibration -->
<!-- about: C++17/OpenCV Linux driver that runs one or many USB cameras from an XML config, with threaded capture, video recording, photo saving and udev setup notes. -->

C++17/OpenCV program that opens one or several USB cameras on Linux from an XML config file. It captures in threads, passes frames to your own processing code, and can record video or save photos. Published by the RobotPilots vision group (Shenzhen University); not tied to one robot type.

[Repository](https://github.com/SZURPVision/UsbCamerasDriver) · C++ · RobotPilots (Shenzhen University) · license: MIT · last change 2024-12-08

## What you need

- Linux
- External USB camera(s)
- C++17 compiler
- CMake (the repository has a CMakeLists.txt)
- OpenCV 4.6 or newer
- tinyxml2
- v4l-utils (optional, to view and change camera settings)

## Build and run

1. Plug in each camera and run `lsusb` to get its idVendor and idProduct, then `ls /dev/video*` to find its node. One camera usually shows two nodes; use the even one, such as `video0`.
2. Run `udevadm info -a /dev/video0` and note the KERNELS value next to the matching vendor and product IDs. It identifies the physical USB port.
3. Edit `config/usb.rules`: for each camera set KERNELS, idVendor, idProduct and a SYMLINK name of your choice, such as `video_cam_01`.
4. Install the rules: copy the file to `/etc/udev/rules.d` (needs root), run `sudo udevadm control --reload` and `sudo service udev restart`, then replug the cameras.
5. Edit `config/usb_camera_cfg.xml` to list the cameras to start.
6. Set the macros and values in `usb_camera_defines.h` to choose the mode: capture with processing, video recording, or automatic or manual photos.
7. Build with CMake (the README gives no build commands), then run `cd cmake-build-debug` and `./PlayUsbCameras`.
8. Optional: `sudo apt install v4l-utils`, list settings with `v4l2-ctl -d /dev/video0 --list-ctrls`, and turn off auto exposure with `v4l2-ctl -d /dev/video0 -c auto_exposure=1`.

## Where things are

| Path | What is there |
|---|---|
| `config/usb_camera_cfg.xml` | Camera configuration read by the program |
| `config/usb.rules` | udev rules template for fixed camera names and permissions |
| [`usb_camera_defines.h`](https://github.com/SZURPVision/UsbCamerasDriver/blob/main/usb_camera_defines.h) | Likely the README's "defines" file: macros and values that select features |
| [`process_img/`](https://github.com/SZURPVision/UsbCamerasDriver/tree/main/process_img) | Place to add your own image processing code |
| [`usb_camera.cpp`](https://github.com/SZURPVision/UsbCamerasDriver/blob/main/usb_camera.cpp) | Camera driver source |
| [`usb_camera.h`](https://github.com/SZURPVision/UsbCamerasDriver/blob/main/usb_camera.h) | Camera driver header |
| [`main.cpp`](https://github.com/SZURPVision/UsbCamerasDriver/blob/main/main.cpp) | Program entry point |
| [`global_space.hpp`](https://github.com/SZURPVision/UsbCamerasDriver/blob/main/global_space.hpp) | Shared header; the README does not describe it |
| [`third_party/`](https://github.com/SZURPVision/UsbCamerasDriver/tree/main/third_party) | Third-party code; the README does not list its contents |
| [`CMakeLists.txt`](https://github.com/SZURPVision/UsbCamerasDriver/blob/main/CMakeLists.txt) | Build file |

## Good to know

- Processing can run in several threads or in a single thread; capture is multi-threaded in both cases.
- Features are switched by macros in the source, so changing mode means rebuilding.
- Two cameras of the same model share the same vendor and product IDs. The udev rule tells them apart by USB port (KERNELS), so moving a camera to another port breaks its fixed name.
- Known problem: several cameras of the same model on one USB hub can give capture errors or swap images between cameras. The README advises using the computer's native USB ports.
- The sample udev rule sets MODE="0777", which gives every user on the computer access to the camera.
- Not stated in the README: build commands, tested camera models, resolution, frame rate, latency, CPU load and the maximum number of cameras tested.
- The README mentions no ROS support and no industrial camera support; it covers only external USB cameras.
- Indexed as a fork of szumia/UsbCamerasDriver, so check that repository for differences. The last change here was 2024-12-08.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
