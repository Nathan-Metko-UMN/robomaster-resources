# Walkthrough of DJI's Official Infantry Firmware (STM32F4), MEIC forum post, January 2017

<!-- source: https://bbs.robomaster.com/article/2967 -->
<!-- section: embedded/robot-code -->
<!-- about: Task-by-task explanation of DJI's old official infantry firmware: ramps, device monitoring, CAN, encoder wrap, gimbal PID and chassis follow. -->

A January 2017 forum write-up, shared under the MEIC name, that walks through DJI's official infantry source code task by task. It is informal, and some explanations are the author's guesses. The hardware (RM6025, EC60, MPU6050) is old, so use it for structure and control ideas.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201701/23/195528xwu8te76ezieetzu.attach/%E6%BA%90%E7%A0%81%E5%88%86%E6%9E%90.pdf) · [Forum post](https://bbs.robomaster.com/article/2967) · 18 pages · MEIC · 2017

## Key points

- Flashing trap: the author's own board uses an 8 MHz crystal, the DJI T-type board 25 MHz. Set the clock divider from 8 to 25 in the system_stm32f4xx.c file and the external crystal value to 25000000 in stm32f4xx.h.
- If a wrong clock setting already locked the board, the author soldered a switch that pulls NRST low, pressed it, started the download, then released it. He admits that it takes some luck.
- Keep the startup delay in the init code. Without it the gyro failed and the gimbal went wild; the author guesses that it waits for power to settle.
- Ramp function: a counter climbs to a set maximum and is divided by it, giving an output from 0 to 1. It softens gimbal centering, chassis starts from the keyboard and friction wheel spin-up. Reset the counter before reuse.
- Device monitoring: count the CAN messages from each device and check the count at a fixed interval, then clear it. Motors report at 1 kHz, so a 2 s check should see about 2000. DJI's version is closed, so this is inferred from its lost_counter array.
- CAN IDs listed: chassis EC60 motors 0x200, gimbal RM6025 and RM6623 0x1FF, DJI single-axis gyro send 0x404 (reset) and receive 0x401. CAN2 does not work unless CAN1 is also enabled.
- Encoder wrap: if the calibrated center sits near zero, plain subtraction gives a wrong angle. With center 100 and reading 7500 of 8192, you get 325.2 degrees instead of about -34.8. The firmware corrects the center just after power-on.
- Gimbal control runs at 1 kHz from the TIM6 interrupt. An outer position loop uses the pitch encoder and an inner speed loop uses the gyro rate, with motor current as output. The author notes that P terms alone were enough in both loops.
- Yaw position feedback comes mostly from DJI's single-axis gyro. The MPU6050 attitude result is used only briefly after power-on, before remote control data arrives.
- Chassis and monitoring run every 4 ms (250 Hz). A single loop holds the yaw encoder at its center so that the chassis follows the gimbal, then mecanum formulas turn Vx, Vy and rotation into four wheel speed targets.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Flashing problems, crystal settings and reset switch fix |
| 2-3 | Initialization, startup delay and ramp function |
| 3-4 | IOTask: calibration of gyro and magnetometer, PID tuning from a PC |
| 4-5 | SuperviseTask: detecting lost devices |
| 5-7 | CanBusTask: motor and gyro CAN IDs, CAN1/CAN2 trap |
| 7-9 | Encoder processing and zero-crossing correction |
| 9-11 | RemoteTask: DMA reception, setpoints and ramps |
| 11-13 | ControlTask: 1 kHz loop, modes and yaw feedback source |
| 14-15 | Gimbal dual-loop PID |
| 15-16 | Chassis follow, mecanum control and feeder motor loop |
| 16-17 | PID parameters and PID structure |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
