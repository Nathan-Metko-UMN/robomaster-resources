# CH32V307_LibXR_Template: LibXR and FreeRTOS starter project for the WCH CH32V307VC

<!-- source: https://github.com/xrobot-org/CH32V307_LibXR_Template -->
<!-- section: embedded/frameworks -->
<!-- about: CMake and FreeRTOS starter project for the WCH CH32V307VC using LibXR, with a demo of GPIO, I2C, UART, two USB serial ports and a terminal. -->

A CMake starter project from xrobot-org for the WCH CH32V307VC RISC-V microcontroller, running FreeRTOS with the LibXR library. It contains a small demo of GPIO, I2C, UART, two USB serial ports and a command terminal. The README describes no robot control code and no specific robot type.

[Repository](https://github.com/xrobot-org/CH32V307_LibXR_Template) · C · license: Apache-2.0 · last change 2026-12-03

## What you need

- Board with a WCH CH32V307VC (RISC-V, single-precision FPU, 144 MHz system clock)
- WCH-LinkE debug probe (SDI interface)
- WCH RISC-V GCC 15.2 or newer (`riscv32-wch-elf-gcc`)
- CMake
- WCH build of OpenOCD
- Docker, optional: image `ghcr.io/xrobot-org/docker-image-ch32-riscv:main` has the toolchain, CMake and OpenOCD
- LibXR, included as Git submodule `libxr`
- VS Code with Cortex-Debug, optional, for debugging

## Build and run

1. Clone with the submodule: `git clone --recursive https://github.com/xrobot-org/CH32V307_LibXR_Template.git`. If you already cloned without it, run `git submodule update --init`.
2. Enter the folder: `cd CH32V307_LibXR_Template`. Then build with Docker (next step) or with a local toolchain (the step after it).
3. Docker: `docker run --rm -v "$PWD:/work" -w /work ghcr.io/xrobot-org/docker-image-ch32-riscv:main bash -c 'cmake -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build -j"$(nproc)"'`
4. Local: with `riscv32-wch-elf-gcc` on `PATH`, run `cmake -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build`. For a toolchain elsewhere, add `-DCOMPILER_PREFIX=<prefix>` to the first command.
5. Find the output in `build/`: `CH32V307VC.elf`, `CH32V307VC.hex` and `CH32V307VC.bin`.
6. Connect the WCH-LinkE. `openocd -f wch-riscv.cfg` starts the debug server.
7. To download and debug from VS Code, run `Launch CH32V307` from `.vscode/launch.json`. It loads `build/CH32V307VC.elf` and uses `riscv32-wch-elf-gdb`.
8. Check the result: the LED on PB4 toggles every 1000 ms and two USB serial ports appear. Open the one on USB OTG HS for the LibXR terminal.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/CH32V307_LibXR_Template/blob/master/README.md) | Chinese and English instructions for hardware, demo, build and flashing |
| `User/app_main.cpp` | Demo application in `app_main()`; put your own LibXR code here |
| `User/main.c` | Sets interrupt grouping, creates the FreeRTOS task for `app_main()`, starts the scheduler |
| [`CMakeLists.txt`](https://github.com/xrobot-org/CH32V307_LibXR_Template/blob/master/CMakeLists.txt) | Build script with the compiler version check |
| [`Link.ld`](https://github.com/xrobot-org/CH32V307_LibXR_Template/blob/master/Link.ld) | Linker script set for 256 KB Flash and 64 KB RAM |
| [`wch-riscv.cfg`](https://github.com/xrobot-org/CH32V307_LibXR_Template/blob/master/wch-riscv.cfg) | OpenOCD configuration for the WCH-LinkE, SDI at 6 MHz |
| [`Core/`](https://github.com/xrobot-org/CH32V307_LibXR_Template/tree/master/Core) | WCH core and system files, plus `FreeRTOSConfig.h` |
| [`Peripheral/`](https://github.com/xrobot-org/CH32V307_LibXR_Template/tree/master/Peripheral) | WCH peripheral library |
| [`FreeRTOS/`](https://github.com/xrobot-org/CH32V307_LibXR_Template/tree/master/FreeRTOS) | FreeRTOS kernel and RISC-V port |
| [`startup_ch32v30x_D8C.S`](https://github.com/xrobot-org/CH32V307_LibXR_Template/blob/master/startup_ch32v30x_D8C.S) | Startup file |
| [`libxr`](https://github.com/xrobot-org/CH32V307_LibXR_Template/blob/master/libxr) | LibXR submodule, pinned to a fixed commit |
| [`.vscode/`](https://github.com/xrobot-org/CH32V307_LibXR_Template/tree/master/.vscode) | Editor settings, including the debug launch configuration |

## Good to know

- The README is fully bilingual, so an English reader can use the repository without translation.
- Demo pins: LEDs on PB4 and PA15, key on PB3 (falling-edge interrupt, toggles PA15), I2C1 on PB6/PB7 at 400 kHz, USART2 on PA2/PA3 at 115200 8N1. Change these in `User/app_main.cpp` if your board is wired differently.
- USB OTG FS and OTG HS each provide one CDC serial port. LibXR standard I/O and the terminal are bound to the OTG HS port only.
- CMake stops with an error if the compiler is older than GCC 15.2.
- The recorded submodule commit pins the LibXR version. A daily CI job also builds against LibXR `master` to reveal compatibility changes early; its failure does not fail the workflow.
- The README shows no motor, CAN, IMU or referee system example, and names no specific development board or schematic.
- The README gives no standalone command-line flash command. It covers starting the OpenOCD server and downloading through VS Code with Cortex-Debug.
- License is Apache-2.0. WCH code in `Core/` and `Peripheral/`, the startup file and the `FreeRTOS/` code keep the copyright and license notices in their own file headers.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
