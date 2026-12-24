# ITL team guide: STM32 development in VS Code with CMake, DAP/J-Link and Ozone

<!-- source: https://github.com/RM-ITL/Electronic-control_Environment -->
<!-- section: embedded/tools -->
<!-- about: ITL team guide and config files for building, flashing and debugging STM32 CubeMX projects in VS Code with CMake, DAP or J-Link, and Ozone. -->

A picture-based setup guide with reusable VS Code config files from the RoboMaster team ITL. It takes a CubeMX project through build, flash and debug on Windows. It is a toolchain template, not robot code. The author says they only started learning recently and warns of bugs.

[Repository](https://github.com/RM-ITL/Electronic-control_Environment) · C · license: MIT · last change 2025-11-05

## What you need

- Windows PC (the guide uses .exe tools and Git Bash)
- VS Code with C/C++, CMake, CMake Language Support, Cortex-Debug and Task Buttons extensions
- CMake, Ninja, arm-none-eabi-gcc and OpenOCD, callable from the terminal (versions not given)
- Git Bash as the default VS Code terminal
- STM32 CubeMX with CMake available as the toolchain option
- STM32 board; the example blinks an LED on an STM32H7 board
- DAP debug probe (wireless used in the example) or J-Link
- Ozone V3.24, optional, for debugging outside VS Code

## Build and run

1. Install the tools, then check each one with `cmake --version`, `ninja --version`, `arm-none-eabi-gcc --version` and `openocd.exe --version`.
2. In CubeMX, open Project Manager, set Toolchain to CMake and generate the project.
3. Copy `.vscode/` and `update_config.sh` into the project folder, then open that folder in VS Code.
4. In `.vscode/c_cpp_properties.json`, set the compiler path to your own `arm-none-eabi-gcc.exe`, using `/` instead of `\`.
5. Run `update_config.sh` in the Git Bash terminal, following the usage notes at the top of the script. It updates the chip and project names in `.vscode/`.
6. Click the status bar buttons in order: configure, build, flash (dap). Configure is needed only once unless you delete `build/`.
7. For J-Link, also copy `flash.jlink`, set the J-Link tool path in it to yours, and add the matching block from `CMake.txt` to the end of the main `CMakeLists.txt`.
8. To debug, open the VS Code debug panel and choose DAP. Add variables to the watch list, or to Cortex Live Watch to see them change while running.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-ITL/Electronic-control_Environment/blob/main/README.md) | The full guide in Chinese, mostly screenshots |
| [`.vscode/`](https://github.com/RM-ITL/Electronic-control_Environment/tree/main/.vscode) | VS Code configs to copy into a project, including launch.json and c_cpp_properties.json |
| [`update_config.sh`](https://github.com/RM-ITL/Electronic-control_Environment/blob/main/update_config.sh) | Script that changes the chip and project names in the .vscode files to match the current project |
| [`CMake.txt`](https://github.com/RM-ITL/Electronic-control_Environment/blob/main/CMake.txt) | Blocks to paste into CMakeLists.txt: J-Link flashing and serial printing of floats |
| [`flash.jlink`](https://github.com/RM-ITL/Electronic-control_Environment/blob/main/flash.jlink) | J-Link flashing file; contains a tool path you must change |
| [`LED_CMake/`](https://github.com/RM-ITL/Electronic-control_Environment/tree/main/LED_CMake) | Project folder, by name an LED example built with CMake; the README does not describe it |
| [`LED_CMake_C/`](https://github.com/RM-ITL/Electronic-control_Environment/tree/main/LED_CMake_C) | Second LED project folder; how it differs from LED_CMake is not explained |
| [`images/`](https://github.com/RM-ITL/Electronic-control_Environment/tree/main/images) | Image folder, by name the guide's screenshots |

## Good to know

- Known problem: on STM32F103 chips the script leaves the wrong chip selected, so you must correct it by hand.
- The script only fixes chip and project names. It does not detect or repair other config errors.
- Before using someone else's project, delete its `build/` folder and configure again, or you get path errors. The author says the script can then be skipped.
- New source folders are not picked up automatically. Add your .c files and include directories to the main `CMakeLists.txt`; the guide shows this with a BSP folder.
- To print floats over the redirected serial port, copy the matching block from `CMake.txt` to the end of `CMakeLists.txt`.
- Many settings appear only in screenshots, so a text translation of the README will miss steps. The Ozone section is almost all images and stops at adding debug variables.
- The README also has a beginner walkthrough for creating a GitHub repository and pushing code, including merging unrelated histories.
- No robot control code is described. The season and exact tool versions, apart from Ozone V3.24, are not stated.
- MIT license. Last change listed is 2025-11-05.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
