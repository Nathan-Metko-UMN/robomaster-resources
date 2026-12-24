# WheelBotLite: LQR firmware for a small wheel-legged balancing robot (2023)

<!-- source: https://github.com/Q1anWan/WheelBotLite -->
<!-- section: embedded/balance-control -->
<!-- about: STM32H7 and ThreadX firmware for a small five-bar wheel-legged balancing robot, with notes on frames, LQR states, modes and remote mapping. -->

STM32H7 C firmware on ThreadX for a small wheel-legged balancing robot with five-bar legs, published by GitHub user Q1anWan; no team is named. The README covers frames, LQR states, robot modes and remote mapping, but some sections are unfinished and there are no build steps.

[Repository](https://github.com/Q1anWan/WheelBotLite) · C · 2023 · license: not stated · last change 2023-09-06

## What you need

- STM32H7 main controller (exact chip and board not stated in the README)
- ThreadX V6.1.7
- STM32CubeMX ThreadX package V1.1
- DT6 or MC7 remote control (names as written in the README)
- Chassis IMU that supplies the pitch angle
- Leg joint motors and wheel motors (models not stated)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Q1anWan/WheelBotLite/blob/WBLBackPack/README.md) | Coordinate frames, LQR state and input vectors, angle conversions, robot modes, remote control mapping |
| [`DOC/`](https://github.com/Q1anWan/WheelBotLite/tree/WBLBackPack/DOC) | Five files, including draw.io diagrams of the coordinate frames and of the LQR controller (file names in Chinese) |
| Top-level log (.md, Chinese file name) | Log file next to the README; its content was not read for this note |
| [`WBLite/Core/Src/main.c`](https://github.com/Q1anWan/WheelBotLite/blob/WBLBackPack/WBLite/Core/Src/main.c) | Firmware entry point |
| [`WBLite/Core/Src/app_threadx.c`](https://github.com/Q1anWan/WheelBotLite/blob/WBLBackPack/WBLite/Core/Src/app_threadx.c) | ThreadX application setup file |
| [`WBLite/AZURE_RTOS/App/`](https://github.com/Q1anWan/WheelBotLite/tree/WBLBackPack/WBLite/AZURE_RTOS/App) | Azure RTOS (ThreadX) application start and configuration files |
| [`WBLite/Core/Src/`](https://github.com/Q1anWan/WheelBotLite/tree/WBLBackPack/WBLite/Core/Src) | Peripheral setup: FDCAN, SPI, USART, ADC, op-amp, timers, DMA, GPIO |
| [`WBLite/Core/Inc/tx_user.h`](https://github.com/Q1anWan/WheelBotLite/blob/WBLBackPack/WBLite/Core/Inc/tx_user.h) | ThreadX user configuration header |

## Good to know

- The LQR state is pendulum angle to ground, body displacement, chassis tilt to ground, and the rate of each. The two inputs are named T and T_p; the README does not define them.
- The controller follows a Harbin Engineering University design. The author tried to rewrite the state-space equations in this robot's own frame and failed, so measurements are converted before entering the LQR.
- Conversions: phi = -(IMU pitch); theta = theta_FC - phi - pi/2, where theta_FC is the pendulum angle from five-bar forward kinematics.
- Joint calibration: rest the upper arm of each side against its hard stop, set zero there, and apply a compensation angle of 0.34472 rad.
- Frames: chassis and gimbal use front-left-up. The origin is the midpoint between the joint motors, both legs are drawn in right view, and counterclockwise five-bar rotation is positive.
- SW1 selects the mode: top idle (all motors off, power-on state), middle escape, down normal. The Z key forces idle. CH2 turns the robot and CH3 drives it. Status goes STATUS_IDLE, STATUS_START, STATUS_NORMAL; switching keeps error flags.
- Escape mode is for a stuck robot: joint motors and balancing are off, wheels run open loop, and the gimbal and shooter still work. In normal mode the chassis follows the gimbal.
- The README gives no build or flash steps, motor models, masses, link lengths, LQR gains or test results. The section on switching modes breaks off mid-sentence, and the Jump section describes turning an armor plate sideways to dodge.
- No license is stated. The last change was 2023-09-06. The repository lists 2437 files, and most of those visible in the partial listing are vendor CMSIS files; the robot control source files were not visible in it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
