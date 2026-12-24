# 26_Hero_Chassis: hero chassis board firmware, STM32H723, RM2026 season, team not named

<!-- source: https://github.com/Tummmmmmy/26_Hero_Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: RM2026 hero chassis firmware for STM32H723: mecanum drive, predictive power limiting, supercapacitor control and pneumatic step climbing; all rights reserved. -->

Embedded control firmware for the chassis board of a RoboMaster 2026 hero with mecanum wheels. It covers wheel control, power limiting, supercapacitor management, pneumatic step climbing and the CAN link to the gimbal board. Written by the team's embedded control lead (Tummmmmmy); the README says it was used in competition.

[Repository](https://github.com/Tummmmmmy/26_Hero_Chassis) · C · 2026 · license: All rights reserved (display only) · last change 2026-11-17 · **[Code tour](../code-tours/tummmmmmy-26-hero-chassis.md)**

## What you need

- Main controller with STM32H723VGT6 (Cortex-M7, 480 MHz)
- 4 x DJI M3508 motors with mecanum wheels, current control over CAN
- Supercapacitor module with CAN control and status (0x601 / 0x600)
- Front and rear air cylinders switched by GPIO, for step climbing
- BMI088 IMU on SPI; WS2812 status LED
- RoboMaster referee system on USART1
- Gimbal board on FDCAN1; Damiao feeder wheel motor on FDCAN3
- CAN power meter on FDCAN2 (debugging and data logging only)
- Keil MDK with ARM Compiler 6; STM32Cube HAL, FreeRTOS / CMSIS-RTOS v2, arm_math

## Where things are

| Path | What is there |
|---|---|
| `docs/architecture.md` | Software layers, task model and module responsibilities |
| `docs/hardware-topology.png` | Wiring diagram: device models, CAN ports and communication links |
| `Task/control_task.c` | Entry point of the 1 ms main control loop |
| `Modules/robot_control.c` | Per-cycle sequence: gimbal link, disable checks, climbing, chassis, power, motor output |
| `Modules/chassis_control.c` | Mecanum kinematics from vx / vy / wz and the four wheel speed PID loops |
| [`Modules/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/main/Modules) | Also holds the power_control, climb_control, supercap_control, gimbal_link, CAN receive/transmit and referee system modules |
| [`Task/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/main/Task) | FreeRTOS tasks: control, CAN, supercapacitor, monitoring, referee UI, INS, device, print |
| [`BSP/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/main/BSP) | FDCAN, power meter, supercapacitor, referee serial port, debug protocol, buzzer |
| [`Algorithm/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/main/Algorithm) | PID, ramp, IIR, Kalman, Mahony, EKF and LADRC code |
| [`Devices/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/main/Devices) | Drivers for the BMI088, motors and WS2812 |
| [`h723_cloud.ioc`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/main/h723_cloud.ioc) | STM32CubeMX configuration for pins, clocks and peripherals |
| [`MDK-ARM/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/main/MDK-ARM) | Keil project folder |

## Good to know

- License: all rights reserved. The README says the repository is for display only and forbids copying, modification or redistribution without permission. Contact the author before reusing code. Third-party parts keep their own licenses.
- Power limiting predicts chassis power as P = k1*w*I + k2*I^2 + k3*w^2, corrects the budget with a PID on referee buffer energy, then splits current across the four wheels. The README gives no k1 to k3 values.
- Reported results: close to 100% use of the allowed power in a dedicated robot test with no over-limit damage; top 12 at the RMUC 2026 national finals. The README includes no test data.
- The board takes no remote control input. Drive, mode, climbing and supercapacitor commands come from the gimbal board on CAN ID 0x300, so it needs the companion repository Tummmmmmy/26_Hero_Gimbal or your own sender for that protocol.
- The supercapacitor task decides every 50 ms. Charging power rises with buffer energy; extra power is released by charge level on a supercapacitor request or during step climbing.
- Safety: starts disabled. Over 200 ms without gimbal link data, it sends zero current and retracts all cylinders. It also sends zero current if the referee system cuts chassis output. After 2 s offline, the supercapacitor is ignored and the current limit drops.
- The board relays feeder wheel commands and feedback between the gimbal board (FDCAN1) and the Damiao motor (FDCAN3); the gimbal board closes that loop. CAN ID 0x301 is feeder mode on FDCAN1 but power meter feedback on FDCAN2.
- For another robot, expect to check wheel geometry, motor ID mapping, PID gains, power model coefficients, CAN IDs and cylinder logic. The README does not list where these parameters are set.
- The README has no build, flashing or calibration steps. It names the toolchain (Keil MDK, ARM Compiler 6) without a Keil version. For wiring it only links to docs/hardware-topology.png.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
