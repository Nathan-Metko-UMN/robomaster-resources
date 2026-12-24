# RM_PRIME_f407_Template: 2026 infantry firmware for STM32F407, team PRIME

<!-- source: https://github.com/PP-Algernon/RM_PRIME_f407_Template -->
<!-- section: embedded/robot-code -->
<!-- about: PRIME's 2026 infantry firmware for STM32F407 with FreeRTOS and a four-layer C++ structure; the README explains the code layout but gives no build steps. -->

Embedded control firmware for the 2026 season infantry robot of team PRIME (Wuhan University of Technology). It covers attitude estimation, chassis and gimbal motion, shooter, referee system data and operator UI. The author describes it as a lightly modified version of the team's season code.

[Repository](https://github.com/PP-Algernon/RM_PRIME_f407_Template) · C · PRIME (Wuhan University of Technology) · 2026 · license: not stated · last change 2026-06-17

## What you need

- STM32F407 main controller
- DJI brushless motors with ESCs on CAN
- Damiao DM4310 motors
- BMI088 IMU and IST8310 magnetometer
- DBus remote control receiver; VT03 video link device
- Supercapacitor module with a communication link
- FreeRTOS and STM32F4xx HAL (both in the repository)
- CMake; STM32CubeMX to edit the `.ioc` file
- ETL (Embedded Template Library) and Boost SML (both in the repository)

## Where things are

| Path | What is there |
|---|---|
| [`CppResource/`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/tree/master/CppResource) | Main C++ code, split into BSP, Component, Device and Tasks |
| [`CppResource/BSP/`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/tree/master/CppResource/BSP) | C++ wrappers for CAN, UART and debug output |
| [`CppResource/Component/`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/tree/master/CppResource/Component) | Attitude estimation (AHRS), incremental PID, IIR filter, CRC check, UI drawing code, and the ETL and Boost headers |
| [`CppResource/Device/`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/tree/master/CppResource/Device) | Drivers: DJI motors, DM4310, BMI088, IST8310, INS, DBus, referee system, supercapacitor, VT03, NanoMsg, buzzer, RGB LED |
| [`CppResource/Tasks/`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/tree/master/CppResource/Tasks) | FreeRTOS tasks for INS, motion control, shooter, referee data, operator UI, Nano link, debug and test; `TaskList.h` lists them |
| [`f407_rm_tmplate_hal.ioc`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/blob/master/f407_rm_tmplate_hal.ioc) | STM32CubeMX project: pins, clocks and peripherals |
| Src/ and Inc/ | CubeMX-generated C code: peripheral setup, FreeRTOS configuration, interrupt handlers |
| [`Drivers/`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/tree/master/Drivers) | STM32F4xx HAL and CMSIS core libraries |
| [`Middlewares/`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/tree/master/Middlewares) | FreeRTOS and the USB library |
| CMakeLists.txt, CMakePresets.json, cmake/ | Build configuration |
| [`upload.cfg`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/blob/master/upload.cfg) | Configuration file that, judging by its name, is for flashing; the README does not mention it |
| [`STM32F407XX_FLASH.ld`](https://github.com/PP-Algernon/RM_PRIME_f407_Template/blob/master/STM32F407XX_FLASH.ld) | Linker script for the STM32F407 |

## Good to know

- The README gives no build, flash or configuration steps. `CMakePresets.json` and `upload.cfg` are the files to inspect first; compiler, debug probe and tool versions are not stated.
- The README does not state the chassis type, wheel type, motor count, CAN IDs, wiring or board model. Read these from the `.ioc` file and the Device and Tasks code before using it on another robot.
- The author reports finding some problems while modifying the original code, but does not list them. The README says the changes are in the project's `mian` branch, probably a typo for `main`.
- This is a fork; the original repository is linked from its GitHub page. Compare the two to see what was changed.
- No license is stated, so reuse terms are unclear. Ask the authors before copying code, and check the bundled third-party libraries separately.
- `NanoTask` and `NanoMsg` are poorly documented: the README only guesses that the task handles work for an auxiliary processor. Check the code for the actual protocol.
- The README gives no test results, control rates or tuning values.
- Most of the 492 files in `CppResource/` appear to be bundled ETL headers, so the team's own code is much smaller than the file count suggests.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
