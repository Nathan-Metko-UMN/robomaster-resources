# simulator_student: C++ class exercise, a terminal RoboMaster match simulator

<!-- source: https://github.com/xiongchengjun217115/simulator_student -->
<!-- section: team-admin/training -->
<!-- about: C++17 class-design homework: write the robot and building classes for a terminal RoboMaster match simulator, with six sample tests. -->

Homework 2 for a RoboMaster algorithm group; team not named. A terminal program reads commands (spawn robots and buildings, fire, advance time) and tracks health, ammo and barrel heat until one base is destroyed. The game loop is supplied; the trainee writes the robot and building classes. It is not robot code.

[Repository](https://github.com/xiongchengjun217115/simulator_student) · C++ · license: not stated · last change 2026-10-12

## What you need

- C++17 compiler
- CMake (minimum version not stated)
- A shell that can run `run_all.sh`

## Build and run

1. Read `docs/rules.md` for the match rules, constants table and command format.
2. Write `robot.*` (`Robot`, `Hero`, `Infantry`) and `building.*` (`Building`, `Outpost`, `Base`) with the exact function signatures listed in `README.md`, because `Game` calls them.
3. Write `CMakeLists.txt`: library `simulator_core` from every `.cpp` except `main.cpp`, `include/` as its PUBLIC include directory, and executable `simulator` from `main.cpp` linked to it, in C++17.
4. Configure with `cmake -S . -B build`.
5. Build with `cmake --build build`; the result should be `build/simulator`.
6. Run all six sample inputs with `./run_all.sh`. It prints PASS or FAIL and lists the lines that differ.
7. Run one case and print its output to the screen with `./run_all.sh 02_win`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xiongchengjun217115/simulator_student/blob/main/README.md) | Assignment text: required classes, function signatures, build targets and test instructions (Chinese) |
| `docs/rules.md` | Match rules, constants table and command format; read this first |
| `docs/extra/1-mode.md` | Optional task 1: mode switching with a state machine |
| `docs/extra/2-repair.md` | Optional task 2: engineer robot and repair |
| `docs/extra/3-respawn.md` | Optional task 3: respawn |
| [`data/`](https://github.com/xiongchengjun217115/simulator_student/tree/main/data) | Six test inputs with expected outputs |
| [`include/`](https://github.com/xiongchengjun217115/simulator_student/tree/main/include) | Header directory, to be exposed as the PUBLIC include path of `simulator_core` |
| [`src/`](https://github.com/xiongchengjun217115/simulator_student/tree/main/src) | C++ source directory |
| [`CMakeLists.txt`](https://github.com/xiongchengjun217115/simulator_student/blob/main/CMakeLists.txt) | Build file the trainee is asked to write; a file with this name is already in the repository |
| [`run_all.sh`](https://github.com/xiongchengjun217115/simulator_student/blob/main/run_all.sh) | Runs the sample inputs and compares results with the expected outputs |

## Good to know

- The README says trainees must write `robot.*`, `building.*` and `CMakeLists.txt`, so expect the project not to build as downloaded. The file list does not show whether `CMakeLists.txt` is a stub or finished.
- Hero and infantry must differ by overriding virtual functions for damage per shot, heat per shot, heat limit and cooling per second. Type checks inside `Robot` are not allowed.
- `Game` decides whether a robot has ammo or would overheat. `Base` must decide for itself whether its outpost still protects it, using an outpost pointer that may be `nullptr`.
- Data members must be private and the destructors of `Robot` and `Building` must be virtual.
- Tests 01 and 02 cover the basic task. Tests 03 to 05 match optional tasks 1 to 3 and fail until those are done. Test 06 needs all three. Grading also uses inputs that are not published.
- Optional tasks are independent of each other and must be done without changing `Game`, `main.cpp` or `extensions.hpp`.
- The assignment bans coding agents such as Codex, Claude Code and OpenCode. Chat-only web AI is allowed, but not for generating the solution from the pasted requirements.
- The README describes simulation of health, ammo and heat only; it mentions no graphics, physics or robot hardware. The numeric constants are in `docs/rules.md`, which was not read for this note.
- No license is stated. The repository was created and last changed on 2026-10-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
