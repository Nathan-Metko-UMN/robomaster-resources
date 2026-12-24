# HKU HerKules infantry firmware with code walkthrough (2024 season)

<!-- source: https://github.com/adam0wanna0top/engineering -->
<!-- section: embedded/robot-code -->
<!-- about: HKU HerKules 2024 STM32 infantry firmware in C, with a Chinese walkthrough of the GM6020 gimbal task, power-on centering and CAN wiring. -->

STM32 firmware in C for an infantry robot from HerKules, The University of Hong Kong. It has three core tasks: gimbal, chassis and shooter. The README explains only the gimbal task and the wiring, and the TODO file still lists untuned PIDs and a CAN ID clash.

[Repository](https://github.com/adam0wanna0top/engineering) · C · HerKules (The University of Hong Kong) · 2024 · license: not stated · last change 2024-04-26

## What you need

- STM32 main controller called the "C board" in the README, with onboard BMI088 IMU
- 2 GM6020 gimbal motors (yaw and pitch)
- Chassis and shooter motors on CAN (models not given in the README)
- Slip ring carrying CAN1 between gimbal and chassis
- Remote control for operator input (model not given)
- Keil MDK-ARM
- FreeRTOS-style task API (the code calls `vTaskDelay`)

## Build and run

1. Wire CAN1 through the slip ring to the chassis motors and the gimbal yaw motor. Wire CAN2 to the gimbal pitch motor and all shooter motors. The C board sits on the gimbal near the projectile magazine.
2. Open the Keil project in `MDK-ARM/`. `Robot.ioc` holds the pin and peripheral configuration.
3. In `Gimbal_Task.h`, check the motor IDs and CAN port defined for the two gimbal motors.
4. Point the barrel level and straight ahead, then read both gimbal encoder values in Keil debug mode.
5. Write those values into `YAW_MOTOR_INIT_POS` and `PITCH_MOTOR_INIT_POS` in `Gimbal_Task.h`, so the gimbal centers itself at power-on.
6. Tune the speed, angle and auto-aim loop PID values defined at the top of `Gimbal_Task.c`. `MAX_OUT` caps each loop's output (motor current for the speed loop). `MAX_IOUT` caps the integral part.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/adam0wanna0top/engineering/blob/master/README.md) | Chinese walkthrough of the gimbal task, plus IMU axis notes and CAN wiring |
| [`TODO & DONE.txt`](https://github.com/adam0wanna0top/engineering/blob/master/TODO%20%26%20DONE.txt) | Open and finished work, including untuned PIDs and a CAN ID clash |
| [`Robot/`](https://github.com/adam0wanna0top/engineering/tree/master/Robot) | Robot-specific folder; probably the application code, but its contents are not listed |
| [`Src/`](https://github.com/adam0wanna0top/engineering/tree/master/Src) | Source folder of the STM32 project |
| [`Inc/`](https://github.com/adam0wanna0top/engineering/tree/master/Inc) | Header folder of the STM32 project |
| [`MDK-ARM/`](https://github.com/adam0wanna0top/engineering/tree/master/MDK-ARM) | Keil project folder |
| [`Robot.ioc`](https://github.com/adam0wanna0top/engineering/blob/master/Robot.ioc) | STM32CubeMX configuration file |
| [`Gantry_task_copy_save.c`](https://github.com/adam0wanna0top/engineering/blob/master/Gantry_task_copy_save.c) | Saved copy of a gantry task, with a matching `.h` file; not explained in the README |
| Cascade PID tuning note (.doc and .zip, Chinese file names) | Note on tuning cascade PID loops |

## Good to know

- The README names the chassis and shooter tasks as core but does not explain them. Expect to read the C code for both.
- The TODO file lists untuned PIDs and a CAN ID clash. Check motor IDs on each bus before powering the motors.
- The power-on centering values are specific to each robot. They must be measured again for every robot.
- Gimbal startup order: motor data init, move to the center position until the error is small enough, wait 200 ticks, then loop over data update, control and CAN send.
- The gimbal loop ends with `vTaskDelay(1)`, described as 1 ms. The README stresses keeping it, because sending too often can stop motor feedback messages from being received.
- In `gimbal_m6020[2]`, index 0 is yaw and index 1 is pitch. `INS` marks IMU data, `ENC` marks encoder data, and the suffix `_set` marks a PID target.
- Gyro axes on the C board: `gyro[0]` is perpendicular to the board, `gyro[1]` is along the short side, `gyro[2]` is along the long side.
- The README has no build or flash instructions, tool versions, or test results. The yaw/pitch mode and auto-aim error variables are still marked TODO there.
- No license is stated. The repository was created on 2024-04-24 and last changed on 2024-04-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
