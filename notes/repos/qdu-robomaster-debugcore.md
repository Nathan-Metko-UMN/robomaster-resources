# DebugCore: terminal debug commands for LibXR firmware modules, QDU-Robomaster

<!-- source: https://github.com/QDU-Robomaster/DebugCore -->
<!-- section: embedded/tools -->
<!-- about: Header-only C++ library by QDU-Robomaster that adds terminal commands to LibXR firmware modules for printing selected fields once or at a set interval. -->

Header-only C++ library from QDU-Robomaster (Qingdao University) that gives a firmware module a terminal command for printing its internal values once or repeatedly. It is not tied to one robot type; the team's Launcher module uses it for its `launcher` command.

[Repository](https://github.com/QDU-Robomaster/DebugCore) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-10-11

## What you need

- LibXR (uses `LibXR::STDIO::Printf` and `LibXR::Thread`; no version given)
- A terminal that serves LibXR RamFS command files
- An XRobot-style project with module manifests and `User/xrobot.yaml`

## Build and run

1. Add `QDU-Robomaster/DebugCore` to `depends` in your own module's manifest and include `DebugCore.hpp`. Do not run `xrobot instance add` on it; it is a library and the command refuses.
2. Define a view table, `std::array<debug_core::ViewEntry<uint8_t>, N>`, that maps names such as `state` and `full` to values. Build field masks with `debug_core::view_bit(view)` and combine views with `|`.
3. Live mode: list fields with `DEBUG_CORE_LIVE_U8`, `_F32`, `_BOOL` or `_CUSTOM`, then call `debug_core::run_live_command(...)` from your `int DebugCommand(int argc, char** argv)`.
4. Structured mode instead: define a snapshot struct, list fields with `DEBUG_CORE_FIELD_*`, fill a `debug_core::StructuredProvider<T>` including its `capture` function, and call `debug_core::run_structured_command(...)`.
5. Register the command: pass `debug_core::command_thunk<Owner, &Owner::DebugCommand>` and the object pointer to `LibXR::RamFS::CreateFile`, then call `ramfs.Add(cmd_file_)` in the constructor.
6. Print once from the terminal: `launcher once state` or `launcher motor`. The command name alone prints help.
7. Print repeatedly: `launcher monitor 5000 100 heat` prints the `heat` view every 100 ms for 5000 ms. A view name in place of the interval also works; the interval is then 1000 ms and no more arguments are accepted.

## Where things are

| Path | What is there |
|---|---|
| [`DebugCore.hpp`](https://github.com/QDU-Robomaster/DebugCore/blob/master/DebugCore.hpp) | The whole library: `debug_core` namespace and `DEBUG_CORE_*` macros |
| [`README.md`](https://github.com/QDU-Robomaster/DebugCore/blob/master/README.md) | Command format and integration examples, in Chinese and English |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/DebugCore/blob/master/CMakeLists.txt) | CMake build file |
| [`.github/`](https://github.com/QDU-Robomaster/DebugCore/tree/master/.github) | GitHub configuration; contents not described |
| [`LICENSE`](https://github.com/QDU-Robomaster/DebugCore/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is bilingual, so an English reader can use it directly.
- `monitor` blocks the command until its time is up. The default interval is 1000 ms, and `monitor` with no time prints only once.
- Live mode reads object members at print time and suits custom output such as full PID parameters. Structured mode takes a snapshot first, so sampling and printing are separate.
- For shared state in Live mode, pass `lock_self` and `unlock_self` to `run_live_command`; they are called before and after each print.
- The default view prints every field; other views print only fields whose mask includes them. Floats show 4 decimal places. Bad arguments print `Error: ...` and return -1.
- Launcher keeps its debug code in `.inl` files compiled only when `DEBUG` is defined. The README shows the include guards that prevent circular inclusion.
- The README only describes printing values. It documents no command for changing parameters at run time.
- The README gives no standalone build steps, supported boards, LibXR version, or figures for memory or CPU cost.
- Licensed under Apache-2.0. The repository was created 2026-02-15 and last changed 2026-10-11.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
