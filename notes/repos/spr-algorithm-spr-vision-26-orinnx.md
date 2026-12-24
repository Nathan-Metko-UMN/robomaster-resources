# SPR_Vision_26: auto-aim for Jetson Orin NX with TensorRT, SPR (CUP Beijing), 2026

<!-- source: https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX -->
<!-- section: vision/auto-aim -->
<!-- about: SPR's 2026 C++17 auto-aim for Jetson Orin NX, with TensorRT YOLO detection, tracking, fire decision, calibration tools and a web debug view. -->

C++17 auto-aim program by team SPR (China University of Petroleum, Beijing) for the 2026 season. It covers camera capture, armor plate detection, PnP, tracking, aiming and fire decision, plus calibration tools, test programs and a web debug view. The README does not name a robot type.

[Repository](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX) · C · SPR (China University of Petroleum, Beijing) · 2026 · license: not stated · last change 2026-05-06

## What you need

- Jetson with ARM64 Linux; defaults target the Orin series, with Xavier NX paths kept
- CMake >= 3.16.3 and a C++17 compiler
- OpenCV >= 4.5
- Eigen3, yaml-cpp, fmt, spdlog, nlohmann_json
- CUDA + TensorRT for the main inference path (CUDA 12.6 on JetPack 6.x, 11.4 on Xavier NX)
- Hikrobot (needs MVS SDK), MindVision or USB camera
- USB serial link to the gimbal, mapped to `/dev/gimbal`
- Optional: OpenVINO Runtime, Ceres (power rune module needs both)
- Optional: ROS 2 for `standard_ros2` and some visualization

## Build and run

1. Install packages: `sudo apt install libeigen3-dev libyaml-cpp-dev libfmt-dev libspdlog-dev nlohmann-json3-dev`. Install OpenCV, CUDA, TensorRT and the camera SDK separately.
2. Configure: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`. On Xavier NX add `-DCMAKE_CUDA_ARCHITECTURES=72`; for ROS 2 add `-DENABLE_ROS2=ON`.
3. Build: `cmake --build build -j$(nproc)`.
4. Add your user to the `dialout` group and write a udev rule that maps your serial adapter to `/dev/gimbal`. For Hikrobot USB cameras the README also recommends a rule for vendor ID `2bdf`.
5. Edit `configs/standard3_tensorrt.yaml`: model and engine paths, camera name, exposure, gain, `com_port`, `can_interface` and calibration results. Set `enable_imshow: false` without a display.
6. Test detection and aiming with a camera or recorded files: `./build/auto_aim_test configs/standard3_tensorrt.yaml`.
7. Run the main program: `./build/standard configs/standard3_tensorrt.yaml`. With no argument it loads `configs/standard3.yaml`.
8. For start at boot, adapt `autostart.sh`, create the `autoaim.service` systemd unit given in the README, then run `sudo systemctl enable autoaim.service`.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/blob/main/readme.md) | Build, configuration, systemd setup and camera troubleshooting (Chinese) |
| [`src/`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/tree/main/src) | Entry points for the main and debug programs, including `standard.cpp` |
| `tasks/auto_aim/` | Main auto-aim module |
| `tasks/auto_aim/yolos/` | TensorRT detectors for YOLOv5, YOLOv8, YOLO11 and YOLO26 |
| `tasks/auto_buff/` | Power rune module; needs OpenVINO and Ceres |
| `tasks/omniperception/` | Omnidirectional perception module; needs OpenVINO |
| [`io/`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/tree/main/io) | Hikrobot, MindVision and USB camera drivers, serial, board and gimbal interfaces |
| [`configs/`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/tree/main/configs) | YAML files; start with `standard3_tensorrt.yaml` |
| [`calibration/`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/tree/main/calibration) | Camera and hand-eye calibration tools |
| [`debug/`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/tree/main/debug) | HTTP and WebSocket debug server with its web page files |
| [`tests/`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/tree/main/tests) | Camera, detector, PnP and planner test programs, some offline |
| [`autostart.sh`](https://github.com/SPR-Algorithm/SPR_Vision_26_OrinNX/blob/main/autostart.sh) | Boot script that sets the MVS and CUDA environment |

## Good to know

- No license is stated, so reuse terms are unknown. Ask the team before copying code.
- Some config files, including TensorRT model paths, use absolute paths such as `/home/spr/SPR_Vision_26/...`. `autostart.sh` and the systemd unit do too. Change them on any other machine.
- Camera matrix, distortion and the camera-to-gimbal transform are stored in the config. Recalibrate for your robot with `calibrate_camera` and `calibrate_handeye` or `calibrate_robotworld_handeye`.
- The boot script runs `auto_aim_debug_mpc`, not `standard`, after a 15 s wait for USB devices. The README does not explain how the two programs differ.
- The systemd unit uses `Restart=always`. Run `sudo systemctl stop autoaim.service` before you start the program by hand.
- If the Hikrobot camera works by hand but fails under systemd with `MV_CC_EnumDevices failed: 0x80000006`, first check that the MVS environment variables are set in `autostart.sh`.
- With `enable_web_debug: true` and `web_debug_port: 8080`, a browser at `http://<device-ip>:8080` shows image frames, detections and debug data. This works without a desktop on the Jetson.
- Default ARM build flags are `-O3 -march=armv8.2-a+fp16 -mtune=cortex-a78ae` with CUDA architecture 87 (Orin). The README gives no x86 build instructions.
- The README gives no frame rate, latency or hit rate, and does not describe the serial or CAN message format. Read `io/` to match your embedded controller.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
