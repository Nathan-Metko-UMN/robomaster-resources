# RM-2024: two-board C++ robot firmware on FreeRTOS for the RMUC 2024 wild card competition

<!-- source: https://github.com/BBBig-z/RM-2024 -->
<!-- section: embedded/robot-code -->
<!-- about: Two-board STM32 C++ firmware (A board and chassis C board) for an RMUC 2024 wild card robot, with 1 kHz PID in a timer interrupt and FreeRTOS tasks for logic. -->

STM32 firmware for one RoboMaster robot, split into an A board project and a chassis C board project that exchange data over a board-to-board link. The README names neither the team nor the robot type. It was written for the RMUC 2024 wild card competition; completeness is not stated.

[Repository](https://github.com/BBBig-z/RM-2024) · C · 2024 · license: not stated · last change 2026-07-07

## What you need

- Two STM32 controllers: an A board and a C board (chassis), per the folder names
- Keil for building and debugging (version not stated)
- STM32CubeMX-generated base code
- FreeRTOS (version not stated)
- CAN-connected motors (models not stated)
- Remote control (model not stated)
- VSCode for editing, optionally with the Keil Assistant plugin

## Build and run

1. Open `Board_A_CPP-main/` and `Chassis_C_CPP-main/` as separate projects; each board has its own firmware.
2. Set your editor to GB2312 encoding before opening source files, or the Chinese comments will be garbled.
3. Optional: install the Keil Assistant plugin in VSCode; it generates `c_cpp_properties.json` for code completion.
4. Set the maximum motor count in `config.hpp` and review the objects created in `variables.cpp`.
5. Compile and debug each project in Keil. The README gives no detailed build or flashing steps.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/BBBig-z/RM-2024/blob/main/README.md) | Chinese notes on priorities, folder layout and key files |
| [`Board_A_CPP-main/`](https://github.com/BBBig-z/RM-2024/tree/main/Board_A_CPP-main) | Firmware project for the A board |
| [`Chassis_C_CPP-main/`](https://github.com/BBBig-z/RM-2024/tree/main/Chassis_C_CPP-main) | Firmware project for the chassis C board |
| User/ (inside the project) | All hand-written code, kept apart from STM32CubeMX output |
| User/Task/ (inside the project) | All FreeRTOS task functions, which hold the robot logic |
| UI folder (exact path not given) | Operator client UI drawing code, split into refreshable and fixed elements |
| `call_back.cpp` | Serial idle and CAN receive interrupts, plus the timer interrupt that runs PID |
| `variables.cpp` | Creates all objects used in the project |
| `config.hpp` | Maximum motor count setting |

## Good to know

- All PID loops run at 1 kHz in the TIM7 interrupt, through `MainCallBack` in `call_back.cpp` (also spelled `MainCallback` in the README), which is called from `main.c`. The README's reason is that controllers need a steady period.
- The README contradicts itself on TIM7 priority: one section says 1, with CAN receive at 0 so motor data stays fresh; another says TIM7 is at 0. Check the code.
- FreeRTOS is used only for tasks. Queues and other RTOS resources are not used.
- `ChassisTask` and `CommunicationTask` have the highest task priority to keep the robot responsive. `CommunicationTask` sends remote control data to the chassis board over the board-to-board link.
- The README warns that, by default, interrupts more urgent than priority 5 are outside FreeRTOS control and must not call its functions.
- Code tags: `@developing` marks unfinished work, `@warning` a warning, `@note` a remark. Search for `@developing` to find gaps. File header comments were added after the competition.
- Naming follows Google's C++ style as a reference, so names should hint at what the code does.
- Missing from the README: robot type, motor models, wiring, CAN IDs, PID gains, tool versions, and test or match results. Expect to work these out from the code.
- No license is stated, so ask the author about reuse terms. The repository was created and last changed on 2026-07-07 and has 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
