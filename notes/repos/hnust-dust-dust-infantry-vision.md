# Dust Infantry Vision: C++17 infantry auto-aim, Dust (HNUST), season 2026

<!-- source: https://github.com/HNUST-Dust/Dust_infantry_vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 infantry auto-aim by team Dust (HNUST) with OpenVINO or TensorRT detection, 11-state EKF, 500 Hz TinyMPC planning, serial or EtherCAT gimbal link, and calibration and replay tools. -->

Complete auto-aim program for infantry robots by team Dust of Hunan University of Science and Technology. It covers camera capture, armor plate detection, PnP, 11-state EKF tracking, trajectory prediction, TinyMPC yaw/pitch planning and the gimbal link, plus calibration, replay and test tools.

[Repository](https://github.com/HNUST-Dust/Dust_infantry_vision) · C++ · Dust (Hunan University of Science and Technology) · 2026 · license: not stated · last change 2026-12-17 · **[Code tour](../code-tours/hnust-dust-dust-infantry-vision.md)**

## What you need

- Ubuntu 22.04 x86_64
- CMake 3.21+ and Ninja for the presets
- OpenVINO 2024.6.0 (default inference backend)
- Optional: NVIDIA GPU with CUDA 12 and TensorRT 10
- HikRobot camera with MVS SDK in `/opt/MVS`, or MindVision camera (library included)
- OpenCV, Eigen, fmt, spdlog, yaml-cpp, nlohmann-json
- Gimbal controller on serial `/dev/gimbal`, or an EtherCAT control process using shared memory
- Optional: Foxglove C++ SDK 0.27.0, fetched by CMake on first use
- Optional for planner precision script: Python with numpy, scipy, osqp 1.0+

## Build and run

1. Install the apt packages listed in the README, unpack OpenVINO 2024.6.0 under `/opt/intel` and link it as `/opt/intel/openvino_2024.6.0`, and install the camera SDK. Run all commands from the repository root.
2. Smallest check, no camera SDK or OpenVINO: `cmake --preset tools-tests`, `cmake --build --preset tools-tests`, `ctest --preset tools-tests`. Use `offline-tests` the same way for the algorithm tests.
3. Full build: `cmake --preset robot`, then `cmake --build --preset robot -j$(nproc)`. Programs are written to `build-ninja/`.
4. Try the demo video without hardware (needs a display): `./build-ninja/auto_aim_test configs/standard3.yaml assets/demo/demo`
5. Copy `configs/standard3.yaml` (serial) or `configs/heavy_robot.yaml` (EtherCAT) and set camera, `vid_pid`, gimbal frame, calibration and offsets. Serial robots: change `gimbal_transport` to `serial` in `configs/calibration.yaml`.
6. Calibrate: collect images with `./build-ninja/capture configs/calibration.yaml --output-folder=assets/img_with_q_synced --headless=false --foxglove=false`, then run `calibrate_camera` and `calibrate_handeye` on that folder.
7. Start on a serial robot: `source /opt/intel/openvino_2024.6.0/setupvars.sh`, then `./build-ninja/infantry configs/standard3.yaml`
8. For start at boot, edit the paths in `systemd/infantry.service`, set `runtime.headless: true`, copy it to `/etc/systemd/system/` and enable it.

## Where things are

| Path | What is there |
|---|---|
| `docs/architecture.md` | Build targets, telemetry fields, MPC modes and directional fire tolerance |
| `src/infantry.cpp` | Main program entry; takes only a config path or `-h` |
| `src/auto_aim_runtime.cpp` | Five-thread runtime, control and fire timeouts, shutdown |
| `tasks/auto_aim/detection/` | YOLOv5 and traditional detection, number classifier, dynamic ROI, async inference |
| `tasks/auto_aim/tracking/` | Target model, 11-state EKF and tracker state machine |
| `tasks/auto_aim/planner/` | Plate selection, trajectory iteration, TinyMPC and fire decision |
| `io/gimbal/` | Serial and EtherCAT gimbal interface; `gimbal.hpp` defines the serial frame |
| `io/ethercat/mailbox_protocol.hpp` | Shared memory layout v3 for the EtherCAT link |
| [`configs/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/main/configs) | YAML files for two robots, the simulator and calibration |
| [`calibration/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/main/calibration) | Image capture, camera and hand-eye calibration, video splitting |
| [`assets/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/main/assets) | YOLOv5 models, digit classifier, demo video with gimbal poses |
| [`tests/`](https://github.com/HNUST-Dust/Dust_infantry_vision/tree/main/tests) | Unit and offline tests; `tests/manual/` has replay and hardware tools |

## Good to know

- Planning and sending each run at 500 Hz, telemetry at 50 Hz. The planner outputs an absolute target, and the send thread recomputes the relative angle from the latest gimbal feedback.
- Each image carries the gimbal pose interpolated at its capture time. If no valid pose is available within the 20 ms limits, the frame is skipped and control pauses.
- Default timeouts: firing stops 100 ms after the last real match, control stops after 200 ms, after 100 ms without gimbal feedback, or when a plan is older than 20 ms.
- Your embedded controller must match the protocol: a 44-byte serial upload frame with CRC16, or the 88-byte EtherCAT shared memory region, version `0x48520003`.
- The EtherCAT control program is not in this repository. The README runs it from `/home/nuc/igh-ecat/Heavy_Robot`. Its shared memory belongs to root (mode 0600), so vision must also run as root.
- The omnidirectional perception code in `tasks/omniperception/` is not built, and the USB camera driver is not connected to the camera factory. The README does not list power rune support.
- Simulation uses the separate Talos simulator (`bevy_robomaster_simulator`) and needs Cargo and `ENABLE_SIMULATOR=ON`.
- TensorRT `.engine` files are not included; convert `assets/0526.onnx` on the target machine. The README gives no conversion command.
- No license is stated, so ask the team before reusing code. The README gives no hit rate, latency or detection accuracy figures.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
