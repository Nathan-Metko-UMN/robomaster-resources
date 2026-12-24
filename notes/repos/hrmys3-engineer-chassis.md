# Engineer_Chassis: mecanum and omni wheel chassis firmware for the DJI Type C board

<!-- source: https://github.com/Hrmys3/Engineer_Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: C++17 firmware for a four-wheel mecanum or omni wheel chassis with M3508 motors on the Type C board, driven by a DT7 or FS-i6X remote or by gimbal data. -->

Embedded C++ firmware that drives a four-wheel mecanum or omni wheel chassis with four M3508 motors. GitHub describes it as chassis code for an "engineer plan"; it is not clear whether that means the engineer robot or a training program. The team is not stated. It covers the chassis only, with no arm or gimbal code described.

[Repository](https://github.com/Hrmys3/Engineer_Chassis) · C · license: not stated · last change 2025-12-06

## What you need

- DJI RoboMaster Type C board (STM32F407IGHx, Cortex-M4)
- Four M3508 motors with CAN ESCs
- Mecanum wheels or omni wheels, four of one type
- Remote: DT7 with DR16 receiver, or FlySky FS-i6X with iA10B receiver
- DAP-Link or another compatible debug probe
- arm-none-eabi-gcc with C++17 and C11 support
- CMake
- STM32 HAL, FreeRTOS and ARM DSP library (README places them in Drivers/ and Middlewares/)
- VOFA serial plotter for debugging (optional)

## Build and run

1. Set the wheel type, `MECANUM_WHEEL` or `OMNI_WHEEL`, through the `chassis_type` variable in `User/Framework/chassisc/chassisc.hpp`.
2. Choose remote or gimbal-board input with the control-source macro. The README gives two locations: line 11 of `chassisc.cpp` and `chassisc.hpp`. Check both.
3. Select the remote model with the macro in `User/Framework/remotec/remotec.hpp`. FS-i6X controls are explained in `User/Framework/remotec/remote_readme.md`.
4. Review the PID values: motor gains in `User/Framework/motorc/motorc.hpp`, chassis gains in `User/Framework/chassisc/chassisc.hpp`.
5. Build with CMake and `arm-none-eabi-gcc` from the top-level `CMakeLists.txt`. The README gives no exact commands.
6. Flash the generated .HEX or .BIN file with DAP-Link or a compatible probe. `daplink.cfg` is in the top level.
7. For the first test, put the chassis on a stand with all wheels clear of any object.
8. To power on the FlySky remote, put all four switches fully up and the left stick fully down.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Hrmys3/Engineer_Chassis/blob/main/README.md) | Chinese overview, configuration points and troubleshooting |
| [`control_logic.png`](https://github.com/Hrmys3/Engineer_Chassis/blob/main/control_logic.png) | Image in the top level, probably the control block diagram shown in the README |
| `User/Framework/chassisc/` | Chassis class: forward and inverse kinematics, speed and acceleration control, wheel type setting |
| `User/Framework/motorc/` | Single-motor class: encoder processing, speed loop, motor PID values |
| `User/Framework/pidc/` | Positional and incremental PID controllers |
| `User/Framework/remotec/` | DT7 and FS-i6X parsing, conversion of stick input to target speeds, FS-i6X guide |
| `User/MCUDriver/` | CAN, LED and UART drivers |
| `User/Tasks/chassis_task` | Main FreeRTOS chassis task |
| [`EGA_ChassisExample.ioc`](https://github.com/Hrmys3/Engineer_Chassis/blob/main/EGA_ChassisExample.ioc) | STM32CubeMX configuration for pins and peripherals |
| [`CMakeLists.txt`](https://github.com/Hrmys3/Engineer_Chassis/blob/main/CMakeLists.txt) | Build configuration |
| [`daplink.cfg`](https://github.com/Hrmys3/Engineer_Chassis/blob/main/daplink.cfg) | Debug probe configuration |

## Good to know

- Direct remote control is a supported mode, but the README says that in matches the chassis takes its commands from the gimbal, not from the remote. Change the macro before competition use.
- Spinning is not supported when the chassis runs without a gimbal.
- Known bug: the UART link sometimes receives out-of-order data, so the remote stops controlling the robot. First check that the remote model macro is correct, then press the reset button on the Type C board.
- If the chassis runs away, keep it on a stand and print values over serial, tracing step by step from the control data to find the cause.
- Debug printing: call `usart_printf` only once per control loop, because a new call during transmission corrupts the output. Do not add `HAL_Delay` after it.
- If VOFA on the PC shows no data, check the port, match the serial settings to the CubeMX configuration, and print in FireWater format: comma-separated values ending with a newline.
- The README does not mention power limit, supercapacitor or referee system support, and gives no wiring, CAN IDs, wheel dimensions, gimbal message format or test results. Check the source and the `.ioc` file.
- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- Small project: 2 stars, created 2025-11-25, last changed 2025-12-06. The README is written for the team's own members and sends questions to a group chat.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
