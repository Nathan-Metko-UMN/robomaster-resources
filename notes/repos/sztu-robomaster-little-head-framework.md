# little_head_framework: layered STM32F407 robot firmware framework, SZTU

<!-- source: https://github.com/SZTU-RoboMaster/little_head_framework -->
<!-- section: embedded/frameworks -->
<!-- about: Layered C++ and FreeRTOS firmware framework for STM32F407 robots from SZTU, with topic messaging, DJI motor control, and mecanum chassis, gimbal and shooter modules. -->

C++ embedded control framework from the RoboMaster team at Shenzhen Technology University (SZTU). It runs a mecanum chassis, gimbal, shooter, IMU and vision tasks on one STM32F407 under FreeRTOS. The README names no robot type and gives no test results.

[Repository](https://github.com/SZTU-RoboMaster/little_head_framework) · C · HanJiang (Shenzhen Technology University) · license: not stated · last change 2026-12-11

## What you need

- STM32F407 main controller (linker script `STM32F407XX_FLASH.ld`)
- BMI088 IMU
- DJI motors on CAN; the chassis uses four
- DR16 or VT13 remote control receiver
- RoboMaster referee system link (the firmware binds a referee device)
- VS Code with the STM32Cube extension, which supplies `cube-cmake`
- GNU Arm toolchain 14.3.1
- STM32CubeMX for peripheral, DMA, GPIO and interrupt setup
- FreeRTOS through the CMSIS-RTOS2 API

## Build and run

1. Install VS Code with the STM32Cube extension; the project uses its `cube-cmake` and GNU Arm 14.3.1. The root holds `CMakeLists.txt` and `CMakePresets.json`.
2. Open `little_head_test.ioc` in CubeMX and compare the peripherals, DMA, GPIO and interrupts with your board and wiring.
3. Set CAN IDs, serial port assignment, motor count and callback routing for your robot in `sdk/robot`.
4. To reuse one module elsewhere, add its source files to `target_sources()` and its folder to `target_include_directories()`, then add the dependencies its README lists.
5. For a reused module, enable its peripherals in CubeMX, initialize the object, register its callbacks and call its update function at the recommended period.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SZTU-RoboMaster/little_head_framework/blob/main/README.md) | Architecture, message topics, startup order and porting steps |
| [`application/`](https://github.com/SZTU-RoboMaster/little_head_framework/tree/main/application) | Robot behavior and RTOS tasks: gimbal, chassis, shooter, INS; has its own README |
| [`sdk/`](https://github.com/SZTU-RoboMaster/little_head_framework/tree/main/sdk) | Message Center (messaging between modules) and Robot SDK; has its own README |
| `sdk/robot/` | Robot-specific wiring: callback routing, CAN IDs, 1 ms motor scheduling, online checks |
| [`components/`](https://github.com/SZTU-RoboMaster/little_head_framework/tree/main/components) | Motors, remotes, sensors, protocols and algorithms; has its own README |
| [`bsp/`](https://github.com/SZTU-RoboMaster/little_head_framework/tree/main/bsp) | HAL wrappers for CAN, UART, USB, TIM, PWM and DWT; has its own README |
| [`little_head_test.ioc`](https://github.com/SZTU-RoboMaster/little_head_framework/blob/main/little_head_test.ioc) | CubeMX project with pin and peripheral configuration |
| [`CMakeLists.txt`](https://github.com/SZTU-RoboMaster/little_head_framework/blob/main/CMakeLists.txt) | Main build file |
| [`CMakePresets.json`](https://github.com/SZTU-RoboMaster/little_head_framework/blob/main/CMakePresets.json) | CMake presets |
| [`Core/`](https://github.com/SZTU-RoboMaster/little_head_framework/tree/main/Core) | Base layer below the BSP, next to `Drivers/` and `Middlewares/` |

## Good to know

- Message Center keeps only the latest message per topic, with no queue or callbacks. Subscribers poll `update()` in their own loop and use `is_fresh(timeout_ms)` to detect lost data. Storage is static, so nothing is allocated at run time.
- Applications do not send motor frames. They set targets, and Robot SDK computes the motors and sends grouped CAN frames from a 1 ms timer (TIM7).
- Startup has two stages: `robot_sdk_init()` runs before the RTOS, and `robot_sdk_start()` enables callbacks and motor scheduling only after every task sets its ready flag. This stops interrupts from reaching uninitialized objects.
- Robot SDK is written for the team's current robot and is not a general library. For another robot, change CAN IDs, serial ports, motor count and callback mapping there.
- Fields, units, coordinate frames and topic names in `message_def.h` are the contract between modules. After any change, check every publisher and subscriber.
- Board-to-board communication is not included. The README suggests a dual-board robot could add it by subscribing to the needed messages and forwarding them.
- The main README gives no build or flash commands, wiring diagram, PID values or measured performance. The folder READMEs were not read for this note.
- No license is stated, so reuse terms are unclear. Ask the team before you copy code.
- The layering and publish-subscribe design mainly follow `HNUYueLuRM/basic_framework` from Hunan University. This version adds C++ classes, the SDK layer and automatic message timestamps.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
