# Transistor (Beihang University) 2025 embedded control recruit test: two weeks of tasks

<!-- source: https://github.com/huanfei-cloud/2025-BeiHang-Robomaster-Electrical-Control-New-Recruit -->
<!-- section: team-admin/recruiting -->
<!-- about: Two-week 2025 recruit test from Beihang's Transistor team, with STM32, CAN, mecanum, FreeRTOS and PID tasks for control and three PCB design tasks for hardware. -->

Entry test used by Beihang University's Transistor team to select new embedded control members in July 2025. Tasks split into a control track (firmware, CAN, kinematics, PID) and a hardware track (PCB design), each with basic and advanced parts. It holds questions and materials, not robot code.

[Repository](https://github.com/huanfei-cloud/2025-BeiHang-Robomaster-Electrical-Control-New-Recruit) · Transistor (Beihang University) · 2025 · license: not stated · last change 2025-07-14

## What you need

- Keil 5 and VS Code
- Git and a GitHub account
- STM32CubeMX with the HAL library
- RoboMaster Development Board Type C for the FreeRTOS tutorial; the CAN task only has to compile for its chip
- STM32H743 test project, supplied as a zip (PID task)
- Altium Designer (hardware track)
- Chips used in the board designs: AMS1117-3.3, STM32F407ZGT6, TPS5430 (the tasks ask for design files, not built boards)
- Datasheets: STM32H750VBT6 (control), STM32F334R8T6 (hardware)

## Build and run

1. Clone the repository with Git and open `README.md`, which contains all task statements for both weeks. Translate it first, since the text is Chinese only.
2. Pick a track: control or hardware. Tasks are labeled by track; the week 1 Git task and the week 2 control theory problem are for both.
3. Week 1 control: Git and Markdown files, a C/C++ student-grades program, STM32H750 pin questions, a UART/I2C/SPI summary, and a CubeMX CAN project that must compile.
4. Week 1 hardware: STM32F334 pin questions, passive and transistor basics, a buck/boost summary, then a 5 V to 3.3 V AMS1117 board within 30 x 30 mm.
5. Week 2 control: mecanum kinematics derivation and code, FreeRTOS questions plus chapter 15 of the Type C board tutorial, an object-oriented PID class, and an inverted pendulum thought problem.
6. Week 2 hardware: a 60 x 60 mm STM32F407ZGT6 minimum system board, then a 24 V to 5 V TPS5430 buck converter with schematic and PCB.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/huanfei-cloud/2025-BeiHang-Robomaster-Electrical-Control-New-Recruit/blob/main/README.md) | All task statements, requirements and submission rules for both weeks |
| [`README.assets/`](https://github.com/huanfei-cloud/2025-BeiHang-Robomaster-Electrical-Control-New-Recruit/tree/main/README.assets) | By its name, the images used in the README, such as schematics and the chassis diagram |
| Week 1 materials folder (Chinese name) | Supporting files for the first week; contents not listed |
| Week 2 materials folder (Chinese name) | Supporting files for the second week; contents not listed |
| Week 1 submission folder (Chinese name, ends in .docs) | Appears to be where recruits pushed their Git submissions; contents not listed |

## Good to know

- No answer key, grading rubric or reference solution is mentioned in the README, so a team reusing the tasks must write its own.
- The CAN task sets 1 Mbps, blocking transmit and interrupt receive. It also asks whether one bus can run 10 motors with 111-bit frames and a 1 ms control period, and how to improve it.
- The mecanum task uses a chassis 450 mm wide and 600 mm long with wheels in an O-rectangle layout. The wheel diameter value is missing from the README text.
- The STM32F407 board spec is detailed: 5 V in on XT30, 3.3 V from an AMS1117, 4-pin GH1.25 SWD port, 8 MHz crystal, 3 mm corner radius, 3.2 mm mounting holes. Autorouting is banned.
- The PID task asks for `PID.hpp` and `PID.cpp` (or `.h` and `.c`) in the Algorithm folder of the supplied STM32H743 project. A figure covers Arm Compiler 6 in Keil for C++14 and later.
- The mecanum code template and the Type C board tutorial are on kdocs.cn, and submission examples are on Beihang's cloud drive. Access from outside China or the university is not confirmed.
- The control theory problem and several diagrams exist only as images, so text translation of the README will miss them.
- Submission rules are specific to Beihang (student ID file names, university cloud drive, team email, July deadlines) and need replacing. The C/C++ task bans AI use.
- No license is stated. Ask the team before republishing the tasks or files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
