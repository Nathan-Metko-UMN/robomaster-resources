# Code tour: RM UI Generator: turns .rmui designer files into C code for the operator UI

<!-- source: https://github.com/bismarckkk/RM_UI_Generator -->
<!-- section: embedded/referee-ui -->
<!-- about: CMake script and C++20 generator that turn .rmui designer files into static or dynamic C code for drawing the operator UI through the referee system. -->

A C++20 command-line tool plus a CMake script that turn a version 2 `.rmui` file into a C library which draws the operator UI through the referee system. The generator runs on the build PC; the generated C runs on the robot's main controller. Single-frame use looks complete; multi-frame dynamic mode does not.

[Repository](https://github.com/bismarckkk/RM_UI_Generator) · license: not stated · commit `5cedd11` of 2026-02-17 · [README notes](../repos/bismarckkk-rm-ui-generator.md)

## How it runs

1. Release: `.github/workflows/release.yaml` runs on a `v*.*.*` tag. It builds Windows and Linux x64 programs and a WASM version, then fills links and SHA1 values into `addUITemplate.cmake` to publish `addUI.cmake`.
2. Configure: `addUITemplate.cmake` checks `CMAKE_SYSTEM_NAME` and the processor. Windows or Linux x64 gets the prebuilt program by `download_file` and a `--test` run; anything else builds from source with `ExternalProject_Add`.
3. Target: `add_ui(TARGET MODE FILE [frames])` in `addUITemplate.cmake` adds a custom command that runs the generator when the `.rmui` file changes, and a static library made from the generated files.
4. Parse: `main.cpp` reads the JSON, requires `version` 2, keeps the requested frames, checks names and duplicates, and builds objects with `from_json` in `objects/objects.cpp`. A lone `default` frame is renamed `g`.
5. Render, dynamic: `generators/dynamic.cpp` splits text from other figures and fills the inja templates in `template/dynamic/`. Output is `ui.h` and `ui_<frame>.c/.h` with `ui_init_<frame>` and `ui_update_<frame>`.
6. Render, static: `generators/static.cpp` sorts objects by group, cuts figures into packets of 1, 2, 5 or 7, and fills `template/static/`. Each group gets `ui_init_`, `ui_update_` and `ui_remove_` functions.
7. Support files: `writeFile` in `utils/utils.cpp` writes `ui_types.h`, `ui_interface.h` and `ui_interface.c`, keeping the old text between `// User Code Begin` and `// User Code End`.
8. On the robot, dynamic: `ui_update_<frame>` finds changed objects by `memcmp` with a saved copy; the first call after init resends all. `ui_scan_and_send` in `lib/dynamic/ui_interface.c` packs changed figures; each text goes alone.
9. On the robot, static: `ui_update_<frame>_<group>` from `template/static/ui_frame_c.hpp` resends every figure and text in the group on each call, changed or not.
10. Send: the `ui_proc_*_frame` functions in `ui_interface.c` fill SOF `0xA5`, command `0x0301`, the sub ID, sender, receiver, CRC8 and CRC16. `SEND_MESSAGE` in `ui_interface.h` then outputs the bytes.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/README.md) | Chinese guide: CMake integration, generating, linking, common problems |
| [`test/dynamic/main.cpp`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/test/dynamic/main.cpp) | Shortest usage example, dynamic: `ui_init_g`, `ui_set`, `ui_update_g`, `ui_delete_layer`, over a PC serial port |
| [`test/static/main.cpp`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/test/static/main.cpp) | Same demo with the static API: init and remove calls for three groups, repeated updates of the `Ungroup` group only |
| [`test/dynamic/dynamic_ui/`](https://github.com/bismarckkk/RM_UI_Generator/tree/5cedd113a8ca7bd767565b496d796c0e3fecad9a/test/dynamic/dynamic_ui) | Example of edited User Code blocks: `SEND_MESSAGE` set to a serial write and `MANUAL_DIRTY` turned on |
| [`addUITemplate.cmake`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/addUITemplate.cmake) | Source of the released `addUI.cmake`: generator download or build, and the `add_ui` function |
| [`main.cpp`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/main.cpp) | Command-line entry: options `-s`, `-i`, `-o`, `-t`, frame list, input checks |
| [`objects/`](https://github.com/bismarckkk/RM_UI_Generator/tree/5cedd113a8ca7bd767565b496d796c0e3fecad9a/objects) | One class per figure type; `to_init_code` writes the C lines that set its fields. `enum.hpp` holds type and color numbers |
| [`generators/`](https://github.com/bismarckkk/RM_UI_Generator/tree/5cedd113a8ca7bd767565b496d796c0e3fecad9a/generators) | `dynamic.cpp` and `static.cpp`: arrange objects into template data. The `...W` versions return JSON for the web build |
| [`template/dynamic/`](https://github.com/bismarckkk/RM_UI_Generator/tree/5cedd113a8ca7bd767565b496d796c0e3fecad9a/template/dynamic) | inja templates for the dynamic `ui.h`, `ui_<frame>.h` and `ui_<frame>.c` |
| [`template/static/`](https://github.com/bismarckkk/RM_UI_Generator/tree/5cedd113a8ca7bd767565b496d796c0e3fecad9a/template/static) | inja templates for the static edition, one packet struct per split |
| [`lib/dynamic/`](https://github.com/bismarckkk/RM_UI_Generator/tree/5cedd113a8ca7bd767565b496d796c0e3fecad9a/lib/dynamic) | C support code copied to the output: bit-field types, CRC tables, packet functions, `ui_scan_and_send`, layer delete |
| [`lib/static/`](https://github.com/bismarckkk/RM_UI_Generator/tree/5cedd113a8ca7bd767565b496d796c0e3fecad9a/lib/static) | Same support code for the static edition, without change detection or layer delete |
| [`utils/utils.cpp`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/utils/utils.cpp) | `writeFile` with User Code preservation, and `isValidCIdentifier` |
| [`designer.cpp`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/designer.cpp) | Emscripten entry `generate(project, static_mode)` for use from JavaScript |
| [`.github/workflows/release.yaml`](https://github.com/bismarckkk/RM_UI_Generator/blob/5cedd113a8ca7bd767565b496d796c0e3fecad9a/.github/workflows/release.yaml) | Release build for Windows, Linux and WASM, and creation of `addUI.cmake` |

## To run it on your robot

- Sending: in the generated `ui_interface.h`, inside the User Code block, point `SEND_MESSAGE(message, length)` at your referee UART. The default only prints hex with `printf`.
- Send rate: neither edition has a delay, queue or rate limit, and one update can send several packets back to back. Add pacing in your `SEND_MESSAGE` function or in the task that calls the update.
- Robot ID: set `ui_self_id` before calling init. It defaults to 1 in `ui_interface.c`, and the receiver ID is always `ui_self_id + 256`.
- Compiler: `ui_types.h` accepts only compilers that define `__GNUC__` or `__CC_ARM`. For others, define `MESSAGE_PACKED` in its User Code block.
- Cross-compiling: include `addUI.cmake` before the toolchain is set. If the toolchain comes from the command line, set `HOST_C_COMPILER` and `HOST_CXX_COMPILER` to PC compilers first.
- Dynamic mode: `ui_set` compiles only with `MANUAL_DIRTY` defined in the User Code block of `ui_types.h`, where it is commented out by default. Without it, write fields directly and call the update function.
- Lost packets: raise an object's `_max_send_count` (default 1, dynamic only) so each change is sent on several update calls. Init still sends each object once.
- UI file path: pass an absolute path to `add_ui`. The README says relative paths start at the current CMake file, but the command runs in `CMAKE_SOURCE_DIR`, so one used from a subfolder is not found.

## Worth reusing

- `lib/dynamic/ui_interface.c` with its two headers: plain C packing and sending of UI figures. Needs only the C library and your `SEND_MESSAGE`. Fix the array overrun listed under watch first.
- `lib/dynamic/ui_types.h`: packed bit-field structs for line, rectangle, circle, ellipse, arc, number, text and delete packets. Needs GCC or Arm Compiler.
- `calc_crc8` and `calc_crc16` with their tables in `ui_interface.c`: usable for other referee system packets, no dependencies.
- `splitUserCodeSections` and `writeFile` in `utils/utils.cpp`: keep hand edits when code is regenerated. Need C++17 or later.
- `download_file` in `addUITemplate.cmake`: CMake download with SHA1 check and reuse of an existing file. No dependencies.

## Watch out

- The README calls the command `addUI`, but `addUITemplate.cmake` defines `add_ui`. Use `add_ui`.
- Setting `ui_output_dir` before the include, as the README says, has no effect: the script tests `ui_generator_bin` by mistake and resets `ui_output_dir` to `<build>/generated`. Set it after the include.
- Dynamic mode works only for the frame `g` (a lone `default`). `SCAN_AND_SEND` in `template/dynamic/ui_frame_c.hpp` hard-codes `ui_g_` names, and figure IDs restart at 0 in every frame.
- `ui_scan_and_send` in `lib/dynamic/ui_interface.c` loops to `pack_size + 1`, so every figure packet clears bits just past the end of its frame struct. Change the limit to `pack_size`.
- On an unsupported host, a generator placed by hand is tested through the still-empty `ui_generator_bin`, so configure stops with an error. On Linux x64 the script never marks the download executable; if its test fails, `chmod +x` it and rerun.
- `main.cpp` skips objects that fail to parse and frames it cannot find, yet still reports success. An unknown object type gives a null pointer that is used without a check.
- Text is copied by `strcpy` into a 30-byte field with no length check, and quotes or backslashes are not escaped (`objects/text.hpp`). Keep text to 29 bytes.
- No license file is in the tree. `CMakeLists.txt`, `test/CMakeLists.txt`, `lib/lib.hpp.in` and `test/ui.rmui` were not in the source read for this tour. Global names such as `seq` and `calc_crc16` may clash with yours.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
