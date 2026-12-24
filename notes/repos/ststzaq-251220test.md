# 251220test: mecanum chassis firmware for DJI board type A (team not known, Dec 2025)

<!-- source: https://github.com/ststzaq/251220test -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F4 HAL firmware for a four-M3508 mecanum chassis on DJI board type A, with stop, omni and spin modes, MPU6500 yaw hold and a 100 ms remote-loss cutoff. -->

STM32F4 firmware that drives a four-motor M3508 mecanum chassis from a DJI remote, with stop, omni and spin modes and IMU yaw hold. It reads like a training assignment by an unnamed author. The README marks every task done but gives no test data.

[Repository](https://github.com/ststzaq/251220test) · C · license: not stated · last change 2025-12-15

## What you need

- DJI RoboMaster development board type A (schematic PDF included)
- MCU: README says STM32F407 at 168 MHz; the library index says the project targets STM32F427
- 4 M3508 motors with mecanum wheels on CAN1, feedback IDs 0x201 to 0x204
- DJI remote and DBUS receiver on USART1 at 100 kbps
- MPU6500 IMU on SPI5
- Keil MDK-ARM and STM32CubeMX with the HAL library; versions not stated

## Build and run

1. The README has no build or flash steps. The file list shows a Keil project folder, `MDK-ARM/`, and a CubeMX file, `test1.ioc`.
2. Check that wheel IDs match: 0x201 front left, 0x202 front right, 0x203 rear left, 0x204 rear right.
3. In `chassis.c`, set `WHEEL_BASE` and `WHEEL_TRACK` (both 0.3 m) and `WHEEL_RADIUS` (0.076 m) for your chassis, then tune `SPEED_TO_CURRENT` (10.0).
4. Test in order: remote reception on USART1, motors at low current with CAN feedback, then IMU angles over SPI5.
5. Tune the yaw PID in `chassis.c` from small values. The listed setting is Kp 30, Ki 0, Kd 5, output limit 500, integral limit 100.
6. Select a mode with the left switch: up is stop, middle is omni, down is spin. Try stop and omni before spin, and be ready to cut power.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ststzaq/251220test/blob/main/README.md) | Overview, wiring, mode descriptions, parameters and test order (Chinese) |
| `User/Src/chassis.c` | Mode switching, mecanum inverse kinematics, yaw PID, chassis dimensions |
| `User/Inc/chassis.h` | Speed limits: 0.7 m/s in X and Y, 10 rad/s rotation |
| `User/Src/remote.c` | DBUS reception by DMA and idle interrupt, 18-byte parsing, disconnect detection |
| `User/Src/motor.c` | CAN1 motor feedback and current commands |
| `User/Src/imu.c` | MPU6500 reading and quaternion attitude calculation |
| `User/Src/pid.c` | PID with integral and output limits |
| `User/includes_may_used/` | Reference code for IMU data and quaternions |
| `Core/Src/main.c` | Main function; the main loop is empty because all work runs in interrupts |
| [`test1.ioc`](https://github.com/ststzaq/251220test/blob/main/test1.ioc) | STM32CubeMX pin and peripheral configuration |
| [`MDK-ARM/`](https://github.com/ststzaq/251220test/tree/main/MDK-ARM) | Keil project folder |

## Good to know

- Check the MCU before flashing: the README says STM32F407, while the library index describes an STM32F427 project. Compare `test1.ioc` with your board.
- The README contradicts itself on sticks. The task text puts translation on the left stick and heading on the right; the feature list says the reverse. Check `remote.c` and `chassis.c` before driving.
- Spin mode is also unclear: the task text asks for continuous spinning while translating along a set heading, but the feature list describes yaw hold with motion relative to the chassis.
- The 0.7 m/s, 10 rad/s and +/-0.5 degree yaw error figures are task requirements marked complete. No measurements are given.
- The README says the speed-to-current factor and yaw PID values still need tuning, and it describes no per-wheel speed PID loop.
- A TIM7 interrupt at 1 kHz updates the IMU and then runs the chassis task, including sending motor commands.
- If the remote signal is lost for 100 ms, the code is described as entering stop mode and cutting all motor output. Motor current commands are limited to +/-10000.
- Nine extra Chinese notes cover architecture, debugging, interference resistance, utility functions, quick reference, DBUS and mecanum math. PDFs of the board A schematic and the remote receiver manual are included.
- No license is stated, so reuse terms are unknown. The repository was created and last changed on 2025-12-15 and has 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
