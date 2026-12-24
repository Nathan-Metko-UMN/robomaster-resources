# Horizon Control Framework: STM32 robot firmware base, Horizon (NCST)

<!-- source: https://github.com/NCST-Horizon-RM/Horizon_Control_Framework -->
<!-- section: embedded/frameworks -->
<!-- about: C firmware framework on STM32 HAL and FreeRTOS that shares one codebase across F407 and H723 boards, with hero and mecanum infantry builds, by team Horizon. -->

Embedded control framework in C for RoboMaster robots by team Horizon of North China University of Science and Technology. One codebase serves STM32F4 and STM32H7 boards. Presets named in the README cover a hero and a mecanum infantry with separate chassis and gimbal builds. Completeness is not stated.

[Repository](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework) · C · Horizon (North China University of Science and Technology) · license: not stated · last change 2026-12-24 · **[Code tour](../code-tours/ncst-horizon-rm-horizon-control-framework.md)**

## What you need

- STM32F407 or STM32H723 board (presets F407-3 and H723-1)
- CMake 3.22 or newer
- Ninja
- ARM GNU Toolchain, with arm-none-eabi-gcc on PATH
- STM32 HAL and CMSIS (kept in each board folder)
- FreeRTOS, CMSIS-DSP and USB library (kept in each board folder)

## Build and run

1. Install CMake, Ninja and the ARM GNU Toolchain, and add the toolchain to `PATH`.
2. Pick a preset from `CMakePresets.json`. Names follow board-app-build type, for example `F407-3_Mecanum_Infanty_Chassis-Debug` (spelled this way in the repository).
3. Configure: `cmake --preset H723-1_Catapult_Hero-Debug`
4. Build: `cmake --build build/H723-1_Catapult_Hero-Debug`
5. Collect the `.elf`, `.hex` and `.bin` files from `build/<preset-name>/`.
6. After adding a new app under a board's `App/` folder, run `scripts/generate_cmake_presets.py` to update the shared presets.
7. Keep personal build settings in `CMakeUserPresets.json`, which is not committed.

## Where things are

| Path | What is there |
|---|---|
| [`CMakePresets.json`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/master/CMakePresets.json) | Board and app combinations; start here to see what can be built |
| [`CMakeLists.txt`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/master/CMakeLists.txt) | Selects and checks the board and app, then hands over to the board's own build file |
| `Common/Algorithm/` | Control, filtering, kinematics and power control |
| `Common/Device/` | Peripheral drivers: types and pure functions, no stored data |
| `Common/System/` | Message center, event bus and system state |
| `Common/Utils/` | Shared definitions, math library, offline detection, hal.h |
| `Boards/README.md` | Guide to adding a new board |
| `Boards/<board>/App/` | Robot applications: tasks, robot configuration and commands |
| `Boards/<board>/BSP/` | Hardware layer for CAN, SPI, timers, UART, DWT and indicators |
| `Boards/<board>/Core/` | CubeMX output: HAL and FreeRTOS setup, startup code, linker script |
| [`scripts/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/master/scripts) | Includes the preset generator |
| [`CONTRIBUTING.md`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/master/CONTRIBUTING.md) | Team collaboration workflow |

## Good to know

- Code in `Common/` may not contain chip-specific handles or HAL headers. Everything tied to a chip stays in that board's folder, which is what allows reuse across F4 and H7.
- Device data is not exposed as globals. A board-level owner holds it privately, and upper layers read it only through publish/subscribe.
- Peripheral wiring and offline detection are declared through linker sections instead of handwritten initialization code.
- Tasks run on FreeRTOS with interrupts; the DWT cycle counter provides high-resolution timing.
- Each preset sets two things: `ACTIVE_BOARD`, chosen indirectly through `toolchainFile`, and `ACTIVE_APP`, which matches a folder name under that board's `App/`.
- The README says a new board can be added without editing the top-level build script. For another robot, add an app folder under the board and regenerate the presets.
- The README gives no flashing or debugging steps, and does not list motors, IMU, wiring, CAN IDs or tuning values. It also reports no test results, match use or known problems.
- No license is stated, so ask the team about terms before reusing the code.
- The library index mentions older single-board versions for the H723 (Damiao MC02) and the C board, but the README does not link to them.

## Known problems and fixes

- **Serial receive loses or delays packets when a frame arrives in two parts** The receive code returns early if Size != slot->expected_size, so a frame arriving as 7 bytes and then 5 is dropped. The reporter asks for a buffer that joins partial frames, plus half-frame and offline timeouts. Reported on several boards; no fix in the thread, issue still open. ([issue 22](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/issues/22))
- **error: implicit declaration of function 'CDC_Receive_FS' when using USB virtual serial in an App** The CDC receive function was internal to its own file, so Robot_Cmd.c in F407 8_dart_rack could not call it. The issue is closed without a stated fix, but issue 22 lists a recent change that lets CDC reception be registered in the robot config file like a normal serial port. ([issue 21](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/issues/21))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
