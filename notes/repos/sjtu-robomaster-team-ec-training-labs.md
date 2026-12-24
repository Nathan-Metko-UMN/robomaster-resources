# EC Training Labs: embedded control homework with auto-grader, SJTU Jiaolong

<!-- source: https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs -->
<!-- section: team-admin/training -->
<!-- about: Day 0 homework for new embedded control members at SJTU: a Git track and a C++ track with task sheets, tests and a Python self-check tool. -->

Homework repository for new embedded control members of the Jiaolong team at Shanghai Jiao Tong University. It has a Git track and a C++ track, each with its own small C++ project, plus a Python self-check tool. Only day 0, the introductory lesson, is posted. It is training material, not robot firmware.

[Repository](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs) · Python · Jiaoloong (Shanghai Jiao Tong University) · license: not stated · last change 2026-09-15

## What you need

- Python, for the grading tool (version not stated)
- Git and a GitHub account that can hold a public fork
- CMake: both exercise projects have a `CMakeLists.txt`
- CLion and Keil, both covered in day 0 setup notes
- clang-format, used in the formatting exercise
- STM32F407 is the target of the included Keil project; the README does not say whether a board is needed

## Build and run

1. Fork the repository to your own GitHub account and keep the fork public, because the grader fetches submissions with `git clone`.
2. Clone your fork: `git clone git@github.com:<your-username>/EC-Training-Labs.git`
3. Open `day0/README.md` and work down from its section on what to do before starting.
4. Do the Git track in `day0/project/`, following the `hw*` task sheets in `day0/homework/`.
5. Do the C++ track in `day0/cpp/`, following `cpp1` to `cpp4` in the same homework folder.
6. From the repository root, list all checks with `python tools/grade.py --list`.
7. Check one exercise from the root, for example `python tools/grade.py hw3 .` or `python tools/grade.py cpp1 .`

## Where things are

| Path | What is there |
|---|---|
| [`day0/README.md`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/blob/main/day0/README.md) | Day 0 guide: which exercises exist and in what order |
| [`day0/homework/`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/tree/main/day0/homework) | All task sheets: `hw0` to `hw6` for setup and Git, `cpp1` to `cpp4` for C++ |
| [`day0/project/`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/tree/main/day0/project) | Git track project, with arm, clamp, control and motor monitor code |
| [`day0/project/tests/`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/tree/main/day0/project/tests) | Clamp and encoder tests for the Git track |
| [`day0/project/mcu/stm32f407/MDK-ARM/day0.uvprojx`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/blob/main/day0/project/mcu/stm32f407/MDK-ARM/day0.uvprojx) | Keil project file for the STM32F407 |
| [`day0/cpp/`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/tree/main/day0/cpp) | C++ track project, with chassis, math and DJI motor driver code |
| [`day0/cpp/lecture.md`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/blob/main/day0/cpp/lecture.md) | Lecture notes for the C++ track |
| [`day0/cpp/tests/`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/tree/main/day0/cpp/tests) | Tests for CAN, chassis, math and motor code |
| [`day0/notes/`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/tree/main/day0/notes) | Notes on Keil with STM32, CLion setup and clang-format |
| [`tools/grade.py`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/blob/main/tools/grade.py) | Self-check and grading command for both tracks |
| [`tools/courses/`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/tree/main/tools/courses) | Grading rules for each course; a starting point for adding your own exercises |
| [`tools/selftest.py`](https://github.com/SJTU-RoboMaster-Team/EC-Training-Labs/blob/main/tools/selftest.py) | Self-test script in the grader folder |

## Good to know

- The Git track is a chain on one project: build, fix a bug, fix a linker error, format, then commit those same changes in an organized way. Exercises are meant to be done in order.
- The C++ track covers declarations and definitions, functions, enums and pointers, then bit operations. It is a separate project so mistakes in one track do not disturb grading of the other.
- The code contains deliberate faults for students to fix, so do not copy it into robot firmware as a reference.
- The README describes the Git track as HW1 to HW5, but the homework folder also holds `hw0-env.md` (environment) and `hw6-pr.md` (pull request).
- Only `day0/` exists. The README says day 1, day 2 and later will follow; the last recorded change is 2026-09-15.
- The README is in Chinese and no English version is listed. An English-speaking team would probably need to translate the task sheets and lecture notes before using them.
- No license is stated, so ask the team before republishing or adapting the material.
- The main README gives no compile commands or tool versions. Look in `day0/homework/hw1-build.md` and the two project READMEs; their contents were not reviewed for this note.
- When stuck, students are told to read the common errors section of the task sheet, then run `git status`, then ask for help with that output and `git log --oneline --graph -8`.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
