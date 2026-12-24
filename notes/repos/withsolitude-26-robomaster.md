# 26_robomaster: two-board hero and infantry firmware, team not stated, 2026 season

<!-- source: https://github.com/withSolitude/26_robomaster -->
<!-- section: embedded/robot-code -->
<!-- about: C firmware for a 2026 hero (separate chassis and gimbal boards) and an infantry, with Damiao gimbal control, leg and track drives and jam clearing; no build steps. -->

C firmware for a hero and an infantry robot, uploaded by one departing team member as reference code. The hero has separate chassis and gimbal board projects. It covers chassis, gimbal, shooter, referee data and board-to-board communication; some features are unfinished.

[Repository](https://github.com/withSolitude/26_robomaster) · C · 2026 · license: not stated · last change 2026-05-16 · **[Code tour](../code-tours/withsolitude-26-robomaster.md)**

## What you need

- Two controller boards on the hero, one for chassis and one for gimbal (models not stated)
- Damiao motors with MIT mode control for the gimbal; also advised for the leg joints
- Damiao IMU (model not stated); onboard IMU code is also mentioned
- VT13 video link
- Referee system connected to the chassis board
- VOFA for live plots during tuning

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/withSolitude/26_robomaster/blob/main/README.md) | Chinese overview: architecture, control design, known gaps, two tuning plots and season photos |
| [`hero/`](https://github.com/withSolitude/26_robomaster/tree/main/hero) | Main code to read. Holds two projects: `chassis` for the lower board and `gimbal` for the upper board |
| [`infantry/`](https://github.com/withSolitude/26_robomaster/tree/main/infantry) | Infantry code ported from the hero, with parts changed and removed. Useful for Damiao leg joint motor control |
| `User_File/1_Middleware` | In both hero projects: peripheral drivers (CAN, UART, SPI, TIM, ADC, USB) and algorithms (PID, ramp, filters, RLS, queue, FSM); timestamp tools are used in the gimbal project |
| `User_File/2_Device` | Device layer: motors, IMU, remote control, referee system, VOFA, auto-aim |
| `User_File/3_Robot` | Subsystems: chassis, gimbal, shooter, communication between the two boards |
| `User_File/4_Interaction` | Whole-robot layer: `Class_Robot` ties together state machines and control logic |
| `User_File/5_Task` | Startup and scheduling: `Task_Init`, `Task_Loop`, peripheral callbacks, timers |

## Good to know

- No build, flash, wiring or configuration steps are given, and the README does not name the microcontroller, IDE or toolchain. Check the project files in each folder first.
- On the hero, the chassis board mainly receives referee system data and forwards it to the gimbal board, which controls the whole robot.
- The chassis combines force feedforward with wheel speed loops to resist disturbances. Slope compensation is a known gap; the author suggests adding a chassis IMU to measure the angle and correct for it.
- Power limiting follows an open-source HKUST design and uses RLS to fit motor model terms k1 and k2. For lack of a suitable power meter, this fitting was never used on the robot; only power prediction and direct limiting remain.
- The gimbal uses an IMU position outer loop and a motor speed inner loop, with gravity compensation and angular rate feedforward, through Damiao MIT mode.
- Leg joint and track drives are included. For the joints, the author recommends MIT mode or Damiao's one-to-four mode, as in the infantry code, over position-speed mode. Automatic step climbing is only a suggestion.
- A state machine detects feeder wheel jams and reverses the motor to protect the motor and structure. The author says the shooter logic still needs work.
- Based on an open-source embedded control framework from USTC, with motor and other low-level drivers changed to suit the school's hardware; expect to do the same. The README also credits Xiangtan University work for the onboard IMU.
- No license is stated. Most tuning data was not saved: only yaw response and feeder motor plots are shown, with no numeric results in the text.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
