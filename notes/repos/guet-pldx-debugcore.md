# DebugCore (PLDX): shared terminal debug commands for robot firmware modules

<!-- source: https://github.com/GUET-PLDX/DebugCore -->
<!-- section: embedded/tools -->
<!-- about: C++ header from PLDX that adds one-shot and repeating terminal debug commands, with selectable field views, to robot firmware modules. -->

A C++ header from PLDX (Guilin University of Electronic Technology) that lets firmware modules such as a gimbal, launcher or chassis print their internal fields from a terminal. It handles command parsing, argument checks and view-based printing. It is a support library, not robot control code.

[Repository](https://github.com/GUET-PLDX/DebugCore) · C++ · PLDX (Guilin University of Electronic Technology) · license: not stated · last change 2026-11-23

## What you need

- C++ firmware project with a RamFS command entry point
- LibXR 2.0 (the README describes static assembly with it)
- xrobot 1.0.1 (uses `module` and ordered `args`)
- No specific hardware; the README lists both required hardware and module dependencies as None

## Build and run

1. Define a view enum, build a bit mask per view with `debug_core::view_bit(...)`, and list view names in a `ViewEntry<uint8_t>` array.
2. Live mode (recommended): list fields with `DEBUG_CORE_LIVE_U8`, `_F32`, `_BOOL` or `_CUSTOM`, then return `debug_core::run_live_command(...)` with the module name, tables, `argc`, `argv` and default view.
3. Structured mode: define a snapshot struct, list its fields with `DEBUG_CORE_FIELD_U8`, `_F32` or `_BOOL`, then use `debug_core::StructuredProvider<T>` with `run_structured_command(...)`.
4. To keep debug code out of release builds, put it in an `.inl` file and include that at the end of the module header inside `#ifdef DEBUG`. The README shows the guard macros using `Mecanum.hpp` and `MecanumDebug.inl`.
5. Print one reading in the terminal: `gimbal once state`. The form is `module once [view]`; `module <view>` also works, and `module` alone prints help.
6. Print repeatedly: `gimbal monitor 5000 100 pid`. The form is `module monitor <time_ms> [interval_ms] [view]`, so this runs for 5000 ms at 100 ms intervals.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GUET-PLDX/DebugCore/blob/master/README.md) | Command format, minimal examples of both modes, locking advice and the debug-only include pattern (in Chinese) |
| [`DebugCore.hpp`](https://github.com/GUET-PLDX/DebugCore/blob/master/DebugCore.hpp) | The library header |
| [`CMakeLists.txt`](https://github.com/GUET-PLDX/DebugCore/blob/master/CMakeLists.txt) | CMake build file |

## Good to know

- Live mode reads the current object's members at print time and needs no snapshot struct. It suits custom formats such as full PID parameters or multi-line output.
- Structured mode copies values once and prints them by field offset. Use it when sampling time must be separate from printing time, or when fields come from several sources.
- `run_live_command(...)` accepts `lock_self` and `unlock_self` to protect shared state. Lock only while reading shared members: blocking work under the lock, such as CAN transmission or slow IO, can hang the terminal command.
- The README suggests keeping a `full` view as the default so one command shows everything.
- View names and fields are not built in: each module must define its own. Examples in the README include `state`, `pid`, `heat` and `motion`.
- With LibXR 2.0 static assembly, constructors receive peripherals and services explicitly, instances are created in dependency order, and the generated monitor loop calls `OnMonitor()` directly.
- The README refers to firmware examples in `User/RobotConfig/`, but that folder is not in this repository.
- The README gives no build steps, compiler version, supported board list, or terminal connection instructions.
- No license is stated, so reuse terms are unclear. Ask the team before copying the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
