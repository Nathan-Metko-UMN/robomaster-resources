# Wheat: mecanum infantry firmware on STM32F405, Xiamen University RCS, season 2026

<!-- source: https://github.com/OHHHHHHei/Wheat -->
<!-- section: embedded/robot-code -->
<!-- about: C++ FreeRTOS firmware for Xiamen University RCS's 2026 mecanum wheel infantry on STM32F405, with 1 kHz control and drivers for DJI, Damiao and HT motors. -->

Embedded control firmware in C++ for the 2026 mecanum wheel infantry of team RCS, Xiamen University. It runs chassis, gimbal, shooter and supercapacitor control as FreeRTOS tasks. The README does not say how complete or tested it is.

[Repository](https://github.com/OHHHHHHei/Wheat) · C++ · RCS (Xiamen University) · 2026 · license: not stated · last change 2026-03-14

## What you need

- Main controller with STM32F405RG or STM32F405ZGT6, depending on the board
- Visual Studio 2019 or 2022 with the VisualGDB plugin
- ARM-GCC toolchain
- ST-Link or J-Link debugger
- FreeRTOS
- DJI motors such as 3508 and 6020
- Damiao and HT (Haitai) motors; models not stated
- Remote control receiver, IMU and referee system link; models not stated
- Supercapacitor module; model not stated

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/OHHHHHHei/Wheat/blob/master/README.md) | Overview in Chinese: tools, task table, module list, directory sketch |
| [`FreeRTOS.sln`](https://github.com/OHHHHHHei/Wheat/blob/master/FreeRTOS.sln) | Visual Studio solution file for the project |
| [`STM32F405/`](https://github.com/OHHHHHHei/Wheat/tree/master/STM32F405) | Core source code directory |
| `STM32F405/taskslist.cpp` | FreeRTOS task definitions and scheduling; the README's entry point to the architecture |
| `STM32F405/control.cpp` | Overall robot control logic |
| [`.visualgdb/`](https://github.com/OHHHHHHei/Wheat/tree/master/.visualgdb) | VisualGDB folder at the repository root; the README does not describe it |

## Good to know

- The README lists tools but gives no build, flash or configuration steps, and no wiring, CAN ID or pin information.
- ControlTask (chassis, gimbal and shooter calculations) and CanTransmitTask both run at 1000 Hz with high priority. CAN sending is time-shared between chassis, gimbal and Damiao motor data.
- MotorUpdateTask handles CAN feedback at 500 Hz, high priority. DecodeTask reads remote control, IMU and referee system data at 200 Hz, medium priority. ArmTask runs at low priority for Damiao motor setup and power module communication.
- Control code includes PID (`pid.h`), feedforward (`pid_feedforward.cpp`) and a Kalman filter (`kalman.h`) described as being for prediction or data smoothing.
- The README marks the `algorithm/`, `device/` and `driver/` subfolders as suggested tidying, so the real source files may not be sorted that way.
- The README reports no measured results, tuning values or known problems.
- The README does not explain how to adapt the code to another robot. Expect to check the chip variant, motor types and control parameters in the source.
- No license is stated, so reuse terms are unclear; ask the team before reusing code.
- The last recorded change is 2026-03-14. The README names no newer version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
