# STM32F4-StdLib-GCC-Template: STM32F407 starter project with GCC, CMake and FreeRTOS

<!-- source: https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template -->
<!-- section: embedded/tools -->
<!-- about: Linux starter project for the STM32F407IGH with GCC, CMake, FreeRTOS and the Standard Peripheral Library, plus CRC and Modbus RTU modules tested on a PC; no robot code. -->

A firmware starter project for the STM32F407IGH using ST's Standard Peripheral Library and FreeRTOS, built with CMake and Arm GCC on Linux. By GitHub user p-xiexin, no team named. It has LED, delay and system code plus CRC and Modbus RTU modules, but no robot code.

[Repository](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template) · C · license: not stated · last change 2026-04-23

## What you need

- STM32F407IGH board (linker script `STM32F407IGHx_FLASH.ld`)
- ST-Link V2 debug probe
- Linux with apt; the README uses zsh and x86_64 toolchain files
- Arm GNU Toolchain 14.3.rel1 (`arm-none-eabi`)
- CMake and Make
- OpenOCD
- Native C compiler for the PC unit tests
- Optional: VSCode with the Cortex-Debug and clangd extensions

## Build and run

1. Download Arm GNU Toolchain 14.3.rel1 for x86_64 Linux, extract it to `~/opts/arm-toolchain`, add its `bin` folder to PATH, then check with `arm-none-eabi-gcc --version`.
2. Install the flashing tool: `sudo apt install openocd`.
3. Build from the project root: `mkdir build`, `cd build`, `cmake ..`, `make -j`. The README's flash and debug commands expect the output `build/Test.elf`.
4. Flash from the project root: `openocd -s /usr/share/openocd/scripts -f interface/stlink-v2.cfg -f target/stm32f4x.cfg -c "program build/Test.elf verify reset exit"`.
5. To debug, start a server: `openocd -f /usr/share/openocd/scripts/interface/stlink-v2.cfg -f /usr/share/openocd/scripts/target/stm32f4x.cfg`. It listens on port 3333.
6. In `build`, run `arm-none-eabi-gdb Test.elf`, then `target remote localhost:3333`, `monitor reset halt`, `load`, `monitor reset init`, `continue`.
7. Build the PC tests from the project root: `cmake -S tests -B build-host-tests`, then `cmake --build build-host-tests`.
8. Run the PC tests: `ctest --test-dir build-host-tests --output-on-failure`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/blob/main/README.md) | Setup, build, flash, debug and test guide, in Chinese |
| [`CMakeLists.txt`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/blob/main/CMakeLists.txt) | Firmware build script |
| `User/app/` | Application layer with `main.c`; tasks are created here |
| `User/bsp/` | Board drivers: `delay`, `led` and `sys` |
| `User/protocol/crc/` | CRC8 and CRC16 code, built as the static library `crc_logic` |
| `User/protocol/modbus/` | Modbus RTU frame parsing and replies, built as the static library `modbus_logic` |
| [`tests/`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/tree/main/tests) | Separate CMake project with PC unit tests for the CRC and Modbus modules |
| [`STM32F407IGHx_FLASH.ld`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/blob/main/STM32F407IGHx_FLASH.ld) | Linker script with the flash and RAM layout |
| [`Startup/`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/tree/main/Startup) | Startup assembly and interrupt vector table, `startup_stm32f40_41xxx.s` |
| [`CMSIS/`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/tree/main/CMSIS) | Core and chip headers, clock setup, interrupt handler templates |
| [`FreeRTOS/`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/tree/main/FreeRTOS) | FreeRTOS kernel source, GCC port and memory management |
| [`.vscode/`](https://github.com/p-xiexin/STM32F4-StdLib-GCC-Template/tree/main/.vscode) | VSCode task and debug configuration |

## Good to know

- The README lists no motor control, CAN, IMU, remote control or referee system code. Its only RoboMaster link is a video reference about setting up a development environment for an infantry robot.
- It uses the Standard Peripheral Library, not STM32 HAL, so code generated for HAL will not drop in directly.
- The Modbus module documents only function 0x03 (read holding registers) and needs complete frames. UART interrupts, DMA, timeout framing, ring buffers and FreeRTOS tasks are left to you.
- Protocol code is kept free of hardware and RTOS calls, so the same libraries build into the firmware and the PC tests. The tests use plain C `assert()`, and drivers are not tested.
- Known problem: launching OpenOCD through Cortex-Debug worked on the author's laptop but timed out on a desktop. The workaround is to start OpenOCD by hand and use the `Attach to STM32F407` configuration.
- The README's GDB example has the author's own paths and an older 10.3-2021.10 toolchain. Use your own build folder and the `arm-none-eabi-gdb` on your PATH.
- For another STM32F4 chip, check the startup file and linker script first. The attach configuration names the STM32F407VG, while the linker script is for the STM32F407IGH.
- The README gives no Windows or macOS steps, no board name, no pin map and no FreeRTOS version.
- No license is stated, so ask the author about reuse terms before copying code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
