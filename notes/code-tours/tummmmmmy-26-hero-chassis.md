# Code tour: 26_Hero_Chassis: RoboMaster 2026 hero chassis board firmware, STM32H723 (team unknown)

<!-- source: https://github.com/Tummmmmmy/26_Hero_Chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32H723 FreeRTOS firmware for a 2026 hero chassis: mecanum drive, power limiting, supercapacitor control and pneumatic step climbing; all rights reserved. -->

FreeRTOS firmware in C for the chassis board (STM32H723VGT6) of a hero with four M3508 mecanum wheels. It runs wheel speed loops, power limiting, supercapacitor commands and pneumatic step climbing, and relays feeder wheel CAN frames. The README says it was used in matches. It needs the separate gimbal board firmware. Built with Keil MDK.

[Repository](https://github.com/Tummmmmmy/26_Hero_Chassis) · 2026 · license: All rights reserved (display only) · commit `bdbd577` of 2026-11-17 · [README notes](../repos/tummmmmmy-26-hero-chassis.md)

## How it runs

1. `Core/Src/main.c` sets up clocks, GPIO, DMA, three FDCAN ports, UART, SPI and timers, then calls `MX_FREERTOS_Init()` and starts the scheduler.
2. `Core/Src/freertos.c` creates the tasks and `canRxQueue` (20 messages). `All_Init_Run` runs first: it starts CAN, the proportional valve PWM, the referee system UART, the supercapacitor state and the wheel PIDs, then deletes itself.
3. `BSP/bsp_can.c`: `HAL_FDCAN_RxFifo0Callback` puts each standard frame in `canRxQueue`. `Can_Decode_Task` in `Task/can_task.c` takes it out and calls `CAN_Rx_Route`.
4. `Modules/can_receive.c` sorts frames by bus and ID. FDCAN1: gimbal commands 0x300, UI data 0x308, feeder wheel commands 0x303 and 0x301. FDCAN2: wheels 0x201 to 0x204, power meter 0x301, supercapacitor 0x600. FDCAN3: feeder wheel feedback 0x17.
5. `Task/control_task.c` calls `Robot_Control_Loop()` every 1 ms. In `Modules/robot_control.c` it sends zero current and retracts both air cylinders if mode is 0, the gimbal link is offline, or the referee system cut chassis power.
6. When enabled, `Modules/climb_control.c` sets the front and back air cylinders from `chassis.climb_mode`: 0 retracts all, 1 extends the front, 2 retracts the front and extends the back when the sensor on `CEJU_Pin` reads high.
7. `Modules/chassis_control.c` turns `vx`, `vy`, `wz` into four wheel speed targets and runs one speed PID per wheel. Output is capped at 12000 raw current, or 15000 while the supercapacitor is discharging.
8. `Modules/power_control.c` predicts power from current and speed, adjusts the limit with a buffer energy PID (target 50 J), splits the budget between wheels and solves a quadratic for each final current.
9. `Modules/can_transmit.c` packs the four currents into frame 0x200 on FDCAN2. It also sends muzzle speed, barrel heat, team color and referee status to the gimbal board as 0x304 every 100 ms.
10. Side tasks: `Task/supercap_task.c` sends 0x601 about every 50 ms, `Task/monitor_task.c` checks timeouts every 10 ms, `Task/UI_task.c` draws the operator UI, and `Task/device_task.c` sets the WS2812 status color.

## Read in this order

| File | What is there |
|---|---|
| [`Modules/robot_control.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/robot_control.c) | Main 1 ms loop: disable checks, call order, current cap, optional data capture mode |
| [`Core/Src/freertos.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Core/Src/freertos.c) | All tasks, priorities, stack sizes, queues, and the one-time init task |
| [`Modules/gimbal_link.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/gimbal_link.c) | Bit layout of frames 0x300 and 0x308 from the gimbal board, 200 ms link timeout |
| [`Modules/can_receive.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/can_receive.c) | Routing of each CAN ID on each bus to its module |
| [`Modules/can_transmit.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/can_transmit.c) | Motor current frame, 0x304 status frame, feeder wheel relay frames |
| [`Modules/chassis_control.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/chassis_control.c) | Mecanum formulas, chassis size, wheel PID gains, motor ID order, feedback decoding |
| [`Modules/power_control.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/power_control.c) | Power model constants, buffer energy PID, power split between wheels, current solver |
| [`Modules/supercap_control.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/supercap_control.c) | Charge and discharge decisions for the supercapacitor |
| [`BSP/bsp_SuperCap.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/BSP/bsp_SuperCap.c) | Supercapacitor CAN frame layout, offline check, command sending |
| [`Modules/climb_control.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/climb_control.c) | Air cylinder state machine for climbing steps |
| [`Modules/RM_JudgeSystem.c`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/Modules/RM_JudgeSystem.c) | Referee system parsing and UI drawing according to the README; source not shown to this tour |
| [`Task/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/bdbd57771c2024ba3e067fd62ba483581483e50c/Task) | Task loops and their periods; `INS_task.c` also holds the IMU heating and attitude code |
| [`BSP/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/bdbd57771c2024ba3e067fd62ba483581483e50c/BSP) | CAN, UART, power meter, buzzer, and debug plotting to VOFA+ and the ANO PC tool |
| [`Algorithm/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/bdbd57771c2024ba3e067fd62ba483581483e50c/Algorithm) | PID, LADRC, ramp, IIR filter, Kalman filter, quaternion EKF, Mahony filter |
| [`Devices/`](https://github.com/Tummmmmmy/26_Hero_Chassis/tree/bdbd57771c2024ba3e067fd62ba483581483e50c/Devices) | BMI088 IMU driver, WS2812 LED driver, shared motor structs in `motor.h` |
| [`docs/architecture.md`](https://github.com/Tummmmmmy/26_Hero_Chassis/blob/bdbd57771c2024ba3e067fd62ba483581483e50c/docs/architecture.md) | Architecture notes linked from the README; content not shown to this tour |

## To run it on your robot

- Chassis size in `Modules/chassis_control.c`: `L` = 0.43 m, `W` = 0.38 m, wheel radius `R` = 0.074 m. For omni wheels or swerve, replace `Chassis_Movement_Calculation`.
- Motor order in `Modules/chassis_control.c`: `chassis_motor_physical_id` = {1, 2, 4, 3} on `hfdcan2`. Check each wheel's ID and spin direction with the robot off the ground.
- Speed loop gains in `Modules/chassis_control.c`: `chassis_kp` = 19, `chassis_ki` = 2, `chassis_kd` = 0, integral limit 3000. They assume the 1 ms loop because `PID_Calculate` has no time step.
- Power model in `Modules/power_control.c`: `M3508_REDUCTION_RATIO` = 14, `k1` = 0.4112, `k2` = 0.1686, `k3` = 0.0358, `static_power` = 4 W. Refit these for your motors and gearboxes.
- Power limits in `Modules/power_control.c`: while discharging, 390, 300, 250 or 150 W by supercapacitor charge, or 130 W when climbing. Otherwise the referee limit. With the referee system offline, 100 W. Everyday values in comments: 300, 220, 200 W.
- Gimbal board link in `Modules/gimbal_link.c` and `Modules/can_transmit.c`: your gimbal board must send 0x300 with the same bit layout, with `vx`, `vy`, `wz` as int16 scaled by 100, more often than every 200 ms.
- Supercapacitor and power meter frames in `BSP/bsp_SuperCap.c` and `BSP/bsp_power_meter.c` match this team's boards. Rewrite the unions for other hardware.
- Pins are in `Core/Inc/main.h` and `h723_cloud.ioc`: front cylinder PA0, back cylinder PA2, climb sensor PE9. FDCAN1 uses PD0/PD1, FDCAN2 PB5/PB6, FDCAN3 PD12/PD13 (`Core/Src/fdcan.c`).

## Worth reusing

- `Modules/power_control.c`: power prediction and per-wheel current limiting. Needs `pid.c`, motor speed feedback, referee buffer energy, `gimbal_link.h` and `bsp_SuperCap.h`.
- `Modules/supercap_control.c`: charge power that rises 30 W per joule of buffer energy above 56 J, with smoothing. Needs referee data, `gimbal_link.h` and the `bsp_SuperCap` driver.
- `BSP/bsp_can.c` with `Task/can_task.c`: CAN receive by interrupt, queue and decode task. Needs STM32 HAL FDCAN and CMSIS-RTOS v2. Set `dlc` before using it.
- `BSP/bsp_ano_protocol.c`: queued debug plots over USART10 DMA for VOFA+ or the ANO PC tool. Needs a queue, a semaphore and HAL UART. Long VOFA+ lines can overrun the 128-byte text buffer.
- `Algorithm/pid.c`: position, enhanced and incremental PID with no hardware dependency. `PID_Cal_Enhanced` never integrates until you set `integral_separation_threshold`, which starts at 0.
- `Algorithm/QuaternionEKF.c` with `kalman_filter.c`: IMU attitude filter credited to Wang Hongxi. Needs CMSIS-DSP and the FreeRTOS heap.

## Watch out

- License: all rights reserved, display only. The README forbids copying, changing or redistributing without permission, so ask the author before using code. `drv_uart.c` carries a USTC-RoboWalker copyright.
- `HAL_FDCAN_RxFifo0Callback` never sets `can_msg.dlc`, but `supercap_rx_decode` uses it as the copy length. The supercapacitor data may be copied only partly or not at all.
- If the BMI088 fails to start, `INS_Init` retries forever without sleeping. `MonitorTask` has lower priority, so it stops running and the 200 ms gimbal link timeout no longer triggers.
- Gear ratios disagree: `power_control.c` uses 14, the data capture code in `robot_control.c` uses 19. `Chassis_Movement_Calculation` applies none, so targets are compared with raw motor rpm unless the gimbal board scales them.
- The climb sensor pin has a pull-up, so an unplugged sensor reads high and mode 2 extends the back cylinder at once. After one extension, `has_extend` blocks another until the state machine passes through mode 0.
- The proportional valve PWM is fixed at 455 in `Core/Src/freertos.c`, while the comment beside it gives 285 for matches. Check the air pressure before enabling the cylinders.
- Wheel motor timeouts only set `is_online`; `Robot_Control_Loop` never checks it. Feeder wheel commands are relayed to FDCAN3 even when the chassis is disabled, with no timeout on this board.
- IMU filters are set for 1 ms steps, but `IMU_task` waits 5 ms per loop, so angles are wrongly scaled. Gyro bias is hard-coded for one board. The chassis control code shown does not use these angles.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
