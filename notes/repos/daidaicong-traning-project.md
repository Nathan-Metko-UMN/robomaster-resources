# traning-project: embedded training syllabus for 2023-intake members (2024, team not known)

<!-- source: https://github.com/daidaicong/traning-project -->
<!-- section: team-admin/training -->
<!-- about: One-page Chinese syllabus for new embedded control members: C, STM32, FreeRTOS, PID, Kalman filter and arm kinematics, plus code-rewrite and wiring tasks; no code included. -->

A one-page training plan for new embedded control members of a RoboMaster team that is not named. It lists study topics, two practical tasks, two optional advanced tasks and reference links. It holds no code: the repository is a single Chinese README.

[Repository](https://github.com/daidaicong/traning-project) · 2024 · license: not stated · last change 2024-06-26

## What you need

- RoboMaster Development Board Type C: its embedded software tutorial is the suggested reference for the code task
- VS Code with the Embedded IDE extension (suggested, not required)
- Git and GitHub
- An existing infantry, hero or sentry code base for trainees to rewrite (not included)
- Optional tasks: a 6-axis robot arm with a serial link, or a swerve infantry chassis

## Build and run

1. Study C: variables and scope, number bases, bit operations, structs, unions, enums, typedef, pointers, state machines and code coupling.
2. Study STM32: GPIO, I2C, SPI, CAN, UART, ADC, DMA, external interrupts, timers, PWM and FreeRTOS.
3. Learn the main RTOS tasks of a robot, such as `calibrate_task`, `CAN_receive`, `chassis_remote_control`, `detect_task` and `gimbal_task`.
4. Study control: open and closed loop, feedback, disturbance and error; PID in a C struct; segmented, fuzzy and cascade PID; mecanum wheel kinematics; Kalman filter; forward and inverse arm kinematics.
5. Practical task 1, in groups of 1 or 2: rewrite the code of one infantry, hero or sentry, adding one function at a time without breaking earlier ones. Log each stage, and any control improvements, in a report.
6. Practical task 2: draw a simplified wiring diagram of one robot, with the name of each device and the type of each connection.
7. Optional task A: send a world-coordinate position and pose to a 6-axis arm over serial, and have the end effector move there.
8. Optional task B: control a swerve infantry chassis by remote, with movement in all directions and spinning.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/daidaicong/traning-project/blob/main/README.md) | The whole repository: study topics, tools, practical tasks and reference links, in Chinese |

## Good to know

- The starter code and base project that trainees are meant to receive are not in the repository, and no link to them is given. Another team must supply its own.
- There is no schedule, week plan, grading method or solution, so it works as a topic checklist rather than a full course.
- The section on robot tasks is unfinished: its second item is an empty number.
- The video links (8051 microcontroller, STM32, C, Kalman filter, control theory) all go to Bilibili. The README does not say whether they have English subtitles.
- Books listed include C Primer Plus, C++ Primer Plus, a book on C pointers and a book on robot modeling and control. cplusplus.com is the C reference site.
- It links the RoboMaster 2024 competition document package and warns that the rules change every year, so use the current season's documents.
- No license is stated. The repository was created and last changed on 2024-06-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
