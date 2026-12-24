# 2026_Chassis_TinyCake: mecanum and omni wheel chassis firmware for DJI C-board, 2026

<!-- source: https://github.com/Hrmys3/2026_Chassis_TinyCake -->
<!-- section: embedded/chassis-control -->
<!-- about: C++17 and FreeRTOS firmware for a DJI C-board that drives a four-wheel mecanum or omni wheel chassis with M3508 motors, using DT7 or FS-i6X remote input or gimbal data. -->

Embedded C++ firmware that drives a four-wheel mecanum or omni wheel chassis with M3508 motors from a DJI C-board. It runs from a remote control for testing, or from gimbal data in matches. The project file name and README suggest a teaching example; the team is not named.

[Repository](https://github.com/Hrmys3/2026_Chassis_TinyCake) · C · 2026 · license: not stated · last change 2025-11-21

## What you need

- DJI RoboMaster C-board (STM32F407IGHx, Cortex-M4)
- 4 DJI M3508 wheel motors with ESCs on CAN
- Four mecanum wheels or four omni wheels
- Remote: DT7 with DR16 receiver, or FlySky FS-i6X with iA10B receiver
- DAPLink or another compatible debug probe
- `arm-none-eabi-gcc` toolchain and CMake (C++17, C11)
- STM32 HAL, FreeRTOS and ARM DSP library (README places them in `Drivers/` and `Middlewares/`)
- VOFA serial plotter for debug output (optional)

## Build and run

1. Set the wheel type, mecanum (`MECANUM_WHEEL`) or omni (`OMNI_WHEEL`), through the `chassis_type` variable in `User/Framework/chassisc/chassisc.hpp`.
2. Choose the control source, remote or gimbal data, by macro. The README names line 11 of `chassisc.cpp` in one place and `chassisc.hpp` in another, so check both.
3. Select the remote model by macro in `User/Framework/remotec/remotec.hpp`.
4. Review the motor PID values in `motorc.hpp` and the chassis PID values in `chassisc.hpp`.
5. Build with CMake and `arm-none-eabi-gcc`. The output is a .HEX and a .BIN file. The README gives no exact commands.
6. Flash with a DAPLink or compatible probe. `daplink.cfg` is in the repository root, but the README does not explain its use.
7. For the FlySky remote, put all four switches fully up and the left stick fully down before turning it on.
8. Lift the robot so the wheels touch nothing for the first test, and keep it lifted until its behavior is confirmed safe.

## Where things are

| Path | What is there |
|---|---|
| `User/Framework/chassisc/` | Chassis logic: forward and inverse kinematics, speed and acceleration control, wheel type, chassis PID values |
| `User/Framework/motorc/` | Single-motor class: encoder data processing, speed loop, motor PID values |
| `User/Framework/pidc/` | Positional and incremental PID controllers |
| `User/Framework/remotec/` | DT7 and FS-i6X parsing, conversion to chassis target speeds, remote selection macro |
| `User/Framework/remotec/remote_readme.md` | Control layout for the FS-i6X remote |
| `User/Tasks/chassis_task` | Main FreeRTOS tasks |
| `User/MCUDriver/` | CAN, LED and UART drivers |
| [`control_logic.png`](https://github.com/Hrmys3/2026_Chassis_TinyCake/blob/main/control_logic.png) | Image in the root, probably the control block diagram shown in the README |
| [`EGA_ChassisExample.ioc`](https://github.com/Hrmys3/2026_Chassis_TinyCake/blob/main/EGA_ChassisExample.ioc) | STM32CubeMX project with pin and peripheral settings |
| [`CMakeLists.txt`](https://github.com/Hrmys3/2026_Chassis_TinyCake/blob/main/CMakeLists.txt) | Build configuration |
| [`daplink.cfg`](https://github.com/Hrmys3/2026_Chassis_TinyCake/blob/main/daplink.cfg) | Debug probe configuration |

## Good to know

- Known bug: the UART link sometimes receives out-of-order data and remote control stops working. The only fix given is to press the reset button on the C-board.
- Remote-only control is meant for testing. In matches the chassis should take its commands from the gimbal, which requires changing a macro.
- Spinning is not supported when the chassis runs without a gimbal.
- The README does not mention power limit control, a supercapacitor or referee system data. Check the code before planning to use it in a match.
- Call `usart_printf` only once per control loop, because a new call must not start while data is still being sent. The README also warns against adding `HAL_Delay` after it.
- If VOFA shows no data, check the port and baud rate. FireWater format needs commas between values and a newline at the end.
- Wheel size, chassis dimensions, CAN IDs and test results are not given in the README. Check the geometry, IDs and PID values in the code before using another robot.
- No license is stated, so ask the author about reuse terms. The repository was created on 2025-11-19 and last changed on 2025-11-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
