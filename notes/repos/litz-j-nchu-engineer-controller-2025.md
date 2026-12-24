# nchu-engineer-controller-2025: Hunan University basic_framework on the Damiao MC02 (H723)

<!-- source: https://github.com/Litz-J/nchu-engineer-controller-2025 -->
<!-- section: embedded/frameworks -->
<!-- about: C firmware that ports Hunan University's basic_framework to the Damiao MC02 (STM32H723) board for a 2025 engineer robot, without flash or USB support. -->

C firmware that ports basic_framework, by Hunan University's YueLu team, to the Damiao MC02 board. The repository is labelled a 2025 engineer robot controller, but its README covers only the board port and the original framework, not the engineer's mechanism or controls. The flash and USB modules are not ported.

[Repository](https://github.com/Litz-J/nchu-engineer-controller-2025) · C · 2025 · license: MIT · last change 2025-06-26

## What you need

- Damiao DM-MC02 board (STM32H723VGT6)
- J-Link V9 or newer for debugging
- Arm GNU toolchain (arm-none-eabi)
- VSCode, the editor the original framework recommends
- Msys2, recommended by the original framework for managing tools
- Segger Ozone for live plots and PID tuning
- STM32CubeMX to edit `arm_mc02.ioc`
- FreeRTOS and the CMSIS-DSP library for the M7 core

## Build and run

1. The README has no build steps written for this port. The steps below adapt the original framework's instructions, which target the RoboMaster C board (STM32F407IG).
2. Install the Arm GNU toolchain, preferably through Msys2, and add the tool executables to PATH.
3. Set the board and robot options in `robot_def.h` in the application layer, then edit each app's init settings, such as motor IDs and the onboard computer's serial baud rate.
4. Open the project in VSCode and choose Terminal, then Run Build Task. The original uses a Makefile; this copy also has `CMakeLists.txt` and `CMakePresets.json`.
5. Connect the debugger and choose Terminal, then Run Task, then `download_jlink`. Check first that the task in `.vscode/` targets the STM32H723.
6. Press F5 in VSCode to debug, or use Ozone; `windows.jdebug` in the root appears to be an Ozone project file.
7. To test one module, replace `RoboInit()` in `main.c` with `BSPInit()`, include `bsp_init.h` and the module header, and run the example from that module's document.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Litz-J/nchu-engineer-controller-2025/blob/master/README.md) | Short port notes at the top, then the original framework's long README |
| [`application/`](https://github.com/Litz-J/nchu-engineer-controller-2025/tree/master/application) | App layer; in the original framework it holds the command, gimbal, chassis and shooter apps |
| [`modules/`](https://github.com/Litz-J/nchu-engineer-controller-2025/tree/master/modules) | Module layer: in the original, motors, IMU, referee system, remote control, supercapacitor, algorithms, message center |
| [`bsp/`](https://github.com/Litz-J/nchu-engineer-controller-2025/tree/master/bsp) | Board support layer, changed in this port for FDCAN on the H723 |
| [`arm_mc02.ioc`](https://github.com/Litz-J/nchu-engineer-controller-2025/blob/master/arm_mc02.ioc) | STM32CubeMX project for the MC02 board |
| [`Core/`](https://github.com/Litz-J/nchu-engineer-controller-2025/tree/master/Core) | Presumably the CubeMX-generated startup and main code |
| [`Makefile`](https://github.com/Litz-J/nchu-engineer-controller-2025/blob/master/Makefile) | Make build; flash and USB options were removed |
| [`CMakeLists.txt`](https://github.com/Litz-J/nchu-engineer-controller-2025/blob/master/CMakeLists.txt) | CMake build, with `CMakePresets.json` and `cmake/` |
| [`STM32H723VGTx_FLASH.ld`](https://github.com/Litz-J/nchu-engineer-controller-2025/blob/master/STM32H723VGTx_FLASH.ld) | Linker script for the STM32H723VG |
| [`micro_ros_stm32cubemx_utils/`](https://github.com/Litz-J/nchu-engineer-controller-2025/tree/master/micro_ros_stm32cubemx_utils) | micro-ROS utilities for CubeMX projects; the README does not mention them |
| [`.vscode/`](https://github.com/Litz-J/nchu-engineer-controller-2025/tree/master/.vscode) | Editor settings; in the original, the build, download and debug tasks |
| [`windows.jdebug`](https://github.com/Litz-J/nchu-engineer-controller-2025/blob/master/windows.jdebug) | Debugger project, apparently for Segger Ozone |

## Good to know

- The port sets FDCAN to work as standard CAN 2.0 and swaps in a DSP library build for the M7 core.
- Flash and USB modules are not adapted and are left out of the Makefile. Do not count on USB communication with an onboard computer without extra work.
- J-Link V7 and OB versions cannot debug H7 chips, according to the README. V8 was not tested.
- The README does not describe the engineer robot: no arm layout, motor list, ore exchange process, controls or test results. Read `application/` to see what exists.
- The code has three layers: bsp, module and app. Apps exchange data by publish and subscribe messages, so chassis, gimbal and shooter code do not include each other.
- The original framework lists drivers for DJI, HT04, LK, stepper and servo motors. The README does not mention a Damiao motor driver.
- The README points to a `.Doc` folder with setup and development guides, but that folder is not in this repository's file list. Get it from https://github.com/HNUYueLuRM/basic_framework.
- Hunan University also offers powerful_framework, a C++ rewrite with CMake and Ninja: https://gitee.com/hnuyuelurm/powerful_framework.
- MIT license. The repository was created and last changed on 2025-06-26 and has 0 stars, so expect little support. The README does not name the porting team.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
