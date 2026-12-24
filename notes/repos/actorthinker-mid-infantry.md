# Mid_Infantry (CurrrentSmall): infantry gimbal board firmware, STM32F407, RM2026

<!-- source: https://github.com/ActorThinker/Mid_Infantry -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: RM2026 infantry gimbal board firmware for STM32F407 with IMU EKF, yaw/pitch and shooter control, USB vision link and CAN to a chassis board; the README lists nine open code problems. -->

Gimbal-side firmware for a two-board RM2026 infantry, team not stated. It runs IMU attitude estimation, yaw/pitch control, the shooter, a USB link to the onboard computer and CAN to the chassis board. The chassis board firmware is not included, and the README lists nine open code problems.

[Repository](https://github.com/ActorThinker/Mid_Infantry) · C · 2026 · license: not stated · last change 2026-04-06 · **[Code tour](../code-tours/actorthinker-mid-infantry.md)**

## What you need

- Main controller with STM32F407IGH6 (CubeMX file is named C_Board_Standard_Robot)
- BMI088 IMU
- RM3508 friction wheel motors (2) and M2006 feeder wheel motor on CAN1
- Yaw and pitch gimbal motors on CAN2 (model not stated in README)
- Separate chassis board that speaks the same CAN2 protocol
- Onboard computer connected by USB CDC for auto-aim
- Remote control receiver; keyboard and mouse input also supported
- Keil MDK-ARM and STM32CubeMX (versions not stated)
- FreeRTOS and USB Device CDC middleware

## Build and run

1. Open `MDK-ARM/C_Board_Standard_Robot.uvprojx` in Keil MDK-ARM. The README gives no build, flash or debug steps beyond naming this project file.
2. The README says `Application/` and `Init_Ctrl/` overlap. Check which copy of a task file the Keil project compiles before editing it.
3. Use `C_Board_Standard_Robot.ioc` in STM32CubeMX to inspect or change pins, clocks and peripherals.
4. Before testing on a robot, fix the README's P1 faults: double USB init in `Src/freertos.c`, the USB receive path in `Agency/USB/USB_Task.c` and `Src/usbd_cdc_if.c`, and `0x102` parsing in `Agency/Gimbal/Gimbal.c`.
5. Also correct the gimbal output limits in `Agency/Gimbal/Gimbal.c` so they apply to the pitch and yaw entries before powering the motors.
6. At power-up the code waits for `BMI088Init()` to succeed, then starts FreeRTOS and creates `INSTask` and `Init_Task`. If nothing starts, check the IMU first.

## Where things are

| Path | What is there |
|---|---|
| `Src/main.c` | Peripheral setup, BMI088 wait loop, FreeRTOS start |
| `Src/freertos.c` | Creates INSTask and Init_Task; contains the duplicate USB init |
| `Init_Ctrl/Init_Task.c` | Starts CAN, remote control and watchdog, then creates the other tasks |
| `Init_Ctrl/MainCtrl_Task.c` | 15 ms supervisor: remote status, CAN to chassis board, watchdog polling |
| `Init_Ctrl/ins_task.c` | 1 ms quaternion EKF on BMI088 data and IMU heater control |
| `Agency/Gimbal/Gimbal.c` | Yaw/pitch modes, centering, closed loops and CAN output |
| `Agency/Shoot/Shoot.c` | Friction wheels, feeder wheel, jam reversal and barrel heat limiting |
| `Agency/USB/USB_Task.c` | Sends IMU data to the onboard computer and receives vision targets |
| `Agency/WatchDog/Callback_Function.c` | Watchdog code; last file in the README's suggested reading order |
| `Src/usbd_cdc_if.c` | USB CDC receive and transmit functions, including the busy-wait retry |
| [`Components/`](https://github.com/ActorThinker/Mid_Infantry/tree/master/Components) | Algorithms, device drivers and shared definitions such as Variate.h |
| [`MDK-ARM/`](https://github.com/ActorThinker/Mid_Infantry/tree/master/MDK-ARM) | Keil project, mixed with committed build output |

## Good to know

- The README's fault list comes from static code review, not robot tests. It says that update changed only documentation, so check whether later commits fixed anything.
- Auto-aim risk: received USB data is not copied into the buffer the task reads, so target angles and the fire flag may be stale or uninitialized. USB is also initialized twice.
- In CAN frame `0x102`, muzzle speed is read from the same bytes as chassis speed. The README says it should be read from offset 4, so the speed sent to the onboard computer is wrong.
- Gimbal output limits act on array index 2 instead of the pitch and yaw entries, so large PID outputs can reach the motors unclamped.
- Barrel heat limiting uses a `uint16_t` counter, `shoot_time`, that can underflow from 0 to 65535 after power-up or a long pause and distort the fire-rate estimate.
- USB transmit can retry up to 8192 times when busy, inside a 1 ms task. This can add timing jitter to the gimbal and shooter.
- Board link on CAN2: the gimbal board sends `0x120` (gimbal action) and `0x130` (gimbal data). It receives `0x101` (match state, heat) and `0x102` (chassis speed, muzzle speed).
- The README says it lacks wiring, a full CAN ID table, USB frame format, remote mapping, gimbal zero, hard stop and PID notes, and feeder details. Expect to recover these from code when porting.
- No license is stated. No measured performance results are given.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
