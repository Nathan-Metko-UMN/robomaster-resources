# blank_framework: empty STM32F407 project with VS Code and Ozone guide, Alliance 2024

<!-- source: https://github.com/Alliance-EC/blank_framework -->
<!-- section: embedded/tools -->
<!-- about: Blank STM32F407IG project from team Alliance (2024) with CubeMX, Embedded IDE, VS Code and Ozone files, plus a Chinese debugging guide; no robot control code. -->

A blank embedded control project for an STM32F407IG main controller from team Alliance (Nanjing University of Science and Technology), season 2024. It holds project and debugger configuration files plus a long guide to debugging in VS Code and SEGGER Ozone. It is not tied to a robot type and is indexed as having no robot control code.

[Repository](https://github.com/Alliance-EC/blank_framework) · C · Alliance (Nanjing University of Science and Technology) · 2024 · license: MIT · last change 2023-10-18

## What you need

- STM32F407IG board (Cortex-M4)
- J-Link or CMSIS-DAP (DAP-Link) debug probe, connected over SWD
- VS Code
- Embedded IDE extension for VS Code (the repository has an `.eide/` folder)
- Cortex-Debug extension for VS Code
- SEGGER Ozone
- STM32CubeMX to edit the `.ioc` file

## Build and run

1. Open `blank_framework.code-workspace` in VS Code with the Embedded IDE extension installed. The README leaves the toolchain setup to linked Chinese videos and a Feishu document.
2. Build the project. The README says the `.elf` file is written to the `build` folder.
3. For Ozone, open `ozone_debug.jdebug`, or use File > New > New project wizard: choose the Cortex-M4 core, an SVD file, SWD, your probe, then the built `.elf`.
4. If the code uses FreeRTOS and Ozone does not offer the plugin, enter `Project.SetOSPlugin("FreeRTOSPlugin_CM4")` in the Ozone console.
5. To plot a variable in Ozone, select it and press Ctrl+W to watch it, then Ctrl+G to graph it. If nothing appears, set Sample Freq to 100 Hz or 200 Hz.
6. After editing code in VS Code, rebuild. Ozone detects the changed `.elf` and offers to reload and download it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-EC/blank_framework/blob/master/README.md) | Guide in Chinese: VS Code extensions, debugging panels, shortcuts, Ozone setup and live graphs |
| [`blank_framework.ioc`](https://github.com/Alliance-EC/blank_framework/blob/master/blank_framework.ioc) | STM32CubeMX configuration |
| [`blank_framework.code-workspace`](https://github.com/Alliance-EC/blank_framework/blob/master/blank_framework.code-workspace) | VS Code workspace file to open first |
| [`.eide/`](https://github.com/Alliance-EC/blank_framework/tree/master/.eide) | Embedded IDE project settings |
| [`.vscode/`](https://github.com/Alliance-EC/blank_framework/tree/master/.vscode) | VS Code settings folder |
| [`ozone_debug.jdebug`](https://github.com/Alliance-EC/blank_framework/blob/master/ozone_debug.jdebug) | Saved Ozone debug project |
| [`Core/`](https://github.com/Alliance-EC/blank_framework/tree/master/Core) | Application source folder of the CubeMX project |
| [`Drivers/`](https://github.com/Alliance-EC/blank_framework/tree/master/Drivers) | Driver folder of the CubeMX project |
| [`STM32F407IGHX_FLASH.ld`](https://github.com/Alliance-EC/blank_framework/blob/master/STM32F407IGHX_FLASH.ld) | Linker script for running from flash; a RAM version sits beside it |
| [`.clang-format`](https://github.com/Alliance-EC/blank_framework/blob/master/.clang-format) | Code formatting rules |
| [`conf.cppcheck`](https://github.com/Alliance-EC/blank_framework/blob/master/conf.cppcheck) | Cppcheck static analysis configuration |

## Good to know

- The README explains tools, not code. It does not list the configured pins, peripherals or clock settings, so check `blank_framework.ioc` before using it on your board.
- No written build or flash commands and no tool versions are given. Environment setup is only linked, as two Bilibili videos and one Feishu document.
- The README mentions printing logs with `bsp_log` to the Ozone terminal, but no such module is visible in the top-level file list.
- Cortex-Debug live watch is enabled with `liveWatch` in `launch.json`. The README gives a maximum refresh rate of 4 Hz and recommends Ozone for faster sampling and graphs.
- The README warns that more than 5 breakpoints make a debug session fail on this microcontroller.
- Ozone saves sampled variable values to a CSV file. The README suggests using this data for system identification and feedforward design.
- The README says an SVD file for viewing peripheral registers is in the repository root, but none appears in the top-level list. It also says Ozone ships with SVD files.
- MIT license. Created 2023-10-14 and last changed 2023-10-18, so extension and tool advice may be out of date.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
