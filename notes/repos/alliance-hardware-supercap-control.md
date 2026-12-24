# SuperCap_Control: STM32G474 supercapacitor controller firmware, Alliance (NJUST), 2026

<!-- source: https://github.com/Alliance-Hardware/SuperCap_Control -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 firmware for a supercapacitor board with PID current and power loops, CAN power targets and fault protection; no hardware files. -->

C firmware for a supercapacitor management board that regulates current and power in closed loop and takes its chassis power target over CAN. From team Alliance, Nanjing University of Science and Technology. The README names no robot type and gives no test status.

[Repository](https://github.com/Alliance-Hardware/SuperCap_Control) · C · Alliance (Nanjing University of Science and Technology) · 2026 · license: not stated · last change 2026-08-01

## What you need

- Supercapacitor control board with an STM32G474 (design not included)
- arm-none-eabi GCC toolchain
- CMake
- Ninja
- VS Code with the CMake Tools extension (recommended)
- Windows with PowerShell for the documented build steps
- A CAN device that sends the power target and enable flag

## Build and run

1. Install the arm-none-eabi toolchain, CMake and Ninja.
2. In PowerShell at the repository root, configure with `cmake --preset Debug`.
3. Build with `cmake --build --preset Debug`.
4. Without presets, configure with `cmake -S . -B build -G "Ninja" -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake -DCMAKE_BUILD_TYPE=Debug`, then run `cmake --build build -- -j 4`.
5. If compiler detection fails, confirm `arm-none-eabi-gcc` is in use and add `set(CMAKE_TRY_COMPILE_TARGET_TYPE STATIC_LIBRARY)`.
6. If the build log shows `cc.exe` (MSYS2), the wrong compiler was picked: use the preset or set `CMAKE_TOOLCHAIN_FILE`.
7. Review the key parameters in `User/data/const_data.c` for your hardware before powering a board.

## Where things are

| Path | What is there |
|---|---|
| [`Readme.md`](https://github.com/Alliance-Hardware/SuperCap_Control/blob/10x50F/Readme.md) | Chinese overview of the structure, control flow, CAN logic and build |
| [`User/v1/src/HAL_callback.c`](https://github.com/Alliance-Hardware/SuperCap_Control/blob/10x50F/User/v1/src/HAL_callback.c) | Control flow in HAL callbacks; suggested first read |
| [`User/v1/src/CAN_communicate.c`](https://github.com/Alliance-Hardware/SuperCap_Control/blob/10x50F/User/v1/src/CAN_communicate.c) | CAN communication; the other suggested first read |
| [`User/data/const_data.c`](https://github.com/Alliance-Hardware/SuperCap_Control/blob/10x50F/User/data/const_data.c) | Key parameter configuration |
| [`User/data/module_data.c`](https://github.com/Alliance-Hardware/SuperCap_Control/blob/10x50F/User/data/module_data.c) | Runtime state and module data structures |
| [`User/interface/`](https://github.com/Alliance-Hardware/SuperCap_Control/tree/10x50F/User/interface) | Module interfaces called by the control logic |
| [`User/math_tools/`](https://github.com/Alliance-Hardware/SuperCap_Control/tree/10x50F/User/math_tools) | Filtering, calibration and control calculations |
| [`SUPERCAP.ioc`](https://github.com/Alliance-Hardware/SuperCap_Control/blob/10x50F/SUPERCAP.ioc) | STM32CubeMX project with pin, clock and peripheral setup |
| [`Core/`](https://github.com/Alliance-Hardware/SuperCap_Control/tree/10x50F/Core) | CubeMX-generated setup code, including ADC, DMA, FDCAN, HRTIM and timers |
| [`CMakePresets.json`](https://github.com/Alliance-Hardware/SuperCap_Control/blob/10x50F/CMakePresets.json) | Build presets, including Debug |
| [`cmake/`](https://github.com/Alliance-Hardware/SuperCap_Control/tree/10x50F/cmake) | Cross-compiler toolchain configuration |

## Good to know

- No schematic, PCB, bill of materials or wiring information is in the file list, so you need a compatible board or must adapt the pins and parameters to your own.
- Control path: a timer interrupt triggers ADC sampling, voltages and currents are calibrated, PID current and power loops compute a duty cycle, and the MOSFET driver applies it. Soft start is listed as a feature but not explained.
- Protection covers overvoltage, undervoltage, power loss and lost CAN link. A trip stops the output and resets the PID. The README does not give the thresholds or timeout.
- CAN input sets `targetChassisPower` and `enabled`. The target is clamped to a range and invalid enable values are handled. The board periodically broadcasts voltage, current and power.
- The README does not document CAN IDs, frame layout, bit rate or scaling. Get these from the source before connecting a main controller.
- No capacitor bank size, voltage or current rating, efficiency or test results are stated.
- Flashing and first power-up are not described. A `.vscode/launch.json` exists, but the README does not mention it or name a debug probe.
- Shared data sits in `User/data`, access goes through `User/interface`, and scheduling is in `User/v1/src`. The README advises adding new sensors or algorithms as separate modules.
- No license is stated, so reuse terms are unclear; ask the team before reusing the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
