# TianAim (gimbal_system): ROS 2 auto-aim on RDK X5 plus STM32F407 gimbal firmware

<!-- source: https://github.com/wxr-npu/gimbal_system_from_RM -->
<!-- section: vision/auto-aim -->
<!-- about: Tianbot auto-aim gimbal code: Hikvision camera, armor plate detection and UART bridge in ROS 2 on an RDK X5, with STM32F407 P/PI gimbal firmware and no target prediction yet. -->

Both halves of a Tianbot auto-aim gimbal: camera driver, armor plate detection and serial bridge in ROS 2/TROS on an RDK X5, plus STM32 yaw/pitch control firmware in C. The UART chain is called stable; USB CDC, prediction and the training loop are unfinished. Team and robot type are not stated.

[Repository](https://github.com/wxr-npu/gimbal_system_from_RM) · C · license: not stated · last change 2026-09-16

## What you need

- RDK X5 onboard computer
- STM32F407 main controller with HAL/CMSIS
- Hikrobot/Hikvision camera and its SDK
- ROS 2 Humble / TROS (`/opt/tros/humble`)
- `colcon` and `ament_cmake`
- `arm-none-eabi-gcc` and GNU Make
- UART link between onboard computer and STM32
- Python 3.10+ for data tools, `venv` advised

## Build and run

1. Install TROS Humble and the Hikrobot/Hikvision camera SDK on the RDK X5, and `arm-none-eabi-gcc` plus GNU Make for the firmware.
2. Build the ROS 2 side from the repository root: `bash scripts/build_ros2_mainline.sh`. It sources TROS and builds `hik_camera`, `rm_armor_detection` and `rm_gimbal_bridge` in `dev-branch/`.
3. Build the firmware: `bash scripts/build_firmware_mainline.sh`, or `make -C "Gimbal control"`. The README gives no flashing step.
4. Connect the onboard computer to the STM32 by UART, the default link.
5. Start only the serial bridge: `bash scripts/run_ros2_bridge.sh`. A tmux version is `dev-branch/scripts/start_rm_bridge_tmux.sh`.
6. Start the ROS 2 auto-aim side: `dev-branch/scripts/start_autoaim_tmux.sh`.
7. Optional USB CDC test: `dev-branch/scripts/usb_cdc_pitch_control_test.py`.
8. Optional data capture session: `python3 tools/capture/capture_session.py --config tools/capture/config.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wxr-npu/gimbal_system_from_RM/blob/main/README.md) | Overview, signal chain, build commands and roadmap |
| `docs/repo_audit.md` | Repository audit; the README lists it second in reading order |
| `dev-branch/README.md` | Guide to the ROS 2 workspace |
| `dev-branch/hik_camera` | Hikvision camera driver |
| `dev-branch/rm_armor_detection` | Armor plate detection node; visualizer in `src/visualizer.cpp` |
| `dev-branch/rm_gimbal_bridge/src/serial_bridge_node.cpp` | Bridge from detection results to the serial link |
| Gimbal control/README.md | Guide to the STM32 firmware |
| Gimbal control/Src/vision_input.c | Vision input on the STM32 |
| Gimbal control/Src/target_state.c | Target state handling |
| Gimbal control/Src/gimbal_task.c | Main yaw and pitch control logic |
| [`scripts/`](https://github.com/wxr-npu/gimbal_system_from_RM/tree/main/scripts) | Top-level build and run scripts |
| [`tools/`](https://github.com/wxr-npu/gimbal_system_from_RM/tree/main/tools) | Tools for data capture, labeling, training, evaluation and diagnostics |

## Good to know

- Data path: camera image, `rm_armor_detection`, topic `/dnn_node_sample`, `rm_gimbal_bridge`, UART frame, then `vision_input.c`, `target_state.c` and `gimbal_task.c` on the STM32.
- UART is the default stable link. USB CDC has basic two-way communication and minimal control working, but is still a migration test.
- Aiming uses a P/PI framework without target prediction. Prediction is a P2 roadmap item; Kalman, alpha-beta and LQR controllers are P3 evaluations.
- The README describes `firmware/`, `ros2_ws/`, `datasets/`, `models/`, `archive/` and `tianboard_s/`, but none is in the top-level listing. Working code is in `dev-branch/` and `Gimbal control/`.
- The capture script creates session folders and manifests and can import existing images. Live Hikvision capture is only a reserved interface, and the labeling, training and evaluation loop is still planned.
- The README does not cover flashing, wiring, motor models, gimbal mechanics, camera model, calibration or gain tuning. Check the two sub-READMEs before planning a port.
- The README gives no detection accuracy, frame rate, latency or aiming results.
- The firmware folder name contains a space, so quote `"Gimbal control"` in shell commands. The authors plan to move it to `firmware/stm32_gimbal_control/`, which would change paths.
- No license is stated, so reuse terms are unknown; ask the author before copying code. Created 2026-05-01, last changed 2026-09-16.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
