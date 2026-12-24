# GM6020 sine tracking: speed and position control firmware for the RoboMaster C board

<!-- source: https://github.com/SilentCheese1/GM6020 -->
<!-- section: embedded/drivers -->
<!-- about: STM32F407 C board firmware that makes a GM6020 motor track a 0.2 Hz sine in speed or position using current control, with gains and build commands listed. -->

STM32F407 firmware that makes a GM6020 motor follow a sine wave in speed or in position over CAN. It is a small motor control project with listed gains and result plots, not code for a complete robot. Published by GitHub user SilentCheese1; no team is named.

[Repository](https://github.com/SilentCheese1/GM6020) · C · license: not stated · last change 2026-10-18

## What you need

- RoboMaster C board (STM32F407)
- GM6020 motor on the CAN bus
- ARM GNU toolchain (version not stated)
- CMake (version not stated)
- Ninja

## Build and run

1. Install the ARM GNU toolchain, CMake and Ninja, then open a terminal in the repository root.
2. Configure speed mode: `cmake -S . -B build-current-speed -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake -DGM6020_CURRENT_CONTROL=ON -DGM6020_DEMO_MODE=0`
3. Build speed mode: `cmake --build build-current-speed`. The firmware is `build-current-speed/C_project.elf`.
4. Configure position mode: `cmake -S . -B build-current-position -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake -DGM6020_CURRENT_CONTROL=ON -DGM6020_DEMO_MODE=1`
5. Build position mode: `cmake --build build-current-position`. The firmware is `build-current-position/C_project.elf`.
6. To change the sine target, gains, filter or limits, edit `Tasks/inc/SineConfig.h` and rebuild.
7. Flash the chosen `.elf` file to the C board with your own debug probe and tool; the README gives no flashing steps.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SilentCheese1/GM6020/blob/main/README.md) | Parameter table, build commands and two result plots (Chinese) |
| `Tasks/inc/SineConfig.h` | Definitions of the experiment parameters |
| [`Tasks/`](https://github.com/SilentCheese1/GM6020/tree/main/Tasks) | Control code shared by the speed and position modes |
| [`results/`](https://github.com/SilentCheese1/GM6020/tree/main/results) | Results folder; contents not listed individually |
| [`C_project.ioc`](https://github.com/SilentCheese1/GM6020/blob/main/C_project.ioc) | STM32CubeMX project file |
| [`CMakeLists.txt`](https://github.com/SilentCheese1/GM6020/blob/main/CMakeLists.txt) | Main build file |
| [`CMakePresets.json`](https://github.com/SilentCheese1/GM6020/blob/main/CMakePresets.json) | CMake presets; not mentioned in the README |
| [`cmake/`](https://github.com/SilentCheese1/GM6020/tree/main/cmake) | Build support, including the toolchain file `gcc-arm-none-eabi.cmake` |
| [`Core/`](https://github.com/SilentCheese1/GM6020/tree/main/Core) | Top-level firmware source folder; not described in the README |
| [`Drivers/`](https://github.com/SilentCheese1/GM6020/tree/main/Drivers) | Driver folder; not described in the README |
| [`STM32F407xx_FLASH.ld`](https://github.com/SilentCheese1/GM6020/blob/main/STM32F407xx_FLASH.ld) | Linker script for the STM32F407 |

## Good to know

- The motor runs in current-control mode. In position mode, a position loop with Kp 6 feeds the same speed loop that speed mode uses.
- The speed loop is proportional only: Kp 375, Ki 0, Kd 0 in both modes. Speed feedback passes through a filter with a 50 ms time constant.
- Test targets are 0.2 Hz sine waves: 3 rad/s amplitude in speed mode and 0.5 rad in position mode. The README shows no faster test.
- A static friction compensation command of 350 is used, and the PID current command is limited to +/-1000. The README gives no physical unit for either value.
- Results are given only as plots: red is the target, green is the feedback (filtered feedback in the speed plot). No tracking error or delay figures are stated.
- The README does not give the motor's CAN ID, wiring, supply voltage, load during the tests, or how to flash the board. Check the source for the CAN settings before powering the motor.
- The README does not say how the gains were chosen. Expect to retune them, the friction compensation and the current limit for a real gimbal.
- No license is stated. Ask the author before reusing the code.
- The repository was created and last changed on 2026-10-18, so there is no visible history of maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
