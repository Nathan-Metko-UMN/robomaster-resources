# C Language Environment Setup Guide, HFUT RoboMaster vision training materials (January 2026)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: learning/embedded-courses -->
<!-- about: Beginner guide to setting up C with Dev C++, VS Code or CLion, with gcc basics, sample VS Code config files and fixes for common errors. -->

A 19-page beginner handout on installing a C compiler and editor, from a repository of RoboMaster vision training materials labeled HFUT. Dated 2026-01-04. It is general C setup with no robot-specific content, and it links to the official VS Code, CLion, GCC, Clang and MSVC documentation.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/C%E8%AF%AD%E8%A8%80%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA%E6%8C%87%E5%8D%97.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 19 pages · HFUT (Hefei University of Technology) RoboMaster vision group · 2026

## Key points

- Suggested tool path: start in Dev C++, move to VS Code and command-line compiling, then use CLion for large projects. The guide admits Dev C++ has few features and has gone a long time without updates.
- For Dev C++ it recommends the Embarcadero version with MinGW bundled, installed to a path without Chinese characters. F11 compiles and runs.
- VS Code needs a separate compiler. On Windows the options are MinGW-w64 (direct download or MSYS2 pacman) or MSVC Build Tools; with MinGW, its bin folder must be on PATH. Linux and macOS install commands are included.
- It gives full sample tasks.json, launch.json and c_cpp_properties.json files for gcc and gdb. They are Windows-specific: .exe output, backslash paths and a compiler at C:\MinGW\bin, so edit them for other setups.
- CLion is described as paid but free for students with a school email. Its toolchain can be MinGW, Cygwin, WSL or Visual Studio, and a minimal C11 CMakeLists.txt is shown.
- Troubleshooting covers four beginner errors: gcc not found (check PATH, restart the terminal), garbled Chinese text (UTF-8, chcp 65001), missing headers (-I) and undefined references (-l, for example -lm).

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Comparison of Dev C++, VS Code and CLion |
| 4-5 | Compile stages with gcc commands |
| 6-8 | GCC, Clang, MSVC and MinGW-w64; common gcc flags |
| 9 | Dev C++ setup |
| 10-11 | VS Code: compiler install by OS, extensions |
| 12-14 | VS Code JSON config files and shortcuts |
| 15-17 | CLion toolchain, CMake project, shortcuts |
| 17 | Recommended books and websites |
| 18-19 | Common errors, tool comparison, learning path |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
