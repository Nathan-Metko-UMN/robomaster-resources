# RM UI Generator: CMake tool that turns .rmui files into referee UI code

<!-- source: https://github.com/bismarckkk/RM_UI_Generator -->
<!-- section: embedded/referee-ui -->
<!-- about: CMake tool that generates static or dynamic RoboMaster operator UI code from .rmui designer files at build time, with prebuilt generators for 64-bit Windows and Linux. -->

A code generator by GitHub user bismarckkk that adds an `addUI` command to a CMake project. It converts `.rmui` files from the UI designer into operator UI code during the build, so nobody has to export and copy code by hand. It is not tied to one robot type.

[Repository](https://github.com/bismarckkk/RM_UI_Generator) · C++ · license: not stated · last change 2026-02-17 · **[Code tour](../code-tours/bismarckkk-rm-ui-generator.md)**

## What you need

- Firmware project built with CMake newer than 3.10
- 64-bit Windows or Linux host for the prebuilt generator
- C++20 compiler on any other host, to build the generator from source
- Stable GitHub connection for the automatic download method
- A `.rmui` file from the UI designer

## Build and run

1. Place the integration code before the cross-compile toolchain setup. If the toolchain is passed on the command line, first set `HOST_C_COMPILER` and `HOST_CXX_COMPILER` to your host compiler paths.
2. Set `ui_output_dir` before the include. Code is written to `${ui_output_dir}/${target}`; for a root folder named `ui`, use `${CMAKE_CURRENT_SOURCE_DIR}` and name the target `ui`.
3. Get `addUI.cmake` from the latest GitHub release, either with CMake `file(DOWNLOAD ...)` as shown in the README or by saving a chosen version in your project, then `include` it.
4. Add a UI target: `addUI(<target> <type> <ui_file> [<frame> ...])`. Type is `dynamic` or `static`; with no frame given, the frame named `default` is used.
5. Link it: `target_link_libraries(<your_target> <ui_target>)`. This also adds `ui_output_dir` to the include path.
6. Include the result with `#include "<target>/ui.h"`.
7. Adapt the `SEND_MESSAGE` macro in `ui_interface.h` to your microcontroller, editing only inside the `// User Code` blocks.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/bismarckkk/RM_UI_Generator/blob/main/README.md) | Integration, `addUI` usage and common questions, in Chinese |
| [`test/`](https://github.com/bismarckkk/RM_UI_Generator/tree/main/test) | Complete example project with static and dynamic UI, written for Windows x64 in C++ |
| [`addUITemplate.cmake`](https://github.com/bismarckkk/RM_UI_Generator/blob/main/addUITemplate.cmake) | CMake template, by its name the source of the released `addUI.cmake` |
| [`CMakeLists.txt`](https://github.com/bismarckkk/RM_UI_Generator/blob/main/CMakeLists.txt) | Build file for the generator itself |
| [`main.cpp`](https://github.com/bismarckkk/RM_UI_Generator/blob/main/main.cpp) | Generator source, likely the entry point |
| [`generators/`](https://github.com/bismarckkk/RM_UI_Generator/tree/main/generators) | By its name, the code generation sources |
| [`template/`](https://github.com/bismarckkk/RM_UI_Generator/tree/main/template) | By its name, templates for the generated code |
| [`objects/`](https://github.com/bismarckkk/RM_UI_Generator/tree/main/objects) | By its name, UI object definitions |

## Good to know

- Regeneration keeps only the `// User Code` blocks in `ui_types.h` and `ui_interface.h`. Edits elsewhere can be lost, and changing the marker comments can give unpredictable results.
- The download method fetches the latest generator on the first run, then stays on that version. To choose the version yourself, save `addUI.cmake` from a specific release.
- Offline use: save `addUI.cmake` in the project and put the generator executable in the CMake build directory as `rm_ui_generator` (`.exe` on Windows).
- If the prebuilt generator does not run on your machine, set `ui_compile_generator` to `TRUE` before the include. It uses a working executable in the build directory if there is one, otherwise downloads and compiles the source.
- The generator cannot be built automatically without a network. Build it by hand and move the executable into the build directory. The README gives no manual build commands.
- The example in `test/` uses C++ only for convenience; the README says the UI API is the same in C.
- How to use the generated code is not explained here. The README links two guides on the RoboMaster forum: dynamic (https://bbs.robomaster.com/article/580951) and static (https://bbs.robomaster.com/article/558118).
- No license is stated, and the README does not say which referee system protocol version or season the generated code supports. Check both before use.

## Known problems and fixes

- **"Failed to parse object ... [json.exception.out_of_range.403] key 'number' not found" with a float object** The UI designer saves the key as "float" but the generator looked for "number". The owner fixed it in commit b6649fa; update to v1.1.3. ([issue 1](https://github.com/bismarckkk/RM_UI_Generator/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
