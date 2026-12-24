# rmdev-dev: C++20 embedded library workspace with PC mock tests, ShiJi DREAMER (CQUT)

<!-- source: https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev -->
<!-- section: embedded/frameworks -->
<!-- about: Workspace for the rmdev RoboMaster control library and emdevif hardware interface layer, with GoogleTest mock tests that run on a PC without a board. -->

Development and test workspace for two embedded control libraries from Chongqing University of Technology: rmdev (RoboMaster control algorithms and drivers) and emdevif (hardware interface layer, with an STM32 extension). It is not robot firmware or a product template, and names no specific robot.

[Repository](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev) · C++ · Shiji DREAMER (Chongqing University of Technology) · license: MIT · last change 2026-09-07

## What you need

- PC with Windows, Linux or macOS; no board or embedded toolchain for the mock tests
- CMake with preset support (version not stated)
- Ninja (presets use the Ninja Multi-Config generator)
- C++ compiler with C++20 support, including modules for the two Modules presets (compiler and version not stated)
- GoogleTest (how it is obtained is not stated)
- PowerShell, only for the helper scripts
- clang-format, only for the formatting script

## Build and run

1. Clone: `git clone https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev.git`. No submodule step is needed.
2. List the presets: `cmake --list-presets`
3. Configure one of four: `cmake --preset MockTestModulesExceptions` (or `MockTestModulesNoexceptions`, `MockTestHeadersExceptions`, `MockTestHeadersNoexceptions`)
4. Build: `cmake --build build/mock/MockTestModulesExceptions --config Debug` (Release also works)
5. Run the tests: `ctest --test-dir build/mock/MockTestModulesExceptions -C Debug`
6. Or build and test all presets in Release with `./scripts/Run-MockTests.ps1`
7. To run selected presets: `./scripts/Run-MockTests.ps1 -TestSuit "ME", "MNE" -GeneratorConfig Debug`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/blob/main/README.md) | Workspace overview, preset table, test commands |
| [`rmdev/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/tree/main/rmdev) | RoboMaster control algorithm and driver library; start with its README.md |
| `emdevif_collection/emdevif/` | General embedded hardware interface library, with its own README.md |
| `emdevif_collection/emdevif_stm32_peripheral/` | STM32 peripheral extension for emdevif, with its own README.md |
| [`tests/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/tree/main/tests) | GoogleTest unit tests that run on a PC |
| [`CMakePresets.json`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/blob/main/CMakePresets.json) | CMake presets, including the four mock test configurations |
| `docs/coding-style.md` | Naming, formatting, Doxygen and engineering rules for both libraries |
| [`CONTRIBUTING.md`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/blob/main/CONTRIBUTING.md) | Development, release and commit rules |
| [`AGENTS.md`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/blob/main/AGENTS.md) | Change and verification rules for AI coding agents |
| [`scripts/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/tree/main/scripts) | PowerShell scripts for running tests and formatting code |
| [`cmake/`](https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/rmdev-dev/tree/main/cmake) | CMake helper scripts |

## Good to know

- The only verification path implemented here is mock unit testing (`TEST_PLATFORM=mock`). The README describes no on-board test, flashing step or firmware target.
- The README does not list which algorithms, motors, sensors or STM32 chips are supported. Check the README.md inside each library before deciding to adopt it.
- The four presets cover C++20 modules on or off (`EMDEVIF_USE_CPP_MODULES`) combined with exceptions on or off (`TEST_ENABLE_EXCEPTIONS`). The Headers presets turn modules off.
- The libraries can be used without this workspace. The README gives `https://github.com/CQUT-RoboMaster-ShiJi-DREAMER-ECU-Team/emdevif.git` as a separate clone for emdevif.
- The three library folders are included by git subtree. Development happens in this repository, and the separate library repositories are release mirrors that accept issues but not pull requests.
- Compiler names, minimum tool versions and test results are not given in the README.
- The workspace license is MIT. Check each library folder for its own license terms, which the README does not mention.
- Created 2025-07-28, last changed 2026-09-07, 0 stars. No competition season or robot use is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
