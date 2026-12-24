# RoboMaster_Encapsulation: reusable STM32 BSP and device driver layers in C11

<!-- source: https://github.com/dyxdyx/RoboMaster_Encapsulation -->
<!-- section: embedded/frameworks -->
<!-- about: C11 peripheral and device driver layers for STM32 CubeMX CMake projects, covering DJI and DM motors, supercapacitor, CH040 IMU and referee system. -->

Two C11 library layers for RoboMaster firmware: peripheral wrappers (BSP) and device drivers for motors, sensors, supercapacitor and referee system. Published by GitHub user dyxdyx; not tied to one robot type. It has no control logic. Of 12 device modules, 9 are marked as tested on hardware.

[Repository](https://github.com/dyxdyx/RoboMaster_Encapsulation) · C · license: not stated · last change 2026-11-30

## What you need

- STM32 board with an STM32CubeMX project that generates CMake (exact chip not stated)
- STM32 HAL, supplied by your own CubeMX project
- FDCAN for motors, supercapacitor board and video-link remote/gimbal frames; UART, I2C, PWM, DMA and GPIO for other devices
- C11 compiler: `arm-none-eabi-gcc` or `armclang`
- Optional: FreeRTOS with the CMSIS_V1 interface, only for `bsp_rtos`
- Supported motors: DJI C620/C610 ESCs, DM-J8009 (MIT mode), BM motors, MF6010
- Supported sensors: CH040 (HI91) attitude sensor, INA226 voltage and current monitor

## Build and run

1. Create a CubeMX project with CMake output. `docs/INTEGRATION.md` is described as holding the integration steps, HAL callback forwarding and CubeMX setting checklist.
2. Copy `bsp/` and `device/` into your project as `libs/bsp` and `libs/device`, the paths used in the README example.
3. For RTOS support, enable FreeRTOS with CMSIS_V1 in CubeMX and put `set(BSP_USE_FREERTOS ON)` in your CMake file before the two library lines below. Leave it out if you use no RTOS.
4. After `add_subdirectory(cmake/stm32cubemx)`, add `add_subdirectory(${CMAKE_CURRENT_SOURCE_DIR}/libs/bsp ${CMAKE_BINARY_DIR}/bsp)`.
5. Then add `add_subdirectory(${CMAKE_CURRENT_SOURCE_DIR}/libs/device ${CMAKE_BINARY_DIR}/device)`.
6. Link both libraries: `target_link_libraries(${CMAKE_PROJECT_NAME} PRIVATE bsp device)`.
7. Include only `device.h` in your source files; it already pulls in `bsp.h`.
8. Forward the HAL callbacks from your own code and call the `service()` functions from your loop or tasks. The library does neither for you.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/dyxdyx/RoboMaster_Encapsulation/blob/main/README.md) | Layer rules, integration snippet, return codes and table of tested devices |
| `docs/INTEGRATION.md` | Steps for adding the library to a CubeMX project, HAL callback forwarding, CubeMX setting checklist |
| `bsp/API.md` | Interface description for each peripheral |
| `device/API.md` | Frame format and usage for each device |
| `bsp/Inc/` | Peripheral layer headers |
| `bsp/Src/` | Peripheral layer source |
| `device/Inc/` | Device driver headers, one module per device |
| `device/Src/` | Device driver source |
| `bsp/back/` | Original CMSIS-RTOS v2 files with the `_v2` suffix, kept for reference and not compiled |
| [`CMakeLists.txt`](https://github.com/dyxdyx/RoboMaster_Encapsulation/blob/main/CMakeLists.txt) | Folder skeleton for IDEs only; it does not produce firmware |

## Good to know

- Marked untested: `device_bm` (BM motor), `device_lk` (MF6010) and `device_ina226` (not connected on the robot). The two motor drivers were inferred from older project code, so units may be wrong; uncalibrated values are returned raw.
- Marked tested: C620/C610, DM-J8009, supercapacitor board, video-link remote and gimbal frames, CH040, referee system, buttons, buzzer and WS2812/SK6812 LEDs. No test data is given.
- The repository does not build alone. It needs HAL headers and startup files from your CubeMX project, and the README gives no flashing steps.
- Dependencies go one way: app, device, bsp, HAL. For another robot or board, the author's intent is that these two layers need at most parameter changes and you write the app layer.
- Receive callbacks run in interrupts and only copy bytes and set `seq`. Parsing happens in `service()`, which your code must schedule.
- Failed sends are not retried: the next periodic command replaces the lost one, to avoid a queue of outdated commands.
- Return codes: `0` success, `-1` other failure, `-2` busy, `-3` timeout. The library never calls `malloc`, creates tasks or calls `osDelay`; keep objects global or `static`.
- The device layer does not depend on an RTOS and can be used in bare-metal projects. CMSIS-DSP is not needed.
- No license is stated, so ask the author about reuse terms. The repository was created 2026-11-29 and last changed 2026-11-30, so it has little public history. Team and season are not given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
