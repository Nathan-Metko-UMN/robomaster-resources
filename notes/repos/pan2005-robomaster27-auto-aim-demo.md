# Robomaster27 Auto Aim Demo: AprilTag gimbal tracking with MPC, STM32H723 (2027 season)

<!-- source: https://github.com/pan2005/Robomaster27_auto_aim_demo -->
<!-- section: vision/auto-aim -->
<!-- about: STM32H723 firmware and a Windows PyQt5 terminal that track AprilTags with a GM6020 gimbal using a 9-state filter and two-axis MPC; no armor plate detection or live firing. -->

Experimental demo that makes a two-axis GM6020 gimbal track AprilTags, using STM32H723 firmware and a Windows camera terminal. Covers manual mouse control, calibration, target prediction and MPC planning. It tracks tags, not armor plates, and never fires. Published by GitHub user pan2005; team not stated.

[Repository](https://github.com/pan2005/Robomaster27_auto_aim_demo) · C · 2027 · license: not stated · last change 2026-10-14

## What you need

- STM32H723 control board with USB CDC link to the PC
- Pitch/yaw gimbal with GM6020 motors, limited to ±90° per axis
- IMU on the gimbal (model not stated in the README)
- Hikrobot MV-CS016-10UC camera on its own USB3 port
- Windows 10 or 11 PC
- Hikrobot MVS with USB3 Vision driver and development components (not included)
- ARM GNU Toolchain, CMake and Ninja
- Python 3 with PyQt5, pyserial, numpy, opencv-python, PyYAML (installed by the start script)
- Debugger or flashing tool for the STM32

## Build and run

1. Install Hikrobot MVS and check in its client that the camera streams steadily. Device Manager error code 28 means the driver is not installed correctly.
2. Disconnect the shooter and remove all projectiles before any test.
3. Build the firmware from the repository root: `cmake --preset Debug`, then `cmake --build --preset Debug`.
4. Flash `build/Debug/Project1.elf` with your debugger and confirm the board appears as a CDC serial port.
5. Run `Tools\gimbal_terminal\run_terminal.bat`. It checks the MVS Python SDK, creates `.venv` and installs the Python packages. Select the camera and serial port in the window.
6. Calibrate camera intrinsics with a dot-pattern board, then camera-to-gimbal extrinsics. Press `F8` with the gimbal fully still to record each extrinsic sample. Details are in `Tools/gimbal_terminal/README.md`.
7. Left-click the image for mouse control. Right-click locks the valid AprilTag nearest the crosshair; right-click again stops tracking. Esc, emergency stop or loss of window focus disables the gimbal.
8. Run the PC tests: `Tools\gimbal_terminal\.venv\Scripts\python.exe -m unittest discover -s Tools/gimbal_terminal/tests -v`.

## Where things are

| Path | What is there |
|---|---|
| `Tools/gimbal_terminal/` | PyQt5 terminal: camera stream, tag tracking and operator controls |
| `Tools/gimbal_terminal/README.md` | Camera setup, intrinsic and extrinsic calibration, AprilTag operation |
| `Tools/gimbal_terminal/tests/` | PC tests for protocol, vision, prediction and planning |
| `Docs/USB_Protocol.md` | USB CDC protocol between the PC and the STM32 |
| [`Algorithm/`](https://github.com/pan2005/Robomaster27_auto_aim_demo/tree/main/Algorithm) | Algorithm code in the firmware |
| [`Modules/`](https://github.com/pan2005/Robomaster27_auto_aim_demo/tree/main/Modules) | Firmware modules; with BSP, Tasks and Algorithm it covers gimbal, IMU, control and protocol |
| [`Tasks/`](https://github.com/pan2005/Robomaster27_auto_aim_demo/tree/main/Tasks) | Firmware tasks |
| [`BSP/`](https://github.com/pan2005/Robomaster27_auto_aim_demo/tree/main/BSP) | Board support code |
| [`Experiments/`](https://github.com/pan2005/Robomaster27_auto_aim_demo/tree/main/Experiments) | System identification and speed test scripts, without the large raw data files |
| [`Project1.ioc`](https://github.com/pan2005/Robomaster27_auto_aim_demo/blob/main/Project1.ioc) | STM32CubeMX project with the board configuration |
| [`CMakePresets.json`](https://github.com/pan2005/Robomaster27_auto_aim_demo/blob/main/CMakePresets.json) | Firmware build presets, including Debug |
| [`daplink.cfg`](https://github.com/pan2005/Robomaster27_auto_aim_demo/blob/main/daplink.cfg) | Debug probe configuration file, by its name for DAPLink; the README does not explain it |

## Good to know

- Only AprilTag 36h11 targets are detected. There is no armor plate detector, so match use needs a new detector and target model.
- The `fire` decision is shown, logged and sent in the protocol status, but the STM32 shooter GPIO stays disabled. The author asks for an independent hardware emergency stop and a safety circuit before connecting a shooter.
- Vision chain: subpixel corners, IPPE Square PnP, predicted region of interest, then a 9-state world-frame filter for position, velocity and acceleration. The two-axis MPC uses 10 ms steps over a 1 s horizon.
- Known problem: a brief invalid target during auto tracking disables the gimbal and resets the controller, which can cause slight jerks. The author suggests a short HOLD state as the fix.
- Trajectory uses a fixed 15 m/s muzzle speed and no air drag. Muzzle speed, firing delay and muzzle extrinsics must be measured before live fire.
- The supplied calibration YAML files fit only the author's prototype. Recalibrate after any change of lens, focus, resolution, camera mount, IMU or gimbal structure.
- Camera defaults are 8000 us exposure and 16.08 dB gain, with the image rotated 90° clockwise. A 200 ms heartbeat timeout or serial disconnect disables the gimbal. After IMU warm-up, 2000 still samples set the gyro bias, so keep the gimbal still.
- Separate CMake options `SYSTEM_IDENTIFICATION_MODE` and `VELOCITY_CONTROL_TEST_MODE` build test firmware. Those builds are not for use with the terminal protocol.
- No license is stated for the repository. The README gives no tracking accuracy or latency results, wiring guide or board model. The vision and planning approach draws on TongjiSuperPower/sp_vision_25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
