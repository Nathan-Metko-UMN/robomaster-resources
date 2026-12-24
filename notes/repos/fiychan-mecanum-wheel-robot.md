# Mecanum-Wheel Robot: Type C board firmware for a mecanum robot (team not stated, 2023)

<!-- source: https://github.com/FIyChan/mecanum-wheel-robot -->
<!-- section: embedded/robot-code -->
<!-- about: RM2023 mecanum robot firmware for the Type C board (STM32F407, FreeRTOS, Keil) with chassis, gimbal, shooter, referee UI, vision link and quaternion EKF. -->

Full embedded control project for a RoboMaster 2023 mecanum wheel robot, restructured from DJI's official Type C board example. It covers chassis, gimbal, shooter, referee system, custom UI and vision link. The README names neither the team nor the robot class.

[Repository](https://github.com/FIyChan/mecanum-wheel-robot) · C · 2023 · license: MIT · last change 2026-11-10

## What you need

- RoboMaster Development Board Type C (STM32F407IGHx, 168 MHz, 1 MB flash, 192 KB RAM)
- M3508 chassis motors with C620 ESCs on CAN
- BMI088 IMU and IST8310 magnetometer (both on the Type C board)
- DT7 remote with DR16 receiver (DBUS)
- Peripherals the code supports: I2C OLED, buzzer, laser, PWM servo, USB CDC
- Keil MDK 5.x with ARM Compiler 5 or 6, plus the `Keil.STM32F4xx_DFP` device pack
- FreeRTOS 10 with CMSIS-RTOS v1, and CMSIS-DSP (bundled)
- STM32CubeMX, only if you change peripheral settings
- ST-Link or J-Link programmer

## Build and run

1. Install Keil MDK 5.x and the `Keil.STM32F4xx_DFP` device pack.
2. Open `MDK-ARM/standard_robot.uvprojx`.
3. Check that the target is `standard_robot` and the device is `STM32F407IG`.
4. Run a full `Rebuild` and confirm 0 errors. The repository ships no compiled files, so the first build must be complete.
5. Before power-on, check motor IDs, CAN wiring and supply polarity. For first tests, lift the chassis off the ground and limit the maximum current.
6. Flash with ST-Link or J-Link, or load the generated `.hex` with another tool.
7. Tune PID values and view waveforms over the USB virtual serial port with the bundled RMTools program.
8. Run `keilkilll.bat` when you want to delete Keil intermediate files.

## Where things are

| Path | What is there |
|---|---|
| `MDK-ARM/standard_robot.uvprojx` | Keil project file; open this to build |
| `application/chassis_task.c` | Chassis task: mecanum kinematics, power and speed limiting; modes such as gimbal follow and spinning are in chassis_behaviour.c |
| `application/gimbal_task.c` | Gimbal task: cascaded angle and speed PID with vision-assisted aiming; modes are in gimbal_behaviour.c |
| `application/shoot_task.c` | Shooter: closed-loop friction wheel speed and feeder wheel control |
| `application/referee.c` | Referee system serial data; custom UI drawing is in RM_Cilent_UI.c and UI_task.c |
| `application/vision.c` | Receives vision frames and computes pitch compensation for the trajectory; see also vision_task.c |
| `application/ins_task.c` | Attitude estimation from BMI088 and IST8310 |
| `application/detect_task.c` | Detects offline devices by last receive time and triggers protection |
| [`components/`](https://github.com/FIyChan/mecanum-wheel-robot/tree/main/components) | Quaternion EKF, AHRS, Kalman filter, PID, sensor drivers, FIFO, CRC8/CRC16 |
| `bsp/boards/` | Board support: CAN, USART, SPI, I2C, ADC, PWM, flash, DWT |
| [`standard_robot.ioc`](https://github.com/FIyChan/mecanum-wheel-robot/blob/main/standard_robot.ioc) | STM32CubeMX peripheral configuration |
| [`RMTools_9.0.0.6 Stu/`](https://github.com/FIyChan/mecanum-wheel-robot/tree/main/RMTools_9.0.0.6%20Stu) | Third-party .NET tuning program for PC, included for debugging |

## Good to know

- The code has three layers: `application` for robot tasks, `bsp` for board peripherals, `components` for reusable algorithms and device drivers.
- The README gives no gimbal, friction wheel or feeder wheel motor models, no CAN ID table, no wheel or chassis dimensions, and no PID values. Read these from the source before using it on another robot.
- The vision link is only the embedded side. The README does not describe the frame format or name a matching auto-aim program for the onboard computer.
- No test results are given: no attitude error, muzzle speed stability, power limit data or match record.
- Regenerating from `standard_robot.ioc` overwrites anything in `main.c` outside the `USER CODE` markers.
- The project targets the 2023 season. Check referee system and custom UI messages against the current protocol before use.
- The MIT license covers `application/`, `bsp/`, `components/` and the project configuration. ST code, FreeRTOS and CMSIS keep their own licenses; RMTools belongs to its original author.
- A top-level folder with a Chinese name holds the official 2023 game rules and robot building specifications. Their copyright stays with the RoboMaster organizers.
- GitHub shows creation and last change on the same day, 2026-11-10, and 0 stars, so there is little public history or outside use to judge it by.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
