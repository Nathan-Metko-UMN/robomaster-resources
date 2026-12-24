# emdevif: modular C++20 embedded interface library, ShiJi DREAMER (CQUT)

<!-- source: https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif -->
<!-- section: embedded/frameworks -->
<!-- about: C++20 embedded library from ShiJi DREAMER with optional logger, microsecond timeline, peripheral and RTOS wrapper modules, added to a firmware project through CMake. -->

A C++20 library by team ShiJi DREAMER (Chongqing University of Technology) with separate modules for logging, microsecond timestamps, peripheral access and RTOS calls. It is a base layer for firmware, not robot code: the README names no robot, board or control features.

[Repository](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif) · C++ · Shiji DREAMER (Chongqing University of Technology) · license: MIT · last change 2026-09-07

## What you need

- CMake 3.28 or newer (tested minimum for C++20 module import)
- arm-none-eabi-g++ 14.2 or newer (tested minimum for C++20 module import)
- C11 and C++20 as minimum language standards
- An RTOS such as FreeRTOS if you use the system module
- Optional: emdevif_stm32_peripheral, a separate repository with wrappers for part of STM32 HAL/LL
- Optional: emdevif_test_framework, a separate unit test repository
- Suggested IDE for modules: CLion 2024.2 or newer with the Nova engine

## Build and run

1. Add the library to your project: `git submodule add https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif.git emdevif_collection/emdevif`
2. In `CMakeLists.txt`, set `CMAKE_C_STANDARD 11` and `CMAKE_CXX_STANDARD 20`. To use `import`, also set `CMAKE_CXX_SCAN_FOR_MODULES ON`.
3. Before adding the library, choose modules: `set(EMDEVIF_ENABLED_MODULES "logger;util" CACHE INTERNAL "" FORCE)`. `core` is always included.
4. After that line, call `add_subdirectory(emdevif_collection/emdevif)`, then `target_link_libraries(${PROJECT_NAME} PRIVATE emdevif)`.
5. For logger, timeline and peripheral, define the required functions in any `.cpp` file under namespace `emdevif::user_impl`. The linker finds them.
6. Logger example: in `emdevif::user_impl::logger`, implement `getTimeLine()` to return a timestamp and `printLogMessage(const char*)` to send text to a serial port or console.
7. In your code, write `import emdevif.core.error_handler;` or `#include "emdevif/core/error_handler.hpp"`. Both give the same interface.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/blob/main/README.md) | Setup guide, CMake options and links to related repositories (Chinese) |
| [`docs/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/tree/main/docs) | Per-module documents: configuration options, function signatures to implement, sample `emdevif_config.cmake` |
| [`CMakeLists.txt`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/blob/main/CMakeLists.txt) | Top-level build file that you add to your own project |
| [`core/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/tree/main/core) | Required base module, including the error handler |
| [`logger/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/tree/main/logger) | Logging module; the README mentions synchronous and asynchronous modes |
| [`timeline/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/tree/main/timeline) | Microsecond timestamps |
| [`peripheral/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/tree/main/peripheral) | Interfaces for operating hardware peripherals |
| [`system/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/tree/main/system) | Wrappers for operating system calls, for example FreeRTOS |
| [`CONTRIBUTING.md`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif/blob/main/CONTRIBUTING.md) | Contribution guide |

## Good to know

- The README does not list supported chips or boards, and gives no flashing steps or complete example firmware. You must supply the project, startup code and hardware setup.
- Modules you do not enable are not compiled. If `EMDEVIF_ENABLED_MODULES` is not set, all modules are enabled.
- With modules on, do not mix `import` and `#include` for the same library, except where the documents explicitly allow it. The README warns of one-definition-rule violations or build failures.
- `EMDEVIF_USE_CPP_MODULES` is ON by default and is the project-wide switch between modules and headers. Headers suit more compilers and editors, but may compile more slowly and expose some implementation details.
- The README reports that Visual Studio and VSCode may fail to recognize module interfaces or resolve dependencies between modules.
- Other CMake options, both OFF by default: `EMDEVIF_ENABLE_TESTS` and `EMDEVIF_USE_STM32CUBEMX`.
- The README example enables a module named `util`, but its module list and the top-level folders show no `util`. Check the valid names in `CMakeLists.txt` first.
- The team's related repositories are `rmdev` and `rmdev-dev`. The coding style document is in `rmdev-dev`, so its relative link does not work from this repository alone.
- MIT license. Created 2025-07-27, last changed 2026-09-07, 1 star. The README gives no performance measurements or record of use on a robot.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
