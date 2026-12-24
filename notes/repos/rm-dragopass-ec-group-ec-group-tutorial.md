# DragoPass EC-Group Tutorial: starter study path for embedded control recruits (2025)

<!-- source: https://github.com/RM-DragoPass-EC-Group/EC-Group-Tutorial -->
<!-- section: embedded/tutorials -->
<!-- about: DragoPass study path for new embedded control members: C lesson PDFs, a robot overview, a sample test, and links on UART/CAN, motor control, PID and mecanum kinematics. -->

A reading list and short course by the DragoPass embedded control group for new members, not robot code. It covers basic C, robot hardware, UART and CAN, motor control, PID and mecanum kinematics. The C lessons and robot overview are in the repository; the later topics are only short introductions with outside links.

[Repository](https://github.com/RM-DragoPass-EC-Group/EC-Group-Tutorial) · DragoPass (The Chinese University of Hong Kong, Shenzhen) · 2025 · license: not stated · last change 2025-06-22

## Build and run

1. Work through the four PDFs in `Getting Start with C Language/` in order: branches and loops; variables, types and operators; arrays, functions, structs and enums; pointers.
2. Read the `README.md` inside `RM-EC 1 , ,  Introduction of RoboMaster Robots/` for the overview of RoboMaster robot modules.
3. Watch the Bilibili video linked in the main `README.md` on how UART and CAN work. The link opens part 7 of a series.
4. Read the linked cnblogs article on RM motor control: CAN frame format, motor protocol, and send/receive logic.
5. Read the linked cnblogs article on the PID algorithm and its code implementation.
6. Read the linked robotsfan.com article on forward and inverse mecanum wheel kinematics, then implement both.
7. Download `test template.docx` and use it as a practice written test.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-DragoPass-EC-Group/EC-Group-Tutorial/blob/main/README.md) | The full study path: an introduction to each topic and all outside links |
| [`Getting Start with C Language/`](https://github.com/RM-DragoPass-EC-Group/EC-Group-Tutorial/tree/main/Getting%20Start%20with%20C%20Language) | Four numbered PDF lessons on basic C, from branches and loops to pointers |
| [`RM-EC 1 —— Introduction of RoboMaster Robots/`](https://github.com/RM-DragoPass-EC-Group/EC-Group-Tutorial/tree/main/RM-EC%201%20%E2%80%94%E2%80%94%20Introduction%20of%20RoboMaster%20Robots) | README describing the main robot modules and the hardware that matters to embedded control members |
| [`test template.docx`](https://github.com/RM-DragoPass-EC-Group/EC-Group-Tutorial/blob/main/test%20template.docx) | Sample written test for embedded control applicants |

## Good to know

- The main README is in Chinese, and it describes no firmware, example project, wiring or build steps. It teaches background knowledge only.
- Topics 2 to 5 (communication, CAN motor control, PID, mecanum kinematics) depend on outside pages on Bilibili, cnblogs and robotsfan.com, so they can break if those pages move.
- Recruits are expected to know enough C to write simple programs and read code. The rest is meant to be learned on real hardware after joining.
- STM32 is the assumed microcontroller family, but the main README names no specific board, motor model or toolchain version.
- Mecanum is the only chassis type with its own kinematics section. Omni wheel, swerve and wheel-legged chassis are not listed as topics.
- Optional links cover a full C tutorial, RS232/RS485/TTL, and other STM32 protocols with code. They are outside the written test.
- The sample test shows question types only, not the final scoring weights or difficulty.
- The repository was created and last changed on 2025-06-22 and is now archived, so no updates should be expected.
- No license is stated. Ask the team before translating or redistributing the PDFs or the test.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
