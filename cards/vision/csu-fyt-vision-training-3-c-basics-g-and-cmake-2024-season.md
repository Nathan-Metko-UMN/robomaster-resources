# CSU FYT vision training 3: C++ basics, g++ and CMake (2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: vision/tutorials -->
<!-- about: Beginner C++ slides for vision recruits from Central South University's FYT team: g++, CMake, clangd setup, references and classes. -->

Slides from the third vision group training session of team FYT, Central South University, dated December 2023 for the 2024 season. They take new members from a first C++ program to CMake projects and basic classes. General C++ only; no RoboMaster vision code.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD4-C%2B%2B%E5%9F%BA%E7%A1%80.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 21 pages · FYT, Central South University · 2024

## Key points

- Build steps come first: compile one file with g++, then several files with an include folder, then link an outside library (fmt, installed through apt, built as C++17). This shows new members why a build tool is needed.
- The CMake example is a short commented CMakeLists.txt (minimum version 3.15) that finds fmt, builds one executable from two source files, and sets the include folder and linked library. Comments match lines to the equivalent g++ flags.
- Project layout taught: src for source files, include for headers, build for intermediate files and the final executable.
- Editor setup: VS Code with the clangd plugin and the official C/C++ plugin disabled. Turning on CMAKE_EXPORT_COMPILE_COMMANDS makes CMake write compile_commands.json, which clangd reads for hints and completion.
- Most relevant tip for vision code: pass large objects by reference to avoid slow copies. The example is an armor detection function taking a const cv::Mat reference. Our note: copying a cv::Mat by value normally shares the pixel data, so the slides overstate the cost for images.
- Language topics covered: namespaces (with advice against 'using namespace'), references compared with pointers, classes, the this pointer, static members, inheritance and operator overloading. Classes are taught through a small turn-based game.
- Check commands before reusing them. The step-by-step build on page 4 omits the -o flag before the output names in its first two commands; the one-line build there is fine. Page 8 joins mkdir and cd with a single &, which should be && in a Linux shell.
- The homework is LeetCode 2069, Walking Robot Simulation II, a small class-design exercise.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Hello World and the g++ build stages |
| 5-6 | Multiple source files and linking the fmt library |
| 7-8 | CMakeLists.txt example and project folder layout |
| 9 | clangd and VS Code setup |
| 11-12 | Namespaces |
| 13-15 | References and passing large objects |
| 16-18 | Classes and objects |
| 19 | Inheritance |
| 20 | Operator overloading |
| 21 | Practice problem |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
