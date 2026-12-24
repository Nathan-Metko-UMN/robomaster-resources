# Code tour: radar_station: single-camera C++ radar station, QDU VRobot (Qingdao University), 2026

<!-- source: https://github.com/QDU-VRobot/radar_station -->
<!-- section: vision/radar -->
<!-- about: C++ radar station for one camera: detects and tracks robots on an NVIDIA GPU, computes field positions, and talks to the referee system, sentry and a radio receiver. -->

C++17 Linux program that finds robots with one camera, computes field positions and exchanges them with the referee system and sentry. It needs an NVIDIA GPU with TensorRT 10.x. The whole chain is present, from calibration to serial output, and the README reports results from the 2025 and 2026 seasons.

[Repository](https://github.com/QDU-VRobot/radar_station) · WEILAI (Qingdao University) · 2026 · license: not stated · commit `8b9edab` of 2026-09-12

## How it runs

1. Before first use, `calibration/camera_calibration.cpp` (built as `build/bin/calibration`) takes board images from a generic camera, Aravis camera, video or image list and saves `camera_matrix` and `distortion_coefficients` to a YAML file.
2. `src/main.cpp` parses the command line. If the engine files are missing, `rm::convert_to_trt` in `src/inferer.cpp` calls `convert_onnx` in `trt/convert.h` to build TensorRT engines from the car and armor ONNX models.
3. `rm::msg::run` in `src/messenger.cpp` opens the referee serial port at 115200 baud, 8N1, and starts a receive thread and a `poll` send thread. If a radio host and port are given, it connects by TCP and starts a third thread.
4. `apply_video_config` in `src/main.cpp` sets frame rate, exposure and gain. The source is a video file, a generic camera through `cv::VideoCapture`, or a GenICam camera through `camera/aravis/aravis.cpp`.
5. If no pose is saved and display mode is on, `mark_points` in `src/main.cpp` asks for at least 4 matching points on video and map, plus contours for raised areas. Per the README, `cv::solvePnP` gives the pose. Pose and contours go to the config file.
6. Each frame is undistorted (per the README). `rm::inferer::infer` in `src/inferer.cpp` waits up to a set time for the oldest car detection, then queues the new frame with `std::async` on a cloned model. At the thread limit the frame is dropped.
7. `rm::inferer::track` in `src/inferer.cpp` feeds car boxes to `BYTETracker::update` (`bytetrack/src/BYTETracker.cpp`), crops each tracked car and runs the armor model. `deduplicate` keeps one track per robot class; unseen labels lose 0.5 confidence per second.
8. `backProjectPoint` in `src/common.h` converts an image point and an assumed height into field x, y. The main loop `run` that calls it is in a cut part of `src/main.cpp`; the README says results are also drawn and recorded.
9. `msg::referee_callback` in `src/messenger.cpp` stores ally positions from the sentry (`0x0279`) and opponent positions (`0x0A01`) and a password (`0x0A06`) from the radio. Comments say these positions override the camera for 2 s via `pos_cache`.
10. `msg::poll` in `src/messenger.cpp` sends opponent positions to the sentry (`0x0297` in `0x0301`, 50 ms steps), vulnerability and password commands (100 ms) and an `rf_tx_frame` to the radio. The cut start likely sends map positions to the referee.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/README.md) | English. Flow chart, build steps, udev rule for USB cameras, library list, season results and radio note. |
| [`src/main.cpp`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/src/main.cpp) | Command line, video set-up, point marking, config saving and main loop. About 20,000 characters in the middle were not visible for this tour. |
| [`src/common.h`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/src/common.h) | `mode_flag` bits, `grabMatTime`, `calculateCameraMatrix`, `backProjectPoint` and small file helpers. |
| [`src/inferer.h`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/src/inferer.h) | Class `rm::inferer` and struct `model_config`. |
| [`src/inferer.cpp`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/src/inferer.cpp) | Engine generation, threaded car detection, tracking, armor classification and `deduplicate`. |
| [`src/messenger.h`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/src/messenger.h) | Packed structs for referee, sentry and radio messages, plus class `rm::msg` with its shared state. |
| [`src/messenger.cpp`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/src/messenger.cpp) | Frame receive loop, `referee_callback`, vulnerability triggers, password handling and `poll` send loop. |
| [`serial/`](https://github.com/QDU-VRobot/radar_station/tree/8b9edab7516767fdb3a145c2dc9291a4cd042e87/serial) | `serial::terminal` (serial port) and `serial::tcp` over a common `stream` class, with CRC8 and CRC16 in `RM_CRC.c`. |
| [`camera/camera.h`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/camera/camera.h) | Abstract camera interface and GenICam pixel format codes. |
| [`camera/aravis/`](https://github.com/QDU-VRobot/radar_station/tree/8b9edab7516767fdb3a145c2dc9291a4cd042e87/camera/aravis) | Camera driver for GenICam devices, built on Aravis 0.8.x. |
| [`calibration/camera_calibration.cpp`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/calibration/camera_calibration.cpp) | Camera calibration tool in the style of the OpenCV sample, with Aravis input added (`-V=aravis`). |
| [`bytetrack/`](https://github.com/QDU-VRobot/radar_station/tree/8b9edab7516767fdb3a145c2dc9291a4cd042e87/bytetrack) | Bundled ByteTrack: `BYTETracker`, `STrack`, Kalman filter and `lapjv` assignment solver. |
| [`trt/convert.h`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/trt/convert.h) | `convert_onnx`: builds and saves a TensorRT engine from an ONNX file. |
| [`trt/trtyolo/`](https://github.com/QDU-VRobot/radar_station/tree/8b9edab7516767fdb3a145c2dc9291a4cd042e87/trt/trtyolo) | Bundled TensorRT-YOLO library that runs the models. Only the buffer files were visible for this tour. |
| [`trt/plugin/`](https://github.com/QDU-VRobot/radar_station/tree/8b9edab7516767fdb3a145c2dc9291a4cd042e87/trt/plugin) | TensorRT non-maximum suppression plugins `EfficientIdxNMS_TRT` and `EfficientRotatedNMS_TRT`, with NVIDIA headers. Which one the bundled models use was not visible. |
| [`radar.sh`](https://github.com/QDU-VRobot/radar_station/blob/8b9edab7516767fdb3a145c2dc9291a4cd042e87/radar.sh) | Shell script at the top level. Its contents were not visible for this tour. |

## To run it on your robot

- Class numbers: `robot_classes` in `src/main.cpp` maps model classes to robots as `{0,1,2,3,254,5}` for blue and `{6,7,8,9,254,11}` for red. Change it if your armor model has other labels or covers infantry 5 (`254` fills that slot).
- Camera: run `build/bin/calibration` for your lens and pass the YAML file with option `C`. The README used an 8 mm lens in 2025 and a 6 mm lens in 2026.
- Camera color: `src/main.cpp` converts Aravis frames with `cv::COLOR_BayerBG2BGR` when marking points, and `grabMatTime` in `src/common.h` assumes 8 bits per pixel. Change both for another pixel format.
- Field pose: mark points again for every venue. The README says to remove the config before the next game. The pose is appended to the file given by `C`, so keep a clean copy of the calibration. Option `S` is the map scale for clicked points.
- Referee protocol: structs in `src/messenger.h` and command IDs in `src/messenger.cpp` follow the 2026 serial protocol V1.3.0. Check every struct against the current document.
- Vulnerability timing: `referee_callback` in `src/messenger.cpp` triggers below 300 s and 180 s remaining, ally outpost HP below 1000, base HP below 5000, or when the operator switches the dart target. Set these for your strategy.
- Links: your sentry must send ally positions as `0x0279` and accept opponent positions as `0x0297`, both as 12 floats (`robot_pos` in `src/messenger.h`). The radio host must be a numeric IP address, because `tcp::connect` does not resolve names.
- Models: the README says to clone the ONNX models with Git LFS or train your own. Its files were exported with trtyolo-export, plugins and dynamic batch. Tensor size and batch are in `model_config` (`src/inferer.h`); defaults were not visible.

## Worth reusing

- `serial/`: serial port and TCP classes with referee CRC8 and CRC16. Needs only Linux and a C++ compiler. Fix `stream::read` first (see the watch list).
- `src/messenger.h` and `src/messenger.cpp`: 2026 radar station message structs, receive loop and vulnerability logic. Need `serial/` and OpenCV core.
- `camera/`: small GenICam camera class with get, set, start and grab. Needs Aravis 0.8.x and C++17.
- `backProjectPoint` in `src/common.h`: image point plus known height to field position. Needs OpenCV and a solved camera pose.
- `inferer::deduplicate` in `src/inferer.cpp`: gives each robot class to one track by confidence, with decay. Uses only standard containers and `trtyolo::DetectRes`.
- `trt/convert.h`: single-header ONNX to TensorRT engine converter with fixed or dynamic batch. Needs TensorRT and its ONNX parser.

## Watch out

- No license is stated for the repository. `trt/` has its own `LICENSE` file and the NMS plugins carry Apache-2.0 headers. Ask the team before reusing its own code.
- `stream::read` in `serial/serial.cpp` restarts at the buffer start with the full length after a partial read. Frames that arrive in pieces are corrupted. If the total then exceeds the length, the CRC check is skipped and the frame is accepted.
- The receive, radio and send threads share `serial_info`, `pos_cache` and `guessed_password` with only `volatile`, or nothing, and no mutex. Mixed old and new values are possible.
- The radio thread gets no reopen function (`nullptr` in `msg::run`). If the TCP link drops, that thread ends and the visible code does not reconnect. The serial port does retry every 250 ms.
- `calculateCameraMatrix` in `src/common.h` applies one field of view to both width and height, so the focal lengths differ on a non-square image. Use a real calibration instead.
- `BYTETracker` gets the frame rate as both rate and buffer, so lost tracks last fps*fps/30 frames: 1 s at 30 fps, 2 s at 60 fps. The tracker is not created if fps is 0, and `track` does not check for that.
- Builds without `NDEBUG` also return lost tracks from the tracker and print every packet, so results differ from a release build. Check the build type in `CMakeLists.txt`, which was not visible.
- `trt/convert.h` sets the default device to `kDLA` and puts image width before height in the tensor shape. `src/inferer.cpp` also swaps them in `setInputDimensions`, with the comment "Bug?". Test on your GPU and with non-square inputs.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
