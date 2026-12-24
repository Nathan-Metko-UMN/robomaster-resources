# LibXR_CppCodeGenerator: C++ code generator for STM32, MSPM0 and HPM projects (xrobot-org)

<!-- source: https://github.com/xrobot-org/LibXR_CppCodeGenerator -->
<!-- section: embedded/tools -->
<!-- about: Python tool that turns STM32CubeMX, TI SysConfig and HPM Pinmux projects into C++ peripheral setup code for the LibXR framework. -->

Python command-line tool `libxr` that reads a chip vendor's pin configuration project and generates C++ peripheral objects and an `app_main` entry function for the LibXR framework. It is not tied to one robot type. Published as a pip package; the README examples use version 6.0.1, and the repository has a test suite.

[Repository](https://github.com/xrobot-org/LibXR_CppCodeGenerator) · Python · license: Apache-2.0 · last change 2026-12-17

## What you need

- Python 3.10 or later
- pipx, or pip on Windows or inside a virtual environment
- STM32: an STM32CubeMX project with `Core/`, one `.ioc` file and `CMakeLists.txt` (Toolchain / IDE set to CMake)
- STM32 build: GCC (arm-none-eabi) or ST Arm Clang, with CMake
- MSPM0: a TI SysConfig project with one `.syscfg` file at the root and a `main.c` that calls `SYSCFG_DL_init()` before `app_main()`
- MSPM0: `SYSCONFIG_TOOL` and `MSPM0_SDK_INSTALL_DIR` set, or an existing SysConfig output newer than the `.syscfg`
- HPM: an HPM Pinmux Tool project (`.hpmpc`)
- LibXR library; the STM32 setup command adds it as a Git submodule

## Build and run

1. Install with `pipx install libxr` (or `pip install libxr` on Windows or in a virtual environment), restart the terminal, then check with `libxr --version`.
2. STM32: in the CubeMX project folder run `libxr stm32 setup -t usart1`, where `-t` names the device used as the terminal. It adds LibXR, parses the `.ioc`, generates code and edits CMake.
3. Include `app_main.h` and call `app_main()` from the default FreeRTOS task, or from `main()` on bare metal, inside CubeMX USER CODE sections.
4. Build with the command that setup prints, for example `cmake --preset debug && cmake --build --preset debug`. The build also makes `.hex` and `.bin` files.
5. Change buffer sizes, USB serial ports, terminal device or thread priorities in `User/libxr_config.yaml`, then run `libxr gen -i .config.yaml -o User/app_main.cpp`.
6. After changing the `.ioc`, run `libxr parse` to refresh `.config.yaml`, then run `libxr gen` again.
7. To use XRobot modules, add `--xrobot` to `libxr gen`, run `libxr stm32 cmake`, then follow the separate XRobot tool's steps: `xrobot init`, `xrobot module add`, `xrobot setup`, `xrobot instance add`.
8. For other chips use `libxr mspm0 setup` or `libxr hpm setup`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/README.md) | Install steps, commands, settings and sample output, in Chinese and English |
| [`src/libxr/cli.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/src/libxr/cli.py) | Command-line module for the `libxr` command, judging by its name |
| [`src/libxr/peripheral_analyzer_stm32.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/src/libxr/peripheral_analyzer_stm32.py) | STM32 project analyzer; `_mspm0` and `_hpm` versions sit beside it |
| [`src/libxr/generator_code_stm32.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/src/libxr/generator_code_stm32.py) | STM32 C++ generator; `_mspm0` and `_hpm` versions sit beside it |
| [`src/libxr/generator_stm32_cmake.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/src/libxr/generator_stm32_cmake.py) | STM32 CMake integration |
| [`src/libxr/stm32_flash_generator.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/src/libxr/stm32_flash_generator.py) | Flash sector table generation |
| [`src/libxr/stm32_toolchain_switch.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/src/libxr/stm32_toolchain_switch.py) | Switching between GCC and ST Arm Clang |
| [`src/libxr/libxr_config_file.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/src/libxr/libxr_config_file.py) | Handling of the `libxr_config.yaml` settings file |
| [`src/libxr/pin_data/`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/tree/master/src/libxr/pin_data) | Compressed pin data for STM32 families, MSPM0 and HPM, with vendor license files |
| [`tests/data/`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/tree/master/tests/data) | Sample STM32, MSPM0 and HPM inputs, plus expected `app_main.cpp` files for MSPM0 and HPM |
| [`scripts/gen_libxr_version.py`](https://github.com/xrobot-org/LibXR_CppCodeGenerator/blob/master/scripts/gen_libxr_version.py) | Records the current LibXR master commit; run it before installing from source |

## Good to know

- The README is bilingual, so an English reader can use it directly. It links to English STM32 docs at https://xrobot.work/en/docs/code_gen/stm32.
- Hand-written code survives regeneration only between the `User Code Begin` and `User Code End` markers in `User/app_main.cpp`.
- Different tool versions generate different code. `User/libxr_config.yaml` records the version under `generator`; install that same version, for example `pipx install libxr==6.0.1`.
- Changes from 5.x: priorities are now levels 0 to 4 converted to RTOS priorities, USB OTG device objects have new names, and all CubeMX library targets use `-O2` in Debug builds.
- SPI uses DMA only when both directions have it enabled in CubeMX; otherwise it polls. UART gets buffers only for directions with DMA. USB output is off by default if a CubeMX USB middleware such as `USB_DEVICE` is enabled.
- DMA buffers are aligned to 32 bytes on F7, H7 and N6, which have a data cache, and to 4 bytes on chips without one. `dma_section` places a buffer in a chosen memory section.
- The optional database is off by default. When enabled it uses the last two flash sectors, so keep firmware out of them.
- The tool only sets up peripherals and the build. The README sections read describe no motor control, chassis, gimbal or referee system code.
- Apache-2.0 license; the bundled ST, TI and HPM pin data has separate license files. This note covers the README only up to its MSPM0 section, so any later HPM details were not checked.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
