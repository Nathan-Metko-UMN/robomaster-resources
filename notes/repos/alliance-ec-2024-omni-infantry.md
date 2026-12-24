# Alliance 2024 Omni-Wheel Infantry Firmware (Nanjing Univ. of Science and Technology)

<!-- source: https://github.com/Alliance-EC/2024_Omni-Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 firmware for Alliance's 2024 omni wheel infantry, based on Hunan University's Yuelu framework, with omni chassis inverse kinematics in the README. -->

STM32F407 embedded controller firmware in C for the 2024 omni wheel infantry of team Alliance. It builds on the general embedded control framework from Hunan University's Yuelu team (2022-2023 season). The README covers the framework layers and chassis kinematics but not setup or completeness.

[Repository](https://github.com/Alliance-EC/2024_Omni-Infantry) · C · Alliance (Nanjing University of Science and Technology) · 2024 · license: see repository · last change 2025-04-29

## What you need

- STM32F407IGHx main controller (from the linker script names)
- ST HAL library
- FreeRTOS
- STM32CubeMX for `basic_framework.ioc`
- A build tool: CMake, xmake, EIDE or STM32CubeIDE project files are present
- SEGGER Ozone for the `.jdebug` debug projects (optional)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-EC/2024_Omni-Infantry/blob/master/README.md) | Framework design and the omni wheel inverse kinematics derivation, in Chinese |
| [`Src/`](https://github.com/Alliance-EC/2024_Omni-Infantry/tree/master/Src) | Source folder; contents not described in the README |
| [`Src_ws/`](https://github.com/Alliance-EC/2024_Omni-Infantry/tree/master/Src_ws) | Second source folder; its difference from `Src/` is not explained |
| [`Inc/`](https://github.com/Alliance-EC/2024_Omni-Infantry/tree/master/Inc) | Header folder |
| [`basic_framework.ioc`](https://github.com/Alliance-EC/2024_Omni-Infantry/blob/master/basic_framework.ioc) | STM32CubeMX pin and peripheral configuration |
| [`CMakeLists.txt`](https://github.com/Alliance-EC/2024_Omni-Infantry/blob/master/CMakeLists.txt) | CMake build definition |
| [`.eide/`](https://github.com/Alliance-EC/2024_Omni-Infantry/tree/master/.eide) | Embedded IDE (EIDE) project settings for VS Code |
| [`STM32F407IGHx_FLASH.ld`](https://github.com/Alliance-EC/2024_Omni-Infantry/blob/master/STM32F407IGHx_FLASH.ld) | Linker script for running from flash |
| [`Ozone_debug.jdebug`](https://github.com/Alliance-EC/2024_Omni-Infantry/blob/master/Ozone_debug.jdebug) | SEGGER Ozone debug project |
| [`Drivers/`](https://github.com/Alliance-EC/2024_Omni-Infantry/tree/master/Drivers) | Driver code folder |
| [`Middlewares/`](https://github.com/Alliance-EC/2024_Omni-Infantry/tree/master/Middlewares) | Third-party middleware folder |
| [`.Doc/`](https://github.com/Alliance-EC/2024_Omni-Infantry/tree/master/.Doc) | Documentation folder; contents not described in the README |

## Good to know

- The README has no build, flash, wiring or configuration steps. It also gives no motor models, CAN IDs, PID gains, wheel radius or test results.
- Three layers: bsp wraps board peripherals over ST HAL, module holds devices (motors, servos, IMU) and algorithms (PID, filters, observers), app holds robot tasks. Apps exchange data by pub-sub messages.
- Each peripheral has an `XXXInstance` struct with its buffers, IDs and a parent pointer for callbacks. Interface functions take this pointer as an argument, like `this` in C++.
- Tasks are set up in `app/robot_task`. The README describes the app layer as only an example of a robot, so expect to write your own for a different robot.
- The README says a move to another ST chip needs little bsp change. For other vendors, keep the interfaces and reimplement the calls beneath them.
- Wheels are numbered 1 to 4 clockwise, chassis forward is +y and +x is right. Aligned frames: v1=vx+vy+wz*R, v2=vx-vy+wz*R, v3=-vx-vy+wz*R, v4=-vx+vy+wz*R. R is the center-to-wheel distance.
- For a rotated chassis, counterclockwise positive: vx=vxcmd*cos(theta)-vycmd*sin(theta), vy=vxcmd*sin(theta)+vycmd*cos(theta).
- Do not copy the README's final expanded equations: wheels 3 and 4 have a sign error on the vycmd*sin(theta) term, and vy is left unexpanded. Substitute the rotated vx and vy into the aligned equations instead.
- GitHub reports the license as NOASSERTION, meaning it did not match a standard license. Read `LICENSE` before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
