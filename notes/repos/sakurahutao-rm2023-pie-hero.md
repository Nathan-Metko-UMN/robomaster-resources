# RM2023-PIE-Hero: swerve hero firmware for three control boards (PIE, 2023)

<!-- source: https://github.com/SakuraHutao/RM2023-PIE-Hero -->
<!-- section: embedded/robot-code -->
<!-- about: PIE's older 2023 swerve hero firmware in C: three board projects covering gimbal, shooter, supercapacitor, chassis, referee UI and video link input. -->

Embedded C code for team PIE's 2023 hero robot, built on its 2022 hero. Three separate projects run on three main controllers: gimbal and shooter, supercapacitor plus half of the swerve chassis, and the other half. The README title marks it as old.

[Repository](https://github.com/SakuraHutao/RM2023-PIE-Hero) · C · PIE (Capital Normal University) · 2023 · license: not stated · last change 2025-03-25

## What you need

- Three main controllers, one per project (board model not stated)
- Chassis with 8 motors: 4 steering and 4 drive (models not stated)
- Gyroscope read over I2C with DMA and interrupts
- DR16 receiver on UART3 for remote control
- Video link module on UART6 for keyboard and mouse input
- Supercapacitor with a controllable charge and discharge mode
- Referee system serial connection to the supercapacitor board
- CAN link from the gimbal board to the chassis boards
- OLED display on the supercapacitor board (the README calls its task less important)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SakuraHutao/RM2023-PIE-Hero/blob/main/README.md) | Chinese overview of the three projects and their main tasks |
| [`Gimbal/`](https://github.com/SakuraHutao/RM2023-PIE-Hero/tree/main/Gimbal) | Gimbal board project: INS_Task (gyroscope), gimbal_task (gimbal and shooter), chassis_task (operator input to chassis speed targets) |
| [`Super_Capacitor/`](https://github.com/SakuraHutao/RM2023-PIE-Hero/tree/main/Super_Capacitor) | Supercapacitor board project: Super_capacitor_Task, referee_usart_task (referee data and operator UI), chassis_task (4 of the 8 chassis motors), Oled_Task (display), MyHeart_task (fault detection) |
| [`Expand/`](https://github.com/SakuraHutao/RM2023-PIE-Hero/tree/main/Expand) | Expansion board project: chassis_task for the other 4 chassis motors |
| [`kill.bat`](https://github.com/SakuraHutao/RM2023-PIE-Hero/blob/main/kill.bat) | Windows batch file; the README does not explain it |

## Good to know

- The README gives no build, flash or wiring steps, and names no toolchain, board model or motor model. Expect to work these out from the project files.
- INS_Task has the highest priority and runs every 1 ms to turn raw gyroscope data into Euler angles. gimbal_task also runs every 1 ms at a lower priority. The gimbal board's chassis_task has a low priority.
- The gimbal board sends target speeds vx, vy and wz to the chassis, with mode and UI data. Each chassis board drives 2 steering and 2 drive motors. The README is inconsistent on which board has the front four, so check the code.
- There are two input paths. Remote control fills the structs rc_ctrl and rckey from the DR16 on UART3, including keyboard and mouse from a connected PC. The video link version removes both structs and takes only keyboard and mouse data on UART6.
- The supercapacitor has three modes: off, charge only, and charge while discharging. It normally stays in the third mode when enabled and switches to the others according to its charge level.
- referee_usart_task receives referee data, sends needed data to the gimbal and expansion boards, and draws the operator UI. The README warns that send timing must follow the official referee serial protocol.
- The gimbal project still contains unused tasks, including onboard computer and Bluetooth communication, so do not assume auto-aim works.
- No license is stated, so reuse terms are unclear. Ask the authors before copying code.
- The README gives no test results or tuning values. The repository was created and last changed on 2025-03-25, and no newer version is linked.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
