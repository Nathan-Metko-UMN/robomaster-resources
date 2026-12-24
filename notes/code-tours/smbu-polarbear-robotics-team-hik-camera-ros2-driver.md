# Code tour: hik_camera_ros2_driver: ROS 2 driver for Hikvision USB cameras, SMBU PolarBear

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver -->
<!-- section: vision/camera-calibration -->
<!-- about: ROS 2 driver node for one Hikvision USB camera that publishes RGB8 images and calibration, with an exposure-bracketing dataset capture tool and YOLO speed test scripts. -->

A ROS 2 C++ node that opens one Hikvision USB camera, converts each frame to RGB8 and publishes it with calibration data. It runs on the onboard computer; CI builds it on ROS 2 Humble (Ubuntu Jammy). The driver is complete but small. A dataset capture node and two YOLO test scripts are included.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver) · Polar bear (Shenzhen MSU-BIT University) · license: Apache-2.0 · commit `2d1866f` of 2026-07-29

## How it runs

1. `launch/hik_camera_launch.py` starts executable `hik_camera_ros2_driver_node` as node `hik_camera_ros2_driver` and loads `config/camera_params.yaml`. Launch arguments are `params_file` and `log_level`.
2. `initializeCamera()` in `src/hik_camera_node.cpp` calls `MV_CC_EnumDevices` for USB devices, retries every 1 s until one appears, then opens device 0 and reads the image size.
3. `declareParameters()` in `src/hik_camera_node.cpp` reads the limits from the camera, then sets frame rate, exposure, gain, `ADCBitDepth` and `PixelFormat` through the SDK.
4. `startCamera()` in `src/hik_camera_node.cpp` picks the QoS, creates the `image_transport` camera publisher (default topic `camera/image`), starts grabbing and loads `config/camera_info.yaml`.
5. `captureLoop()` in `src/hik_camera_node.cpp` runs in its own thread. It waits up to 1000 ms per frame in `MV_CC_GetImageBuffer`, then converts to RGB8 with `MV_CC_ConvertPixelType`.
6. The same loop in `src/hik_camera_node.cpp` stamps the message with `this->now()`, publishes image and camera info with one shared header, and frees the SDK buffer.
7. On a failed grab, `captureLoop()` in `src/hik_camera_node.cpp` stops and restarts grabbing. After 6 failures in a row it logs `Camera failed!` and shuts ROS down.
8. While running, `dynamicParametersCallback()` in `src/hik_camera_node.cpp` applies changes to `exposure_time` and `gain` only. All other parameter changes are rejected.
9. Optional: `scripts/dataset_capture_node.py` steps through `exposure_times` on Enter or a `~/trigger` message, saves one image per exposure and adds a row to `manifest.csv`.
10. Optional: `tools/ros_image_latest_writer.py` writes the newest frame to `/tmp/hk_yolo_live/latest.jpg`. `tools/yolo_latest_frame_benchmark.py` reads it and prints FPS, inference time and latency.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/README.md) | Build steps, topics and parameter list, in English. Some entries differ from the code (see the warnings). |
| [`config/camera_params.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/config/camera_params.yaml) | Values used by the launch file: `BayerRG8`, `Bits_8`, 60 Hz, 2500 us exposure, 12.0 dB gain, sensor-data QoS off. |
| [`launch/hik_camera_launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/launch/hik_camera_launch.py) | Starts the camera node with a parameter file and log level. |
| [`src/hik_camera_node.cpp`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/src/hik_camera_node.cpp) | The whole driver in one class, `HikCameraRos2DriverNode`, also registered as an rclcpp component. |
| [`config/camera_info.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/config/camera_info.yaml) | The team's own calibration for a 1440 x 1080 image, `plumb_bob` distortion model. |
| [`scripts/dataset_capture_node.py`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/scripts/dataset_capture_node.py) | `DatasetCaptureNode`: saves the same scene at several exposures and logs each file in `manifest.csv`. |
| [`config/dataset_capture_params.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/config/dataset_capture_params.yaml) | Capture settings: exposures 500 to 4000 us, output folder, JPEG quality, settle frames and settle time. |
| [`launch/dataset_capture_launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/launch/dataset_capture_launch.py) | Starts the capture node. The camera node must be started separately. |
| [`tools/ros_image_latest_writer.py`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/tools/ros_image_latest_writer.py) | `LatestImageWriter`: writes the newest ROS image and its metadata to disk with atomic file replacement. |
| [`tools/yolo_latest_frame_benchmark.py`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/tools/yolo_latest_frame_benchmark.py) | Runs an Ultralytics YOLO model on that file and prints speed, latency and detection count. Does not use ROS. |
| [`hikSDK/include/MvErrorDefine.h`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/hikSDK/include/MvErrorDefine.h) | SDK error codes with English text. Use it to decode the `nRet` hex value in the driver's log. |
| [`hikSDK/include/CameraParams.h`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/hikSDK/include/CameraParams.h) | SDK structs such as `MV_FRAME_OUT`, `MV_CC_DEVICE_INFO_LIST` and `MVCC_FLOATVALUE`, with bilingual comments. |
| [`hikSDK/include/PixelType.h`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/hikSDK/include/PixelType.h) | SDK pixel format constants, for example `PixelType_Gvsp_RGB8_Packed`. |
| [`hikSDK/include/MvCameraControl.h`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/hikSDK/include/MvCameraControl.h) | SDK function declarations (the `MV_CC_*` calls). Content was not available for this tour. |
| [`.github/workflows/ci.yml`](https://github.com/SMBU-PolarBear-Robotics-Team/hik_camera_ros2_driver/blob/2d1866fba4598c9f492f107341957ba9cb59b090/.github/workflows/ci.yml) | Builds and tests the package in a ROS 2 Humble container on Ubuntu Jammy. |

## To run it on your robot

- Calibrate your own camera and lens and replace `config/camera_info.yaml`, or point `camera_info_url` to your file. The shipped matrix is for 1440 x 1080, and its principal point (617, 805) is far from the image center (720, 540).
- Set `exposure_time` (us, integer), `gain` (dB) and `acquisition_frame_rate` (Hz) for your lighting and camera model in `config/camera_params.yaml`. Write gain and frame rate as decimals, such as 12.0 and 60.0.
- Set `pixel_format` and `adc_bit_depth` to values your camera supports, in `config/camera_params.yaml`. The file says `BayerRG8` requires `Bits_8`.
- Set `camera_name`, `frame_id` and `camera_topic` in `config/camera_params.yaml` to match your robot. If the topic changes, also change `image_topic` in `config/dataset_capture_params.yaml`.
- With more than one Hikvision USB camera, add selection by serial number in `initializeCamera()` in `src/hik_camera_node.cpp`. It always opens `pDeviceInfo[0]`.
- For a GigE camera, change the `MV_USB_DEVICE` flag passed to `MV_CC_EnumDevices` in `src/hik_camera_node.cpp`. Only USB devices are searched.
- If you rename the camera node, also change the top key in `config/camera_params.yaml` and `camera_node_name` in `config/dataset_capture_params.yaml`.
- For the YOLO test, pass `--model` and `--save-annotated` to `tools/yolo_latest_frame_benchmark.py`. The defaults point to `/home/f/hk_ws`.

## Worth reusing

- `src/hik_camera_node.cpp` as a complete camera source for auto-aim. Needs the bundled `hikSDK`, `image_transport` and `camera_info_manager`.
- `captureLoop()` as a short example of SDK grab, convert, publish and free. Depends on the `MV_CC_*` calls only, apart from the ROS publishing.
- `scripts/dataset_capture_node.py` for exposure-bracketed training images. Works with any camera node that has an integer `exposure_time` and a double `gain` parameter.
- `tools/ros_image_latest_writer.py` to pass frames from ROS to a separate Python environment through files. Needs `cv_bridge` and OpenCV.
- `tools/yolo_latest_frame_benchmark.py` to measure model speed on live frames. Needs `ultralytics`, OpenCV and your own `.pt` model.

## Watch out

- The code defaults (165 Hz, 5000 us, `RGB8Packed`, sensor-data QoS on) are not what the launch file runs. `config/camera_params.yaml` sets 60 Hz, 2500 us, `BayerRG8` and sensor-data QoS off.
- README errors: `exposure_time` is an integer in the code (write 2500, not 2500.0), the launch file runs `hik_camera_ros2_driver_node`, and `image_transport` puts camera info on `camera/camera_info`, not `camera/image/camera_info`.
- Failures to set frame rate, exposure or gain at start-up are ignored, and the log prints the requested value. The code never sets auto exposure, auto gain, trigger mode or white balance, so settings stored in the camera stay active.
- Output is always `rgb8`, whatever `pixel_format` is set to. The result of `MV_CC_ConvertPixelType` is not checked, so a failed conversion can still be published.
- The image timestamp is taken after grab and conversion, not at exposure. Allow for this delay when matching images to gimbal angles.
- An unplugged camera is not reopened. After 6 failed grabs in a row the node shuts down, and the launch file sets no respawn.
- The capture node and `tools/ros_image_latest_writer.py` subscribe with default reliable QoS. With `use_sensor_data_qos: true` (best effort) they receive no images. The capture node also leaves the camera at its last exposure.
- The destructor joins a thread that ends only when ROS shuts down, so unloading the component from a running container can hang. The license terms of the bundled Hikvision SDK were not visible in the source shown.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
