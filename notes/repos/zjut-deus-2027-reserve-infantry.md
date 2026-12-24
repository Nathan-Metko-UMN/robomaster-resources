# Deus 2027 reserve infantry firmware: mecanum chassis and shooter on STM32H723

<!-- source: https://github.com/ZJUT-Deus/2027_Reserve_Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: STM32H723 FreeRTOS firmware by Deus for an infantry mecanum chassis and shooter, with spin mode, anti-jam and I6X remote control, but no gimbal control yet. -->

Embedded control firmware for an infantry robot by team DeusEXE (Zhejiang University of Technology). It runs a four-wheel mecanum chassis and a friction-wheel shooter from an I6X remote. Gimbal control is only planned, so it is not a complete robot program.

[Repository](https://github.com/ZJUT-Deus/2027_Reserve_Infantry) · C · DeusEXE (Zhejiang University of Technology) · 2027 · license: not stated · last change 2026-06-13

## What you need

- STM32H723VGTx main controller (Cortex-M7, 550 MHz)
- 4x DM3519 wheel motors, MIT protocol on FDCAN1
- 2x C615 ESCs for the friction wheels, PWM on TIM1 CH1 and CH3
- 1x C610 ESC for the feeder wheel, current control on FDCAN2
- Chassis with mecanum wheels, 0.076 m radius in the current settings
- I6X remote with SBUS receiver on UART5
- Keil MDK-ARM with ARM Compiler 5; VS Code is used as the editor
- FreeRTOS through CMSIS-RTOS v2, and the STM32H7 HAL library

## Build and run

1. Open `MDK-ARM/Chassis.uvprojx` in Keil MDK. The README gives this path relative to the firmware project folder.
2. Check that the Keil project includes every `.cpp` file under `User/`.
3. Set the wheel radius, center distance and speed limits for your chassis. The current values were copied from an earlier infantry.
4. Build with F7, then flash with F8.
5. Set the chassis mode with SW_C: up is spin, middle is free driving, down is zero force. CH3 drives forward and back, CH2 drives left and right.
6. Push SW_A up to start the friction wheels, then also push SW_B up for continuous fire. SW_C down or a lost remote signal forces the shooter to stop.
7. Before pushing changes to the repository, run `kill.bat` to remove build files and work on a new branch.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZJUT-Deus/2027_Reserve_Infantry/blob/main/README.md) | Hardware list, code layers, remote mapping, chassis parameters and a guide for adding a gimbal module |
| [`README_I6X.md`](https://github.com/ZJUT-Deus/2027_Reserve_Infantry/blob/main/README_I6X.md) | Use of the I6X remote and documentation of its code |
| [`CODING_STYLE.md`](https://github.com/ZJUT-Deus/2027_Reserve_Infantry/blob/main/CODING_STYLE.md) | Doxygen comment format and code style rules |
| [`Chassis+Shoot/`](https://github.com/ZJUT-Deus/2027_Reserve_Infantry/tree/main/Chassis%2BShoot) | Chassis and shooter firmware that the README describes |
| [`2026_Embedding_Infantry/`](https://github.com/ZJUT-Deus/2027_Reserve_Infantry/tree/main/2026_Embedding_Infantry) | Second top-level folder; the README does not explain it |
| [`Img/`](https://github.com/ZJUT-Deus/2027_Reserve_Infantry/tree/main/Img) | Folder named for images; the README does not explain it |

## Good to know

- There is no gimbal control or vision input yet. The README explains where to add `Gimbal.h`, `Gimbal.cpp` and `gimbal_task.cpp`, following the same structure as the chassis and shooter.
- Chassis values are provisional: 0.076 m wheel radius, 0.185 m center distance, limits of 2.0 m/s forward, 1.5 m/s sideways and 14.0 rad/s rotation. Spin mode turns at 5.0 rad/s.
- Each module runs the same loop: read feedback, set targets, solve PID, send output. The listed control period is 2 ms. Remote handling calls modules only through C functions.
- The anti-jam routine has four states: idle, reverse, recovery and locked. It detects a stalled feeder wheel, reverses it, then retries or locks.
- The friction wheels run open loop over PWM with a filtered soft start, so the C615 ESCs give no speed feedback to the controller.
- The README does not mention referee system data, power limit, barrel heat control or a supercapacitor. Check the code before planning to use it in a match.
- The README reports no test results, and gives no wiring diagram, motor ID list or PID tuning steps.
- No license is stated, so reuse terms are unclear. Ask the team before reusing the code.
- The README directory tree calls the project root `Chasis/`, but the repository folder is `Chassis+Shoot/`. The module folder is spelled `Moudle` in the paths.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
