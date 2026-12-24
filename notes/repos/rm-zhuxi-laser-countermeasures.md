# Laser-Countermeasures: radar station anti-drone laser tracker, NCST Horizon code, 2026

<!-- source: https://github.com/RM-ZHUXI/Laser-Countermeasures -->
<!-- section: vision/radar -->
<!-- about: Radar station software that tracks drones with a camera and aims a laser through a two-axis gimbal; a lightly modified copy of NCST Horizon's 2026 code with a demo detector. -->

Onboard computer software that finds a drone in a camera image and steers a two-axis gimbal so a laser stays on it, for the radar station. It is a lightly modified copy of the 2026 LaserTracking release by team Horizon (North China University of Science and Technology). The detector is only a test demo.

[Repository](https://github.com/RM-ZHUXI/Laser-Countermeasures) · C · 2026 · license: AGPL-3.0 · last change 2026-04-30

## What you need

- Ubuntu 22.04 (recommended) on an x86_64 computer with USB 3.0
- OpenCV 4.x (tested with 4.5.4)
- Hikvision MVS SDK, expected at `/opt/MVS`
- Optional: NVIDIA RTX GPU with CUDA and TensorRT (tested: RTX 3060 Mobile, CUDA 13.0, TensorRT 10.14.1)
- Camera: Hikvision MV-CS200-10UMUC (USB 3.0); a high-frame-rate model is advised instead
- Lens: MVL-KF3528M-12MP, 35 mm
- Visible laser module, 635 to 685 nm, dot, line or cross pattern
- Two-axis gimbal with GM6020 motors (example model) and an STM32F103C8T6 board, linked by UART
- TB48S battery for gimbal and laser

## Build and run

1. Install OpenCV 4.x and the Hikvision MVS SDK. Add CUDA and TensorRT if you want GPU detection. The SDK path is set with `-DMVS_ROOT=/opt/MVS`.
2. Build from the `src` folder: `mkdir -p build && cd build && cmake .. && make -j$(nproc)`. Programs land in `src/build/<module>/`.
3. Set the camera in `src/hik_camera/config/config.yaml`, the detection backend in `src/detector/config/detector.yaml`, and the control parameters in `src/control/config/control.yaml`.
4. Calibrate: in `src/build/tool/boresight_calibrator`, run `./boresight_calibrator` with `--camera-config`, `--detector-config`, `--boresight-config` and `--boresight-out ./boresight.yaml`.
5. With a fixed target and a stable detection box, move the red cross onto the laser dot, save `u_L/v_L`, and copy them into `control.yaml`.
6. From `src/build/control`, start `./control_system_demo` with `--camera-config`, `--detector-config` and `--control-config` pointing to the three YAML files, plus `--port /dev/ttyACM0 --baud 115200 --send-hz 400`.
7. If the serial port does not open, check the device name and permissions. If nothing is detected, check detector settings, lighting, target color and exposure. Terminal output is appended to `src/log/log.txt`.

## Where things are

| Path | What is there |
|---|---|
| `src/CMakeLists.txt` | Top-level build file |
| `src/control/` | Turns pixel error into gimbal angle commands, searches for lost targets, and holds the full system demo |
| `src/control/config/control.yaml` | Control parameters and the laser position `u_L/v_L` |
| `src/detector/` | Target detection by classical vision or TensorRT; settings in `config/detector.yaml` |
| `src/hik_camera/` | Hikvision camera driver with CPU or GPU demosaicing and zero-copy; settings in `config/config.yaml` |
| `src/gimbal_serial/` | Serial link: receives gimbal state, sends commands |
| `src/common/` | Shared data types and configuration reading |
| `src/tool/boresight_calibrator/` | Tool that aligns the camera image with the laser and outputs `u_L/v_L` |
| `src/tool/parallax_estimator/` | Tool that estimates distance from parallax |
| [`docs/`](https://github.com/RM-ZHUXI/Laser-Countermeasures/tree/main/docs) | Documentation folder; contents not described in the README |

## Good to know

- The GitHub description says only that small modifications were made. The README does not say what changed, so compare with the original Horizon release before choosing this copy.
- The detector is a placeholder. The authors planned to replace the detection model for competition, so expect to supply and tune your own.
- The MV-CS200 has high resolution but a low frame rate, which caused visible tracking delay in the authors' tests. They recommend a high-frame-rate industrial camera.
- The calibration values `u_L/v_L` depend on distance. Calibrate at the range where you expect to work.
- A GPU is not required, but the authors strongly recommend one for high-frame-rate detection and closed-loop control.
- The gimbal firmware is not in the described structure. The README links it separately: https://github.com/NCST-Horizon-RM/Horizon_frame_f1
- The README gives no tracking accuracy, working range, latency or frame rate figures, and does not document the serial packet format.
- The README gives no laser power rating or eye safety guidance. Check both, and the current rules, before powering a laser.
- License is AGPL-3.0. The README states that use, modification and redistribution are permitted under its terms and that complete corresponding source must be made available.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
