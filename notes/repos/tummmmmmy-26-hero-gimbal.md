# 26_Hero_Gimbal: STM32H723 gimbal board firmware for a RoboMaster 2026 hero

<!-- source: https://github.com/Tummmmmmy/26_Hero_Gimbal -->
<!-- section: embedded/robot-code -->
<!-- about: STM32H723 FreeRTOS firmware for a 2026 hero gimbal board: sliding mode and PID control, six-wheel shooter and vision link; all rights reserved. -->

Embedded control firmware for the gimbal board of a 2026 hero robot, by GitHub user Tummmmmmy (team not named). It runs the yaw and pitch axes, a two-stage six-wheel shooter, the vision link and commands to a separate chassis board. The author says it was used in competition.

[Repository](https://github.com/Tummmmmmy/26_Hero_Gimbal) · C · 2026 · license: All rights reserved · last change 2026-11-17 · **[Code tour](../code-tours/tummmmmmy-26-hero-gimbal.md)**

## What you need

- Main controller: STM32H723VGT6 (Cortex-M7, 480 MHz)
- Yaw: LK MF9025 brushless motor, torque control over CAN
- Pitch: DJI GM6020, current control over CAN
- Feeder wheel: Damiao DM-J4340-2EC joint motor
- Friction wheels: 6 x DJI M3508
- Video link camera aiming: RDS3115 servo, PWM on TIM2_CH3
- IMU: BMI088 over SPI
- Operator input: DR16 or VT03 receiver; onboard computer for vision over USB CDC
- Software: Keil MDK with ARM Compiler 6, STM32Cube HAL, FreeRTOS (CMSIS-RTOS v2), arm_math

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/main/README.md) | Hardware table, control flow, mode list and safety features (Chinese) |
| `docs/architecture.md` | Software layers, task model and module responsibilities |
| `docs/hardware-topology.png` | Wiring diagram: device models, CAN ports and communication links |
| [`Modules/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/main/Modules) | Current application code: robot modes, gimbal, shooter, chassis commands, CAN receive and transmit, vision link, video bridge |
| [`Task/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/main/Task) | FreeRTOS tasks for IMU, control, CAN, vision, video link and monitoring |
| [`Algorithm/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/main/Algorithm) | PID, sliding mode control, attitude estimation, filters and ramp functions |
| [`BSP/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/main/BSP) | Low-level interfaces: FDCAN, DR16, VT03, DWT timer and debug protocol |
| [`Devices/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/main/Devices) | Drivers for BMI088, motors, WS2812 LEDs and servo |
| [`Core/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/main/Core) | HAL initialization, main.c and FreeRTOS configuration |
| [`MDK-ARM/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/main/MDK-ARM) | Keil MDK project folder |
| [`h723_cloud.ioc`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/main/h723_cloud.ioc) | STM32CubeMX configuration for pins, clocks and peripherals |
| [`LICENSE`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/main/LICENSE) | All-rights-reserved terms; read before using any code |

## Good to know

- License: all rights reserved. The README says the repository is for display only and forbids copying, modifying or redistributing it without permission. Third-party parts keep their own licenses.
- The README gives no build, flash or tuning steps, and covers wiring only through a linked topology diagram. The toolchain is Keil MDK with ARM Compiler 6, but no Keil or library versions are stated.
- This is only the gimbal half. It sends speed, follow, climb and supercapacitor commands over CAN to a second STM32H723 board, whose firmware is in the separate repository Tummmmmmy/26_Hero_Chassis.
- Control runs in a loop of about 1 ms. IMU modes use sliding mode control; encoder modes use cascaded position and speed PID. CAN interrupts only queue frames, and a task decodes them.
- Author-reported results: muzzle speed varied by under 0.08 m/s (max minus min) at 16.5 m/s; a 22 m lob shot demo; at the 2026 national finals, a top-12 finish with 6.5 hits and 1759 critical damage per round, both ranked first.
- Long video link messages once blocked auto-aim traffic. The fix was UART DMA plus task scheduling changes. DMA buffers are 32-byte aligned, with D-Cache cleaned before sending and invalidated before parsing.
- Safety behavior: starts in OFF, blocks motor output until the IMU is ready, disables on remote loss, flags motors offline on feedback timeout, limits pitch in software, and detects and clears feeder jams.
- Vision data uses USB CDC with CRC16: target angles come in and IMU attitude goes out. The vision algorithm was the work of teammates and is not listed as part of this repository.
- For another robot, expect to change motor protocols, CAN mapping, pitch limits, friction wheel speeds and all control gains. The README does not say where these values are set.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
