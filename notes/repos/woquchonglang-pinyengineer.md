# PinyEngineer: engineer robot firmware, PIONEER, RoboMaster 2026

<!-- source: https://github.com/woquchonglang/PinyEngineer -->
<!-- section: embedded/engineer-control -->
<!-- about: PIONEER's 2026 engineer robot firmware in C++ for two boards, with teach-pendant arm control, one-key ore handling, chassis power control and self-righting. -->

C++ firmware for team PIONEER's 2026 engineer robot: chassis, gimbal, arm, teach pendant, client UI and communication between two boards. Every item on the README feature list is ticked, but the README also warns that its PinyCore base is in early development, with bugs and breaking changes possible.

[Repository](https://github.com/woquchonglang/PinyEngineer) · C++ · PIONEER (South China Normal University) · 2026 · license: not stated · last change 2026-06-06

## What you need

- cmake >= 3.24
- ninja >= 1.1
- arm-none-eabi toolchain >= 10.3.1, or LLVM for Arm (experimental)
- python >= 3.2 with kconfiglib
- Debugging: openocd >= 0.12.0 with cortex-debug or codelldb in VS Code; Ozone 3.24, FreeMASTER >= 3.1.3 and SystemView are also listed
- Suggested: clangd >= 20.0, clang-format >= 20.0, commitizen, ccache
- Two controller boards (models not stated in the README)
- Arm motors named in the control list: 8016, 10010L, 4310, 4340, 8009
- Video link remote control with a three-position C/N/S switch, plus a teach pendant for arm tracking

## Build and run

1. Install the toolchain, CMake, Ninja, Python and kconfiglib. Keep internet access for the first build, because it downloads third-party libraries from GitHub.
2. Configure with `cmake -B build -G Ninja`.
3. To build from a preset file in the root folder, use `cmake -B build -G Ninja -DCONFIG_NAME=yourconfig`. The root holds `masterconfig` and `slaveconfig`, which by name look like the presets for the two boards.
4. To change options in a menu, run `cmake --build ./build --target menuconfig`.
5. Compile with `ninja -C build`.
6. Keyboard and mouse mode: set the remote switch to C, then press Ctrl+Z to enable chassis, gimbal and arm. Ctrl+C disables them. WASD drives, Shift speeds up, and R lets the teach pendant control the arm.
7. Remote mode: N drives the chassis and two arm joints with the sticks; S moves four arm joints. In S, fn1 selects normal arm control and fn2 teach mode. In both, the trigger grabs and the pause key releases.
8. One-key sequences: G+C picks up ore, G+V stores it, G+B takes it from storage. Each press runs the next of 6 paths. Left click picks a path number; add right click to the key combination to jump to it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/woquchonglang/PinyEngineer/blob/2026/README.md) | Feature list, full key bindings, tool versions, build commands |
| [`Src/`](https://github.com/woquchonglang/PinyEngineer/tree/2026/Src) | Firmware source; includes `Src/Utils/Lazy`, the delayed-construction helper |
| [`Lib/`](https://github.com/woquchonglang/PinyEngineer/tree/2026/Lib) | Libraries (contents not listed) |
| [`masterconfig`](https://github.com/woquchonglang/PinyEngineer/blob/2026/masterconfig) | Configuration file, by name for the master board |
| [`slaveconfig`](https://github.com/woquchonglang/PinyEngineer/blob/2026/slaveconfig) | Configuration file, by name for the slave board |
| [`Kconfig`](https://github.com/woquchonglang/PinyEngineer/blob/2026/Kconfig) | Option definitions behind menuconfig |
| [`CMakeLists.txt`](https://github.com/woquchonglang/PinyEngineer/blob/2026/CMakeLists.txt) | Top-level build script |
| `.docs/profile.md` | Further project details, linked from the README |
| `.docs/CONTRIBUTING.md` | Contribution guide |
| [`test/`](https://github.com/woquchonglang/PinyEngineer/tree/2026/test) | Tests, by name (contents not listed) |
| [`tools/`](https://github.com/woquchonglang/PinyEngineer/tree/2026/tools) | Tools, by name (contents not listed) |

## Good to know

- No license is stated, so ask the authors before reusing the code.
- The README gives no flashing command, main controller model, wiring or CAN ID list. It names debug tools only.
- Do not call HAL functions before `main` runs. Objects whose constructors use HAL must not be globals; use a global pointer or `Src/Utils/Lazy` and construct them during initialization.
- The arm controls are tied to specific joints and motors (yaw 8016, 4310 and 4340; pitch 10010L, 4310 and 8009). Expect to rework arm control and the 6 stored paths for a different arm.
- Ctrl+Shift+E resets the end of the arm. Check first that it can move without hitting anything.
- The gripper uses F+C to grab and F+V to release, while C and V alone close and open the ore storage servo. Hold F first, or the storage servo may move instead.
- Other listed functions: chassis power control, spinning, speed bump modes, gimbal follow and self-righting after a rollover. The README does not explain how they work and gives no test results.
- The operator UI shows both the current and the target step of the one-key sequences. Ctrl+Shift+B resets the UI, even when the robot is not enabled.
- Created 2026-04-03, last changed 2026-06-06, 1 star. The key bindings are in Chinese; the requirements section is in English.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
