# RM2022-Standard1: infantry firmware for the DJI C board, team GKD, season 2022

<!-- source: https://github.com/guo625/rm2026-standard1-master -->
<!-- section: embedded/robot-code -->
<!-- about: GKD's 2022 infantry firmware for the DJI C board, based on DJI's official code, with auto-aim over CAN, spinning mode and CAN friction wheels. -->

Embedded control firmware for an infantry robot by team GKD, built by modifying DJI's official infantry code. It runs the chassis, gimbal, shooter and auto-aim control under FreeRTOS. The change log covers January 12 to March 29; supercapacitor support and custom operator UI are still listed as planned.

[Repository](https://github.com/guo625/rm2026-standard1-master) · C · GKD (University of Chinese Academy of Sciences) · 2022 · license: not stated · last change 2026-08-17

## What you need

- DJI C board (STM32F407IGHx)
- 4 M3508 chassis motors on CAN1
- 2 GM6020 gimbal motors on CAN2 (yaw and pitch)
- 1 M2006 feeder wheel motor on CAN2
- 2 M3508 friction wheel motors on CAN2
- Remote control receiver on USART3; referee system on USART6 (board label UART1)
- Onboard computer sending auto-aim data over CAN2 (the README calls it only "NX")
- STM32CubeMX 6.4.0 and STM32CubeF4 Firmware Package V1.26.0
- FreeRTOS; Keil project folder (`MDK-ARM/`), Keil version not stated

## Build and run

1. Set the conditional-compilation macro in `struct_typedef.h` to match your robot. The code covers two GKD infantry builds, and a file in the top-level folder repeats this reminder.
2. Open the Keil project in `MDK-ARM/` to build. The README gives no build or flash steps, so this is inferred from the folder layout.
3. Open `standard_robot.ioc` in STM32CubeMX 6.4.0 to inspect or change pins and peripherals.
4. Connect an external battery to the C board before testing auto-aim CAN communication. The author found it was required but had not confirmed why.
5. Select the mode with the right switch: up is spinning, middle is normal driving, down is auto-aim.
6. Turn the friction wheels on before expecting auto-aim to fire; vision fire commands are ignored otherwise.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/guo625/rm2026-standard1-master/blob/main/README.md) | Chinese change log, task walkthroughs, control modes and key bindings |
| [`application/`](https://github.com/guo625/rm2026-standard1-master/tree/main/application) | Likely home of the robot tasks named in the README, such as `gimbal_task.c`, `INS_task.c` and the chassis and shooter code |
| [`bsp/`](https://github.com/guo625/rm2026-standard1-master/tree/main/bsp) | Likely home of board drivers such as `bsp_buzzer.c` and `bsp_usart.c` |
| [`components/`](https://github.com/guo625/rm2026-standard1-master/tree/main/components) | Support code; contents not described in the README |
| [`MDK-ARM/`](https://github.com/guo625/rm2026-standard1-master/tree/main/MDK-ARM) | Keil project folder |
| [`standard_robot.ioc`](https://github.com/guo625/rm2026-standard1-master/blob/main/standard_robot.ioc) | STM32CubeMX pin and peripheral configuration |
| [`Src/`](https://github.com/guo625/rm2026-standard1-master/tree/main/Src) | Source folder of the CubeMX project |
| [`Inc/`](https://github.com/guo625/rm2026-standard1-master/tree/main/Inc) | Header folder of the CubeMX project |
| [`Drivers/`](https://github.com/guo625/rm2026-standard1-master/tree/main/Drivers) | Driver folder of the CubeMX project |
| [`Middlewares/`](https://github.com/guo625/rm2026-standard1-master/tree/main/Middlewares) | Middleware folder of the CubeMX project |

## Good to know

- Auto-aim data acts like left-stick input: the NX sends stick-style values that become gimbal angle increments. The operator keeps right-stick control of translation. Since March 20 this control runs in `gimbal_motor_cv_control()`, called from `gimbal_control_loop()`.
- For auto-aim control, the author tried raw values, positional PID and incremental PID, and chose single-loop incremental PID (January 18 entry). It still needed tuning and probably a speed loop. A Kalman filter and a receive timeout check were also added.
- The microswitch that detected a loaded projectile is bypassed. A shot counts as done after the feeder wheel turns for `TRIGGER_LONG_TIME`, so the number of projectiles fired is not exact.
- The README warns never to combine `CHASSIS_INFANTRY_FOLLOW_GIMBAL_YAW` with `GIMBAL_RELATIVE_ANGLE`. A March 23 change also made that chassis follow mode move slowly.
- Spinning allows translation, starts and stops gradually, and ends only after a full turn. Chassis-to-gimbal angle limits were removed, so check that your yaw wiring or slip ring allows continuous rotation.
- The buzzer, USB task, OLED task and voltage detection task were disabled. A virtual oscilloscope for tuning was added over USART1 and later over USB.
- Keyboard and mouse override the remote for translation, while both work together for aiming. Q toggles single and continuous fire. SHIFT (supercapacitor) and CTRL (spinning) are only reserved.
- The peripheral list also mentions PWM control of the friction wheels, but the March 7 log adds `CAN_cmd_fric()`. Check the code for which path is active before wiring.
- No license is stated. The GitHub repository was created on 2026-08-17 although the code is from season 2022. No measured performance results are given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
