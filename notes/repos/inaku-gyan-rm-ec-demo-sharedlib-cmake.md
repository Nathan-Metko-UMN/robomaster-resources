# RM-EC-Demo-SharedLib: header-only C++20 embedded library demo with CMake (2026)

<!-- source: https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake -->
<!-- section: embedded/frameworks -->
<!-- about: Archived demo of a header-only C++20 library shared between robot firmware projects, with PC unit tests, an ARM compile check and automated releases. -->

Demo of a shared embedded control library (namespace `ecx::`) that several robot firmware projects can include. It shows the build, PC unit tests, ARM compile check and release automation. It is not tied to one robot, the team is not named, and the repository is archived.

[Repository](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake) · C++ · 2026 · license: BSD-3-Clause · last change 2026-10-02

## What you need

- CMake 3.25 or newer
- Ninja (fixed as the generator in the presets)
- Host compiler with C++20: g++ 11 or newer, or clang++ 14 or newer
- `arm-none-eabi-gcc` 11 or newer for the cross-compile check
- GoogleTest, downloaded by CMake FetchContent on the first build
- Optional editor setup: VS Code with the clangd extension, clangd 17 or newer
- Default cross target: Cortex-M4 with hardware floating point (STM32F4 class)

## Build and run

1. For VS Code, install the extensions listed in `.vscode/extensions.json`, then run `cp .vscode/settings.example.json .vscode/settings.json`.
2. Configure the debug test build: `cmake --preset test-dev`. This also writes the `compile_commands.json` that clangd needs for the test code.
3. Build it: `cmake --build --preset test-dev`. The first build needs internet access to fetch GoogleTest.
4. Run the unit tests on the PC: `ctest --preset test-dev`.
5. Repeat the configure, build and test steps in order with `test-opt` to test under `-O3 -DNDEBUG`.
6. Check the ARM build: `cmake --preset build-armgcc && cmake --build --preset build-armgcc`. It produces `libecx_arm_check.a`; no tests run on this preset.
7. To publish, run the Release workflow in GitHub Actions from `main` with a tag such as `v1.2.3` or `v1.2.3-beta.1`.
8. To use the library in firmware, add the `release` branch as a git submodule and put it on the include path.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake/blob/main/README.md) | Setup, presets, test and release instructions (Chinese) |
| [`src/`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake/tree/main/src) | Library headers, grouped in category subfolders |
| [`tests/`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake/tree/main/tests) | GoogleTest unit tests; each subfolder has its own CMakeLists.txt |
| [`CMakePresets.json`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake/blob/main/CMakePresets.json) | The three presets: test-dev, test-opt, build-armgcc |
| [`CMakeLists.txt`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake/blob/main/CMakeLists.txt) | Top-level build that defines the `ecx` INTERFACE library |
| `cmake/arm-none-eabi.cmake` | Cross toolchain file, set to Cortex-M4 with hardware floating point |
| `.github/workflows/release.yml` | Manually triggered workflow that rewrites the release branch |
| [`LICENSE`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--CMake/blob/main/LICENSE) | BSD-3-Clause license text |

## Good to know

- The README does not list the modules or functions in the library. It only mentions algorithm and protocol code (`algo+proto`), so open `src/` to see what is there.
- The ARM preset only proves that the headers compile, using `-fno-exceptions -fno-rtti` and nano.specs. There is no firmware image, flashing step or on-robot result in the README.
- For another chip such as an STM32F7 (Cortex-M7), copy the toolchain file, change `-mcpu`, `-mfpu` and `-mfloat-abi`, then add a preset that inherits `armgcc-base` and overrides `toolchainFile`.
- New headers placed in a category folder under `src/` are picked up without editing the top-level CMake file. New test files must be added to the `CMakeLists.txt` in their test subfolder.
- The `release` branch holds only the contents of `src/`, moved to the branch root, plus the license. Tests, CMake files and presets are left out.
- Never commit to `release` by hand: each release clears and rewrites the branch, so manual changes are lost.
- Each release puts `<release_tag>` on the `release` branch and `development/<release_tag>` on the matching source commit. Alpha and beta versions are marked as prereleases on GitHub.
- The README says the `release` branch can be used with `add_subdirectory`, but also that the root CMake project is not shipped there. Check for a CMake file on that branch first; the include path is the safer route.
- BSD-3-Clause license. The repository is archived, with its last change listed as 2026-10-02, so do not expect fixes.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
