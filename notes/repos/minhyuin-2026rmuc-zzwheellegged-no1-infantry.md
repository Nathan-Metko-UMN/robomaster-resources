# PinyCore: STM32 firmware for a wheel-legged infantry robot, RMUC 2026, team not stated

<!-- source: https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry -->
<!-- section: embedded/balance-control -->
<!-- about: STM32 and FreeRTOS C++ firmware for a 2026 wheel-legged infantry robot: balancing chassis, gimbal, shooter and referee system; power and heat limits are not done. -->

C++ firmware on STM32 and FreeRTOS for the author's first wheel-legged infantry robot of the 2026 season. It covers balance and motion control of the chassis, a two-axis gimbal, the shooter and referee system communication. Most listed features are marked done; power limit and barrel heat control are not.

[Repository](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry) · C++ · 2026 · license: not stated · last change 2026-12-22 · **[Code tour](../code-tours/minhyuin-2026rmuc-zzwheellegged-no1-infantry.md)**

## What you need

- STM32 main controller (exact chip and board not stated in the README)
- CMake 3.24 or newer and Ninja 1.1 or newer
- arm-none-eabi toolchain 10.3.1 or newer; Arm's LLVM toolchain is experimental
- Python 3.2 or newer with kconfiglib
- Suggested: clangd 20.0+, clang-format 20.0+, commitizen, ccache
- Debugging: OpenOCD 0.12.0+, the cortex-debug or CodeLLDB extension for VS Code, Ozone 3.24, SystemView
- Live variables: FreeMASTER or FreeMASTER Lite 3.1.3+ (Lite runs on Linux and needs a Java JRE)
- Internet access to GitHub for the first build

## Build and run

1. Install CMake, Ninja, the Arm toolchain, Python and kconfiglib.
2. Configure from the repository root: `cmake -B build -G Ninja`. The first build downloads third-party libraries from GitHub.
3. To change options, open the Kconfig menu: `cmake --build ./build --target menuconfig`.
4. To use a saved configuration file from the repository root instead: `cmake -B build -G Ninja -DCONFIG_NAME=yourconfig`, replacing `yourconfig` with the file name.
5. Compile: `ninja -C build`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/blob/master/README.md) | Feature checklist, tool versions, build commands and a framework diagram |
| `.docs/profile.md` | Details page linked from the feature checklist |
| `.docs/CONTRIBUTING.md` | Contribution guide |
| [`Src/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/master/Src) | Firmware source; the README points to a lazy-construction helper at Src/Utils/Lazy |
| [`Lib/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/master/Lib) | Libraries, judging by the folder name |
| [`Kconfig`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/blob/master/Kconfig) | Definitions of the build options shown in menuconfig |
| [`CMakeLists.txt`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/blob/master/CMakeLists.txt) | Top-level build script |
| mconfig, sconfig, instestconfig | Probably preset configurations for CONFIG_NAME; the README does not explain them |
| `WheelLeggedMasterDebug.pmpx, WheelLeggedSlaveDebug.pmpx` | Debug projects, probably for FreeMASTER, one named master and one named slave |
| [`test/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/master/test) | Tests, judging by the folder name |
| [`tools/`](https://github.com/Minhyuin/2026RMUC_zzWheelLegged_No1_Infantry/tree/master/tools) | Helper tools; contents not described |

## Good to know

- Chassis, done: balance and braking, roll and leg length control, airborne control, small-displacement self-start, spinning, jumping in place, stable ramp jump, self-righting, gas spring compensation, fault detection, omnidirectional movement, front/rear unification.
- Climbing a step without jumping is marked done; climbing by jumping is not.
- Not done: chassis power control, barrel heat limiting, moving the gimbal clear of the legs with recovery, and offline logging. Add power and heat limits before using it under match rules.
- Gimbal and shooter items marked done: IMU control, improved auto-aim control, single and continuous fire, anti-jam. The operator UI, keyboard and mouse control and a match mode are also marked done.
- Do not call STM32 HAL functions before `main` runs. Objects whose constructors use HAL must not be global; use a global pointer or the helper in `Src/Utils/Lazy` and construct them during initialization.
- The README does not give flashing steps, wiring, motor models, leg geometry, controller type or measured results. Porting to another robot means finding these in the source.
- File names with master and slave suggest firmware for two boards, but the README does not confirm this.
- The README says PinyCore is in early development: used daily by its authors, but bugs and breaking changes to the config file are possible.
- No license is stated, so reuse terms are unclear; ask the author before copying code. Last change listed: 2026-12-22.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
