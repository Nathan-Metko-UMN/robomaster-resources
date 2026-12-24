# Code tour: 26_Hero_Gimbal: 2026 hero gimbal board firmware (STM32H723, team not known)

<!-- source: https://github.com/Tummmmmmy/26_Hero_Gimbal -->
<!-- section: embedded/robot-code -->
<!-- about: FreeRTOS firmware for the STM32H723 gimbal board of a 2026 hero: gimbal, six friction wheels, feeder wheel, vision and video link. Chassis code is in a separate repository. -->

Gimbal board firmware for a 2026 hero: two-axis gimbal, six friction wheels, feeder wheel, vision, video link, and commands to a separate chassis board. Runs on an STM32H723VGT6 with FreeRTOS. The README says it was used in competition; the chassis firmware is in another repository, `26_Hero_Chassis`.

[Repository](https://github.com/Tummmmmmy/26_Hero_Gimbal) · 2026 · license: All rights reserved · commit `1c49a30` of 2026-11-17 · [README notes](../repos/tummmmmmy-26-hero-gimbal.md)

## How it runs

1. `Core/Src/main.c`: enables the caches, sets up clocks, three FDCAN buses, SPI, UARTs and timers, calls `DWT_Init()`, `VT03_Init()` and `Bsp_Servo_Init()`, then starts FreeRTOS.
2. `Core/Src/freertos.c`: creates 10 tasks and 3 queues. `All_Init_Run` waits 100 ms, starts USB, CAN, the DR16 receiver and `Robot_Param_Init()`, then deletes itself.
3. `Task/INS_task.c`: after 500 ms, reads the BMI088 every 1 ms, runs the quaternion EKF and Mahony filters, and writes `total_yaw` and `pitch` in degrees, offset by 180. It also heats the IMU to 45 C.
4. `BSP/bsp_can.c` puts received frames in `canRxQueue` (20 deep). `Task/can_task.c` passes them to `CAN_Rx_Route()` in `Modules/can_receive.c`, which picks the decoder by bus and ID.
5. `Task/control_task.c`: every 1 ms packs angles and gyro rates into `IMU_Data_t` and calls `Robot_Control_Loop()` in `Modules/robot_control.c`.
6. `Modules/robot_mode.c`: maps the DR16 switches or the VT03 switch to one `Robot_Mode_e`. VT03 gives only BATTLE (keyboard and mouse), FOLLOW and OFF.
7. `Modules/robot_control.c`: moves gimbal targets from sticks, mouse, keys or vision and runs the chassis, gimbal and shooter modules in that order. SHOOT, SHOOT_LOW and lob shot use encoder feedback; other modes use the IMU.
8. `Modules/can_transmit.c`: builds the frames. Every loop sends yaw torque `0x141`, DJI currents `0x1FF` and `0x200`, feeder speed `0x303` and chassis command `0x300`. Feeder mode `0x301` goes out only when needed, UI data `0x308` every 50 loops.
9. `Task/video_task.c`: parses video packets from the onboard computer on UART7 and every 20 ms sends one to the video link on USART1 as a `0x0310` frame, using `Modules/video_bridge/`.
10. Side tasks: `Task/vision_task.c` calls `Vision_Send_Data()` every 1 ms, `Task/monitor_task.c` checks gimbal and shooter motors every 10 ms, `Task/device_task.c` drives the status LED.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/README.md) | Hardware list, mode table, data flow diagrams, usage terms (Chinese) |
| [`docs/architecture.md`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/docs/architecture.md) | Software layers, tasks and module roles, according to the README; text not seen for this tour |
| [`Core/Src/freertos.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Core/Src/freertos.c) | All tasks with priorities and stack sizes, queues, and the start-up sequence |
| [`Modules/robot_control.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/robot_control.c) | Main 1 ms loop: resets, mode handling, vision and base aiming, key bindings, all motor sends |
| [`Modules/robot_mode.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/robot_mode.c) | Switch positions to robot mode; enums are in `Modules/robot_mode.h` |
| [`Modules/remote_control.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/remote_control.c) | Merges DR16 and VT03 input into `RC_Data_t` and `control_source`; not seen for this tour |
| [`Modules/gimbal_control.h`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/gimbal_control.h) | Gimbal interface with a comment per function; the control code is in `gimbal_control.c`, not seen |
| [`Modules/shooter_control.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/shooter_control.c) | Friction wheels, feeder wheel, jam handling and barrel heat, according to the README; not seen |
| [`Modules/chassis_control.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/chassis_control.c) | Chassis speed commands, chassis follow, spinning, step climb states, decoding of chassis board feedback |
| [`Modules/can_receive.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/can_receive.c) | Table of which bus and CAN ID goes to which module |
| [`Modules/can_transmit.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/can_transmit.c) | Frame formats for LK, DJI and DM motors and for the chassis board |
| [`Modules/vision_link.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/vision_link.c) | USB link to the onboard computer; not seen for this tour |
| [`Modules/video_bridge/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Modules/video_bridge) | Video packet format, parser, 50-slot queue and `0x0310` sender |
| [`Task/INS_task.c`](https://github.com/Tummmmmmy/26_Hero_Gimbal/blob/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Task/INS_task.c) | IMU reading, attitude filters, heater control, yaw reset |
| [`Algorithm/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/1c49a30f9fb1b6efe5028560ab1584cf672069d7/Algorithm) | PID, sliding mode control, LADRC, EKF, Mahony, ramp, IIR filter and CRC code |
| [`BSP/`](https://github.com/Tummmmmmy/26_Hero_Gimbal/tree/1c49a30f9fb1b6efe5028560ab1584cf672069d7/BSP) | Drivers for FDCAN, DR16, VT03, buzzer, DWT timing and debug telemetry |

## To run it on your robot

- Bus wiring, in `Modules/robot_control.c` and `Modules/can_receive.c`: yaw motor and chassis board on FDCAN1, friction wheels on FDCAN2, pitch GM6020 on FDCAN3. Feeder frames also use FDCAN1; code comments say they go to the chassis board.
- Motor IDs: `LK_YAW_ID` 0x141 in `Modules/can_transmit.h`; `GIMBAL_PITCH_MOTOR_ID` 5 in `Modules/gimbal_control.h` (feedback ID 0x205); friction wheel feedback 0x201 to 0x207 in `Modules/can_receive.c`.
- IMU, in `Task/INS_task.c`: replace the `gyro_correct` bias values with those of your board. Check axes too: gimbal pitch is taken from EKF roll with the sign flipped, and pitch rate from `gyro[0]`.
- Pitch limits, in `Modules/robot_control.c`: 135.5 to 194.1 degrees in IMU mode, upper limit 166.0 during step climb, and 1750 to 2900 encoder counts for lob shot.
- Input gains (`k_yaw_imu`, `k_mouse_yaw`, `lob_yaw_step` and others) are in `Modules/robot_control.c`. Gimbal and shooter loop gains should be in `gimbal_control.c` and `shooter_control.c`, which were not seen.
- Chassis speed limits, ramps and follow gain are constants at the top of `Modules/chassis_control.c`. Speeds are sent multiplied by 100, and the chassis board must divide by 100.
- Board link: your chassis board must use the same bit layouts as `Gimbal_To_Chassis_Msg_t` and `Gimbal_UI_Msg_t` in `Modules/can_transmit.c` and `Chassis_To_Gimbal_Msg_t` in `Modules/chassis_control.c`.
- Another controller board: regenerate pins and clocks from `h723_cloud.ioc`. `BMI088_delay_us()` in `Devices/bmi088middleware.c` assumes a 480 MHz clock.

## Worth reusing

- The README forbids copying or modification without permission, so ask the author first. It says third-party code keeps its original license, but the EKF files carry no license text.
- `Modules/video_bridge/`: sends custom video through the `0x0310` command. Hardware calls are in `video_bridge_platform.c`. Also needs `Algorithm/CRC.c` and `g_bridge` from `Task/video_task.c`.
- `Algorithm/QuaternionEKF.c` and `kalman_filter.c`: attitude filter credited to Wang Hongxi. Needs CMSIS-DSP and the FreeRTOS heap.
- `Modules/can_transmit.c`: packing for DJI current, LK torque and DM MIT-mode frames. The only outside function it calls is `BSP_CAN_Send()` from `BSP/bsp_can.c`.
- `BSP/bsp_DR16.c`: DR16 receiver over UART DMA with H7 cache handling, 50 ms offline timeout and a one-slot queue that keeps the newest frame. Needs CMSIS-RTOS v2.
- `Reset_All_IMU_Yaw_Only()` in `Task/INS_task.c`: zeroes yaw in both attitude filters while keeping pitch and roll. Tied to this EKF and Mahony code.

## Watch out

- License: all rights reserved. The README says the repository is for display only and forbids copying, modifying or redistributing it without permission.
- Step climb looks broken here: `Modules/chassis_control.c` computes `climb_cmd` but never writes `output.climb`, the field `robot_control.c` sends. The chassis board would always receive 0.
- `USE_HARDCODED_BIAS` is 1 in `Task/INS_task.c`, so `imu_ready_flag` is 1 at power-on, before the IMU is set up. The README's rule of no motor output until the IMU is ready does not hold at boot.
- `Chassis_Update_Move()` does not set `output.wz` in the M_AIMING and GIMBAL_ONLY styles. Switching from FOLLOW to M_AIMING while spinning can keep the old spin command.
- In `Chassis_Update_Battle()`, a yaw offset in radians is compared with 45.0, which is always true. The chassis therefore never follows the gimbal during auto-aim in BATTLE mode.
- `VOFA_Print_Wave()` accepts 20 floats but its text buffer is 128 bytes, and long output can write past the end. All telemetry calls in `Task/print_task.c` are commented out, so that task sends nothing by default.
- `Modules/Vision_can.c` looks like an unused CAN vision link: `CAN_Rx_Route()` never calls its decoder. The live link is `vision_link.c`. The LED shows yellow for both booting and enabled, unlike the comments in `robot_types.h`.
- Built for Keil: the code uses `__align` and `__packed struct`, and some includes differ from file names in letter case (`BMI088driver.h`, `vision_can.h`). Expect errors with GCC or on Linux.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
