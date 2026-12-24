# RoboMaster_S27: engineer robot arm firmware, ATS team, 2027 season

<!-- source: https://github.com/aojoe-Q/RoboMaster_S27 -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32H723 firmware for the ATS 2027 engineer arm, with a USB link to ROS 2 and MoveIt2, DJI/LK/HT motor control and gripper homing by stall. -->

Embedded control firmware for the arm of the ATS (Anhui Institute of Information Technology) S27 engineer. It sends arm motor data over USB serial to a computer where ROS 2 and MoveIt2 plan paths, and receives position commands back. In active development; the ROS 2 code is in a separate repository.

[Repository](https://github.com/aojoe-Q/RoboMaster_S27) · C · ATS (Anhui Institute of Information Technology) · 2027 · license: not stated · last change 2026-12-20

## What you need

- STM32H723VGT6 main controller
- DJI, LK and HT motors on CAN
- BMI088 IMU (driver included)
- Onboard computer with ROS 2 and MoveIt2, connected by USB
- Linux build: cmake, make, gcc-arm-none-eabi, libnewlib-arm-none-eabi
- Windows build: Keil with ARMCLANG, or CMake, Ninja and arm-none-eabi-gcc (14.3.1 tested)
- Python 3.13 and pyOCD for the Windows setup
- Debug probe supported by pyOCD, or STM32CubeProgrammer for flashing
- VS Code (optional, build and debug tasks included)

## Build and run

1. Linux: install tools with `sudo apt install cmake make gcc-arm-none-eabi libnewlib-arm-none-eabi`, then run `bash cmake/build.sh` (add `Release` for a release build). Output goes to `build/Linux-Debug/` or `build/Linux-Release/`.
2. Windows with GCC: run `.\cmake\build.ps1`, or `cmake --preset Debug` then `cmake --build --preset Debug`. Output goes to `build/Debug/`.
3. Windows with Keil: open `MDK-ARM/project.uvprojx` and press F7.
4. VS Code on Linux: run `bash tools/setup-linux-debug.sh`, reload, then press F5 to build, flash and debug.
5. VS Code on Windows: run `powershell -File tools/setup-vscode.ps1 -Check` to list missing tools, run it again without `-Check`, then fully restart VS Code.
6. Flash with pyOCD or STM32CubeProgrammer. The settings are in `.vscode/tasks.json`.
7. Run the regression tests on a PC, no hardware needed: `python tools/selftest/run_regression_selftest.py`.
8. For path planning, get the ROS 2 side from `aojoe-Q/ARM_ROS`. Rebuild both sides with USB protocol V3, then flash the firmware.

## Where things are

| Path | What is there |
|---|---|
| [`APP/`](https://github.com/aojoe-Q/RoboMaster_S27/tree/main/APP) | Arm task, motor task, USB protocol, multi-turn position storage, mode parsing |
| `APP/Arm_L_task.c` | Main arm control task, including gripper homing and joint ramps |
| `APP/arm_output.h` | Motor output layer: 250 Hz publishing, enable state machine, 200 ms feedback timeout |
| `Application/Task/` | CAN, control, detect and INS tasks, plus `Config.h`. The changelog says the control and INS tasks were commented out to free stack memory |
| [`Components/`](https://github.com/aojoe-Q/RoboMaster_S27/tree/main/Components) | Algorithms (CRC, Kalman, RLS) and drivers for motors, BMI088, remote control, referee system and video link |
| [`BSP/`](https://github.com/aojoe-Q/RoboMaster_S27/tree/main/BSP) | Board peripherals: CAN, UART, SPI, ADC, PWM, GPIO |
| [`S27.ioc`](https://github.com/aojoe-Q/RoboMaster_S27/blob/main/S27.ioc) | STM32CubeMX project that generates `Core/` |
| [`cmake/`](https://github.com/aojoe-Q/RoboMaster_S27/tree/main/cmake) | GCC toolchain file, build scripts and build notes |
| [`MDK-ARM/`](https://github.com/aojoe-Q/RoboMaster_S27/tree/main/MDK-ARM) | Keil project and scatter file |
| `tools/selftest/` | Regression tests that run on a PC |
| [`PC_MODE.md`](https://github.com/aojoe-Q/RoboMaster_S27/blob/main/PC_MODE.md) | How the computer takes over the arm: three stages, tests and rollback |
| [`docs/`](https://github.com/aojoe-Q/RoboMaster_S27/tree/main/docs) | Setup guides, including `LINUX_DEBUG.md` and `VSCODE_SETUP.md` |

## Good to know

- USB protocol V3 (2026-12-06) has a 92-byte position command with torque feedforward for six joints. It does not work with V2.
- In V3 the firmware's limiting, rate limiting and output gating are off by default, and joint 8 torque is fixed at zero. The changelog says to pass the PC tests and firmware build first, then test the full link with motor output suppressed.
- PC mode has three states: no torque until the first target arrives, tracking, and holding position when targets are lost.
- The leadscrew gripper finds zero by pushing at constant torque until it stalls. The code checks that it moved, stalled and is still enabled before accepting the zero.
- Joint limits, gains (for example J2 KP 700, KD 10) and pick-and-place poses are tuned for this arm. Another arm needs its own values.
- The first GCC build used 91,956 B of flash and 97,512 B of DTCM. Keil and CMake builds are separate, so added or removed source files must be changed in both.
- Power-off storage of multi-turn positions is on a separate branch. Before merging it, reserve flash sectors 6 and 7 (256 KB from `0x080C0000`) in the GCC linker script, or firmware can overwrite saved data.
- No license is stated. The README says the `LICENSE` file was deleted in a cleanup and can be restored from commit `62fce24`; its terms are not given.
- The README gives no wiring diagram, CAN ID list, arm drawings or exact motor models. The documentation shown is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
