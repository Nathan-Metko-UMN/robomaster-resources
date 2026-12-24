# IRobot embedded recruit training and entry-test tasks (Xidian University, 2025 season)

<!-- source: https://github.com/XDU-IRobot/welcome -->
<!-- section: team-admin/training -->
<!-- about: Embedded recruit course from IRobot (Xidian University, 2025 season): seven tasks and a midterm, from C and PCB work to swerve infantry control. -->

Recruiting and training documents of the embedded control group of team IRobot. Seven numbered tasks (0 to 6) and a midterm lead from C and Git to whole-robot control of a swerve infantry. It is course material, not robot firmware to deploy.

[Repository](https://github.com/XDU-IRobot/welcome) · C · IRobot (Xidian University) · 2025 · license: CC BY 4.0 (student submissions excluded) · last change 2024-11-22

## What you need

- STM32 board and toolchain for the class examples (exact model not given in the README)
- PCB design software for task 1 (tool not named in the README)
- Soldering equipment for task 2
- 2-axis gimbal hardware for the midterm
- C++ and CMake for task 3
- A swerve infantry robot with CAN bus motors for tasks 4 to 6

## Build and run

1. Start with `tasks/0.prerequisites/README.md` (C basics and Git).
2. Use the reference documents and per-class STM32 examples in `course/`; the README also links a video on setting up the STM32 development environment.
3. Do task 1 (simple PCB), task 2 (soldering) and task 3 (C++/CMake). The README allows tasks to be done in any order.
4. Complete the midterm, a 2-axis self-stabilizing gimbal: `tasks/midterm.gimbal/README.md`.
5. On a swerve infantry, do task 4 (CAN motors and PID), task 5 (gimbal attitude estimation and PID) and task 6 (whole-robot control).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/welcome/blob/main/README.md) | Overview, task list with deadlines, video links, optional advanced topics |
| [`course/`](https://github.com/XDU-IRobot/welcome/tree/main/course) | Reference documents and example code for each in-person STM32 class |
| `tasks/0.prerequisites/README.md` | Task 0: C basics and Git |
| `tasks/1.pcb/README.md` | Task 1: simple PCB drawing |
| `tasks/2.solder/README.md` | Task 2: soldering |
| `tasks/midterm.gimbal/README.md` | Midterm: 2-axis self-stabilizing gimbal |
| `tasks/3.cpp-buildsystem/README.md` | Task 3: C++ and CMake |
| `tasks/4.chassis/README.md` | Task 4: chassis control, CAN bus motor driving, PID |
| `tasks/5.gimbal/README.md` | Task 5: gimbal control, attitude estimation, PID |
| `tasks/6.vehicle/README.md` | Task 6: whole-robot control |
| [`submissions/`](https://github.com/XDU-IRobot/welcome/tree/main/submissions) | Homework handed in by recruits; not covered by the repository license |

## Good to know

- This note is based on the main README and the top-level file list only. The individual task documents and example code were not reviewed.
- The main README gives no build or flash steps, STM32 model or parts list. Check the task folders and `course/` for them.
- Tasks 4 to 6 need a physical swerve infantry, so a team without one must adapt them to its own chassis.
- Schedule used by the team: PCB task by October 1, midterm before midterm exams, all tasks by November 20. Autumn 2024 group recruiting is closed.
- License is CC BY 4.0, so reuse requires attribution. Everything in `submissions/` is excluded from that license.
- The authors invite other teams to use the document for their own recruiting and ask for issues and pull requests.
- The README is in Chinese. Two class videos are linked on Bilibili: STM32 environment setup and DC-DC module PCB design. A 2023 training video series is linked too.
- The README also lists optional advanced topics, including embedded Linux, reinforcement learning with Isaac Sim, ROS 2 control frameworks and power electronics. It lists topics only, without lessons.
- Last change was 2024-11-22, so the content reflects the 2025 season intake.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
