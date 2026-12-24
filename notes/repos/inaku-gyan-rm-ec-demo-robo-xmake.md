# EC-Project-Demo: STM32F407 C++20 robot firmware template built with Xmake (2026)

<!-- source: https://github.com/inaku-Gyan/RM-EC-Demo-Robo--Xmake -->
<!-- section: embedded/frameworks -->
<!-- about: Archived STM32F407 firmware template using Xmake, C++20 and static FreeRTOS tasks, with CubeMX code kept separate and a USB CDC link to a Linux onboard computer. -->

Demo project layout for RoboMaster embedded control firmware on an STM32F407. It talks to a Linux onboard computer over USB CDC and is meant to drive motors and other actuators. It targets no specific robot type, the team is not named, and the repository is archived after two days of activity.

[Repository](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--Xmake) · C · 2026 · license: BSD-3-Clause · last change 2026-05-02

## What you need

- STM32F407 board (Cortex-M4F with FPU); exact board not named
- Linux onboard computer connected by USB CDC
- arm-none-eabi-gcc, from STM32CubeCLT, a Linux package or Homebrew
- Xmake 2.8 or newer
- OpenOCD, only for `xmake flash`
- Debug probe: CMSIS-DAP, ST-Link or J-Link
- STM32CubeMX, only to change peripheral setup
- FreeRTOS (CMSIS-RTOS v2 API) and STM32 HAL
- clang-format, clang-tidy and clangd for code checks and editing

## Build and run

1. Install arm-none-eabi-gcc and Xmake. On Windows the README recommends STM32CubeCLT; on Linux run `apt install gcc-arm-none-eabi openocd`.
2. Configure once per machine from the project root: `xmake f -p cross -a arm -m release`. If the toolchain is not found, add `--sdk=<path-to-GNU-tools-for-STM32>`.
3. Build with `xmake`, or rebuild with `xmake -r`. Output is `ec_demo.elf`, `.hex`, `.bin` and `.map` in `build/cross/arm/release/`.
4. Flash with `xmake flash` (CMSIS-DAP by default). Use `--probe=stlink` or `--probe=jlink` for other probes, `--port=<serial>` to pick one of several, `--file=custom.hex` for another image.
5. For VSCode, copy `.vscode/settings.example.json` to `.vscode/settings.json` and install the clangd, xmake and Cortex-Debug extensions.
6. Generate the clangd index with `xmake project -k compile_commands`. Repeat after adding or removing source files.
7. Before committing, run `xmake fmt` and `xmake lint`. Add `--check` to report without changing code. Lint needs `compile_commands.json` first.
8. Clean with `xmake distclean`; add `-a` to also delete `compile_commands.json` and `.cache/`.

## Where things are

| Path | What is there |
|---|---|
| `src/entry.cpp` | `user_init()`, the application entry point that creates every task |
| `src/driver/` | Drivers for on-board devices, tied to the hardware |
| `src/comm/` | USB CDC protocol layer for the onboard computer link |
| `src/tasks/` | FreeRTOS task functions |
| `lib/ecx/` | Shared middleware: FreeRTOS wrappers, PID and filter templates, COBS and CRC tools |
| `bsp/interface.h` | C-compatible header, the only interface between CubeMX code and C++ |
| `bsp/CubeMX/CubeMX.ioc` | CubeMX project; open it to change peripherals and regenerate |
| [`xmake.lua`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--Xmake/blob/main/xmake.lua) | Main Xmake build file |
| [`xmake/`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--Xmake/tree/main/xmake) | Build scripts for the toolchain, CubeMX code and custom tasks |
| `tools/openocd/` | OpenOCD configs for the three supported probes |
| [`CLAUDE.md`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--Xmake/blob/main/CLAUDE.md) | Rules for what may be modified in each directory |
| [`.clang-tidy`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--Xmake/blob/main/.clang-tidy) | Static check and naming rules; all warnings are errors |

## Good to know

- The README describes architecture and tooling, not robot functions. It lists no motor models, control loops, pin map, message format or test results, so check `src/` to see what is implemented.
- CubeMX code stays C11 and is treated as read-only. USER CODE sections hold a single call into functions declared in `bsp/interface.h`, and the logic lives in C++ under `src/`.
- HAL callbacks are registered in `user_init()` with `RegisterCallback`; `stm32f4xx_hal_msp.c` is left untouched.
- Tasks are free functions with file-local static state, created by `xTaskCreateStatic`. Heap allocation of RTOS objects is forbidden.
- Exceptions, RTTI and thread-safe static initialization are disabled by compiler flags. Application code builds with `-Wall -Wextra -Werror`, so any warning stops the build.
- By project rule, enforced in code review: no virtual functions, `std::function`, `std::vector`, `std::string`, `new`/`delete` or global hardware objects.
- `lib/ecx/` is maintained in a separate repository that the README does not link. The project rule is to use it here without editing it.
- To adapt it, regenerate the peripheral setup from the `.ioc` file and write your own drivers, protocol messages and tasks in `src/`. The style rules call for code comments in Chinese.
- License is BSD-3-Clause. The repository was created 2026-04-30, last changed 2026-05-02 and is now archived; no successor is named.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
