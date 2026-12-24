# C++ Development on Linux with VSCode and CMake, V1.0 (MA vision group training repo)

<!-- source: https://github.com/pym96/MA_training -->
<!-- section: learning/vision-courses -->
<!-- about: Beginner handout on C++ development in Linux: shell commands, GCC flags, GDB, VSCode shortcuts and CMake, from the MA vision group's training repository. -->

A 30-page beginner course handout on writing C++ under Linux, dated April 2024 and kept in the MA vision group's training repository. The author is not stated. It is general programming material on Ubuntu 18.04, with no robot code or RoboMaster rules.

[Chinese PDF](https://raw.githubusercontent.com/pym96/MA_training/main/%E5%9F%BA%E4%BA%8EVSCode%E5%92%8CCMake%E5%AE%9E%E7%8E%B0C%2B%2B%E5%BC%80%E5%8F%91%20-%20Linux%E7%AF%87V1.0.pdf) · [Repo](https://github.com/pym96/MA_training) · 30 pages · MA vision group (school not stated)

## Key points

- The course assumes no Linux experience and targets people who have only written C++ on Windows. Its seven lessons go from shell commands and tool setup through GCC, GDB, VSCode and CMake to a small final project.
- Setup needs two installs on Ubuntu: "sudo apt install build-essential gdb" and "sudo apt install cmake". Running each tool with --version confirms it worked.
- The GCC lesson runs the four build stages separately: preprocess (-E), compile to assembly (-S), assemble (-c), then link. It also explains -g, -O0 to -O3, -I, -L, -l, -Wall, -std and -D for debug macros.
- A small Swap class example is built three ways: directly, as a static library (ar rs), and as a shared library (-fPIC -shared). The shared version is started with LD_LIBRARY_PATH=src because the library is not in a system folder.
- The GDB lesson is a command list covering breakpoints, stepping, backtrace, watch and memory view, plus a short summing program to practise on. Programs must be compiled with -g first, and Enter repeats the last command.
- Three VSCode extensions are treated as required: C/C++, CMake and CMake Tools. About two pages of keyboard shortcuts follow.
- The CMake lesson links commands to g++ flags: include_directories is -I, link_directories is -L, target_link_libraries is -l. It recommends building in a separate build folder so generated files stay out of the source tree.
- Do not copy the multi-folder CMake samples as they are. One uses variables that are never set; the other creates swap_library but later calls it swap_lib and swap_liby, so it will not build without fixing the names.
- The final project models a soldier who owns a gun that can be loaded and fired, as two classes. The extracted text has only the requirements and step headings, with no source code or VSCode JSON settings.
- Our comment, not the handout's: the samples set a minimum CMake version of 2.8.3 or 3.0, and CMake 4 rejects anything below 3.5. Raise that number on a newer system, and prefer per-target commands to folder-wide include and link commands.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Audience and course outline |
| 2-8 | Linux folders and basic shell commands |
| 8-9 | Text editors: Vim, gedit, nano |
| 9-10 | Installing GCC, GDB and CMake |
| 10-12 | GCC build stages and g++ flags |
| 13-15 | Practice: direct build, static and shared libraries |
| 15-17 | GDB commands and practice program |
| 17-21 | VSCode layout, extensions and shortcuts |
| 21-24 | Why CMake is used (partly in English) |
| 24-27 | CMake syntax, commands and variables |
| 27-28 | In-source and out-of-source builds |
| 28-29 | Sample CMakeLists.txt files (contain errors) |
| 29-30 | Final project: soldier and gun classes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
