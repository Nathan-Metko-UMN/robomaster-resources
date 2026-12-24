# Crg_ares_mini: chassis and gimbal firmware for a small mecanum robot, 2025, team unknown

<!-- source: https://github.com/Crg-Account/Crg_ares_mini-3-4 -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 firmware for a small mecanum robot with separate chassis and gimbal boards, power limiting, gimbal follow and referee system support. -->

C firmware for a small RoboMaster-style mecanum robot with two DJI Type C boards, one for the chassis and one for the gimbal and shooter. It has a separate Keil project for each board and a supercapacitor folder. The README names no team and gives no test results.

[Repository](https://github.com/Crg-Account/Crg_ares_mini-3-4) · C · 2025 · license: see repository · last change 2026-07-06

## What you need

- 2 DJI Type C boards (STM32F407)
- Motors: 2 x 6020, 4 x 3508, 2 x 2006
- DT7 remote control
- 1 self-made series supercapacitor control board
- J-Link or ST-Link programmer
- Keil MDK-ARM v5.x with ARM Compiler v6
- FreeRTOS, STM32F4xx HAL driver, CMSIS-DSP
- VOFA on a PC for live plots (optional)

## Build and run

1. Clone `https://github.com/Crg-Account/Crg_ares_mini-3-4`. The clone address in the README is a placeholder.
2. Wire the boards: CAN1/CAN2 to motors, USART1 to the remote receiver, USART3 to VOFA, USART6 to the referee system. The IMU is on SPI1 and the magnetometer on I2C3. The README does not say which ports each board uses.
3. Open `25_mini_chassis/MDK-ARM/25_mini_chassis.uvprojx` in Keil, build it, and flash the chassis board by J-Link or ST-Link.
4. Open `25_mini_gimbal/MDK-ARM/25_mini_gimbal.uvprojx`, build it, and flash the gimbal board.
5. Drive with the DT7: CH1 is Y movement, CH2 is X movement, CH3 is gimbal pitch. The README lists CH4 as gimbal roll.
6. To tune, connect VOFA at 115200 baud. The README says the data format is a custom VOFA protocol.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Crg-Account/Crg_ares_mini-3-4/blob/main/README.md) | Feature list, parts table, port table, remote channels and chassis modes (Chinese) |
| `25_mini_chassis/MDK-ARM/` | Keil project for the chassis board |
| `25_mini_chassis/balance_application/all_task/` | FreeRTOS tasks: chassis, inertial navigation, debug and USB |
| `25_mini_chassis/balance_application/control_alg/pid/` | PID controller |
| `25_mini_chassis/balance_application/can/` | User layer for CAN communication |
| `25_mini_chassis/balance_application/RM_referee/` | Referee system protocol |
| `25_mini_chassis/balance_application/vofa/` | VOFA debug support |
| `25_mini_chassis/algorithm/` | Mahony attitude calculation and utility library |
| `25_mini_chassis/balance_bsp/` | Board support code: filters, system and USART drivers |
| `25_mini_chassis/mini2_ui/` | User interface code |
| [`25_mini_gimbal/`](https://github.com/Crg-Account/Crg_ares_mini-3-4/tree/main/25_mini_gimbal) | Gimbal board project; the README says its layout is similar to the chassis |
| [`25_mini_super_cap/`](https://github.com/Crg-Account/Crg_ares_mini-3-4/tree/main/25_mini_super_cap) | Supercapacitor controller; the index says it holds only one item |

## Good to know

- The gimbal board sends the chassis mode over CAN: 0 zero force, 1 hold still, 2 move without following the gimbal, 3 follow the gimbal. The README also lists a turn-around mode.
- The README lists chassis power limiting with dynamic allocation and supercapacitor support, but gives no power figures or tuning values.
- Attitude comes from a BMI088 IMU and an IST8310 magnetometer through a Mahony filter, with IMU temperature control. A Kalman filter and a low-pass filter are also listed.
- The README lists LQR control for joint motors under the gimbal, but its parts table has no separate joint motor and it does not explain the use.
- The supercapacitor board is self-made, and the README mentions no schematic or board files. It does not say whether the robot runs without this board.
- Not given in the README: motor CAN IDs, PID gains, wheel dimensions, mechanical drawings or measured performance. Look for these in the code and set them for your robot.
- The README project tree uses the name `25_mini_mcnamara`, which differs from the repository name.
- GitHub could not match the license to a standard one. Read the `LICENSE` file before you reuse the code.
- The GitHub description says "HLJ-ros_web_Inspection Robot", which does not match the README. The README covers only the mecanum robot firmware.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
