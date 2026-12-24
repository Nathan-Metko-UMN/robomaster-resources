# RM-EC-Demo-Robo: STM32F407 embedded control example project with VS Code and EIDE (2026)

<!-- source: https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE -->
<!-- section: embedded/frameworks -->
<!-- about: Example STM32F407 embedded control project in C and C++ using VS Code, EIDE, ARM GCC, FreeRTOS and ETL, with generated code, libraries and robot code kept in separate folders. -->

Example RoboMaster embedded control project for an STM32F407, written in mixed C and C++ and built from VS Code with the EIDE extension. It shows a project layout and toolchain. The README names no team, robot type or finished robot functions, and the repository is archived.

[Repository](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE) · C · 2026 · license: BSD-3-Clause · last change 2026-06-06

## What you need

- STM32F407 main controller (exact board not stated)
- CMSIS-DAP debug probe
- VS Code with the EIDE (Embedded IDE) extension and the other extensions the workspace recommends
- ARM GCC toolchain (`arm-none-eabi-gcc`), downloaded through EIDE
- OpenOCD, downloaded through EIDE
- Python 3.10 or newer for `script.py`, installed from python.org or through uv
- clang-format 18 or newer and clang-tidy 18 or newer, installed separately from EIDE
- clangd VS Code extension
- Git submodules: `lib/ecx` (internal shared library) and `lib/etl` (Embedded Template Library)

## Build and run

1. Clone the repository together with its Git submodules; the project's own instructions are in `docs/git-submodule.md`.
2. Install VS Code, EIDE and the workspace's recommended extensions. A separate VS Code profile keeps them isolated from other projects.
3. Disable or uninstall the Microsoft C/C++ extension, because it conflicts with clangd.
4. Download ARM GCC and OpenOCD through EIDE. Install clang-format and clang-tidy yourself, then check them with `python3 script.py check-tools`.
5. Open `RMEC.code-workspace` in VS Code.
6. In the EIDE panel, select the `Debug` or `Release` target and click Build. This also generates `compile_commands.json` for clangd and clang-tidy.
7. Connect the board through a CMSIS-DAP probe and flash it from EIDE.
8. For formatting and static analysis, list the options with `python3 ./script.py -h` or `python3 ./script.py fmt -h`. With uv, use `uv run -s ./script.py -h`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE/blob/main/README.md) | Folder layout, tool list, build and flash steps, compiler flags (Chinese) |
| `docs/git-submodule.md` | How to fetch the repository with its submodules |
| [`RMEC.code-workspace`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE/blob/main/RMEC.code-workspace) | VS Code workspace settings and recommended extensions; open this file to start |
| [`.eide/`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE/tree/main/.eide) | EIDE project configuration: targets, toolchain, flashing |
| [`src/`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE/tree/main/src) | Main robot code, the only folder that formatting and static analysis cover |
| `src/tasks/` | RTOS tasks |
| `bsp/CubeMX/` | STM32CubeMX output: HAL, FreeRTOS, USB |
| [`bsp/`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE/tree/main/bsp) | Board support interfaces that connect the CubeMX code to the rest of the project |
| `lib/ecx/` | Submodule with shared algorithms, protocols and RTOS wrappers |
| `lib/etl/` | Submodule with the Embedded Template Library |
| [`lib-config/`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE/tree/main/lib-config) | Configuration files for the external libraries, including ETL |
| [`script.py`](https://github.com/inaku-Gyan/RM-EC-Demo-Robo--EIDE/blob/main/script.py) | Cross-platform helper for formatting and static analysis |

## Good to know

- The README does not say which robot, motors, sensors or control functions the code supports, and gives no wiring, pin map or test results. Read `src/` and `bsp/` to find out.
- Generated code, external libraries and robot code sit in separate folders. Avoid hand edits in `bsp/CubeMX/`, since regenerating from CubeMX can conflict with them.
- Libraries in `lib/` are normally left unmodified; their settings go in `lib-config/`.
- C++ is built without RTTI, exceptions, thread-safe static initialization or `__cxa_atexit` (`-fno-rtti`, `-fno-exceptions`, `-fno-threadsafe-statics`, `-fno-use-cxa-atexit`).
- `-D__PROGRAM_START` is set to skip `__cmsis_start` in the CMSIS V5.4.1 file `cmsis_gcc.h`, which does not compile as C++.
- Builds run through the EIDE extension. The README gives no command-line build and says there is no need to call the compiler by hand.
- `lib/ecx` is described as an internal shared library. Check that you can fetch this submodule before planning to use the project.
- The repository is archived: created 2026-05-02, last changed 2026-06-06. The README does not name a successor.
- License is BSD-3-Clause. The submodules are separate projects, so check their licenses too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
