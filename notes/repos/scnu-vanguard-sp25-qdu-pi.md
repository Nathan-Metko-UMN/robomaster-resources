# SP25 auto-aim on Raspberry Pi 5 + Hailo-8L, VANGUARD (South China Normal University, Foshan Campus)

<!-- source: https://github.com/SCNU-Vanguard/sp25_qdu_pi -->
<!-- section: vision/deployment -->
<!-- about: Infantry auto-aim from Tongji's SP25 code, ported to Raspberry Pi 5 and Hailo-8L with QDU serial communication; about 100 FPS on the bench, not yet validated on a robot. -->

Infantry auto-aim: Tongji University's SP25 vision code ported to a Raspberry Pi 5 with a Hailo-8L accelerator, a Hikrobot camera and Qingdao University (QDU) serial firmware. The vision chain runs on the bench. Mounting calibration and closed-loop tests on a robot are not done.

[Repository](https://github.com/SCNU-Vanguard/sp25_qdu_pi) · C++ · VANGUARD (South China Normal University, Foshan Campus) · license: MIT · last change 2026-09-29

## What you need

- Raspberry Pi 5, 2 GiB RAM, ARM64
- Hailo-8L accelerator on PCIe
- Hikrobot MV-CS016-10UC camera with 8 mm lens, plus the ARM64 Hikrobot SDK
- RoboMaster C board running QDU firmware, USB CDC serial, SharedTopic protocol
- Debian 13 (trixie), no desktop needed
- HailoRT 4.24.0 exactly (enforced by CMake)
- Detection model `szu_int16_head_l.hef`, input 640x512 RGB
- C++17, CMake, OpenCV, Eigen3, yaml-cpp, fmt, spdlog, nlohmann-json
- No ROS for the default infantry chain

## Build and run

1. Install the dependencies, HailoRT, camera SDK and model on the Pi, and put the source in `~/sp_vision_25-main`. The environment guide in the repository root is in Chinese.
2. Edit `configs/standard3.yaml`: set `hef_path`, `serial_number`, `qdu_communication.device` and `enemy_color`. The committed model path and serial number belong to the team's test machine.
3. In the source folder, configure the build: `cmake -S . -B build/pi-standard`
4. Build: `cmake --build build/pi-standard --target standard standard_readonly -j2`. Use `-j1` if the 2 GiB Pi runs out of memory.
5. Connect a C board that streams valid attitude data, then run without serial output: `./build/pi-standard/standard_readonly configs/standard3.yaml --seconds=30 --preview-port=8080`
6. Open `http://<Pi IP>:8080/` on a PC in the same network. Expect a live preview, growing `rx_q`, `pipeline_fps` above 0 and `tx=0` at the end. `det=0` is normal with no target.
7. Without a C board, use the attitude simulator from section 2.1 of the command manual. It still needs the real camera and Hailo.
8. To send aim commands, use the `standard` program (command manual, section 1). Run only one program at a time on the camera, Hailo and serial port.

## Where things are

| Path | What is there |
|---|---|
| `configs/standard3.yaml` | Infantry settings: model path, camera serial number, serial device, enemy color |
| [`src/`](https://github.com/SCNU-Vanguard/sp25_qdu_pi/tree/feat/calibration-web-reuse/src) | Program entry points, including `standard` and `standard_readonly` |
| `tasks/auto_aim/` | SP25 pose solver, tracker, target model and aimer |
| `tasks/auto_aim/hailo/` | HailoRT wrapper: model loading, inference, output decoding |
| `tasks/auto_aim/yolo.cpp` | Adapter from the QDU model output to SP25 armor plate data |
| `tasks/auto_aim/lightbar_refiner.cpp` | Corrects light bar corner points after detection |
| `io/hikrobot/` | Hikrobot camera driver adapted to the ARM64 SDK |
| [`io/`](https://github.com/SCNU-Vanguard/sp25_qdu_pi/tree/feat/calibration-web-reuse/io) | Camera frame management, and QDU serial code in the `qdu_shared_topic*` files |
| [`calibration/`](https://github.com/SCNU-Vanguard/sp25_qdu_pi/tree/feat/calibration-web-reuse/calibration) | Image capture, camera intrinsic and hand-eye calibration |
| [`tools/`](https://github.com/SCNU-Vanguard/sp25_qdu_pi/tree/feat/calibration-web-reuse/tools) | Shared utilities: math, logging, browser preview, performance statistics |
| [`tests/`](https://github.com/SCNU-Vanguard/sp25_qdu_pi/tree/feat/calibration-web-reuse/tests) | Offline regression, replay and manual hardware diagnostics |
| [`autostart.sh`](https://github.com/SCNU-Vanguard/sp25_qdu_pi/blob/feat/calibration-web-reuse/autostart.sh) | Runs a camera diagnostic only; it does not start the full vision program at boot |

## Good to know

- The README describes the team's local version. It says the default branch source was not yet synced, so listed features and commands may not match the code you clone. Several `docs/` files it cites were not uploaded.
- Safety: `auto_fire: false` only stops fire requests. The `standard` program can still move the gimbal. Only `standard_readonly` blocks all serial output in code.
- Recorded speed: about 99.3 and 100.2 FPS in two 30 s runs, with the camera near 120 FPS, simulated attitude, preview on and a target almost always in view. The default config sets the camera to 100 FPS.
- Mean frame age was 15.41 ms in the 100.2 FPS run, from image arrival at the Pi to a computed aim command. Full exposure, image transfer and embedded control delays are not included.
- Camera intrinsic calibration reached 0.0417 px reprojection error (8 mm lens, 720x540, 2x2 downsampling, rotated 180 degrees). Repeat it for your own camera and lens.
- Camera mounting rotation, translation and IMU axis mapping still contain placeholder values. Measure and calibrate them on your robot before trusting the aim.
- Known problem: in handheld tests with one armor plate, the four-plate target model sometimes changed size and corner points were unstable. The cause is not found.
- Sentry, drone, MPC and power rune code is kept from SP25 but not validated on this platform. Each needs its own model, devices and process, not just a copied infantry YAML. `autostart.sh` only runs a camera diagnostic.
- MIT license, with the original SP25 copyright notice kept. SDKs, models and dependencies have their own terms. The repository is not a one-step installer: system drivers and the HEF model are not included.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
