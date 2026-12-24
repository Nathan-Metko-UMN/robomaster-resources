# Code tour: OmniX_Engineer: engineer robot and custom controller firmware, OmniX, season 2026

<!-- source: https://github.com/Chenxi-Li24/OmniX_Engineer -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32H723 FreeRTOS firmware for OmniX's 2026 engineer robot (arm and swerve chassis) and its custom controller, linked over the VT03 video link. -->

Two FreeRTOS firmwares for STM32H723VGHx boards: `robot/` drives the engineer's arm and swerve chassis, `operator/` runs the custom controller. They talk over the VT03 video link. The motor drivers read here are full implementations, but `lib_power_control` is empty. The control tasks were not in the source read for this tour.

[Repository](https://github.com/Chenxi-Li24/OmniX_Engineer) · OmniX Team (XJTLU Entrepreneur College, Taicang) · 2026 · license: MIT · commit `92bb258` of 2026-06-02

## How it runs

1. Start-up, `robot/Core/Src/main.c`: `main()` sets up the MPU, caches, clocks and peripherals (FDCAN1 to 3, USART1, USART6, UART8, UART9, SPI4, I2C4), sets the WS2812 LEDs yellow and plays three notes (0.85 s).
2. CAN, same `main.c`: `bsp_fdcan_init_all()` and `bsp_fdcan_start_all()` run, then each bus is stopped, set to accept all unmatched data frames into FIFO0, and restarted with receive, bus-off and error interrupts on.
3. Scheduler: `main()` calls `MX_FREERTOS_Init()` and `osKernelStart()`. `robot/Core/Inc/FreeRTOSConfig.h` sets a 1000 Hz tick and a 150000 byte heap. Task creation is not in the source read here; `README.md` lists the tasks.
4. Operator input: `operator/Core/Src/main.c` boots the same way, with a longer tune. Per `README.md`, `RC_Task` then picks the input source, VT03 before DR16. Its code most likely sits in `operator/Tasks/Src/` (not read).
5. Link, per `README.md`: `Referee_Task` handles the protocol. The operator board sends J1 to J7 targets as `0x0302` (30 bytes, 30 Hz); the robot answers with joint feedback as `0x0309` (30 bytes, 10 Hz). UART runs at 921600 baud.
6. Arm, per `README.md`: `Gimbal_behavior` runs J1 to J3 (LK MG8016E) and J8 to J9 compensation; `Gimbal_Task` runs J4 to J7 (DM4340, DM4310). The matching drivers are `lib_adp_lk_mg8016e`, `lib_adp_dm_4310` and `lib_adp_dm_4340`.
7. Chassis, per `README.md`: `Chassis_Task` turns swerve kinematics into angle PID for four GM6020 and speed PID for four C620. `set_give_cmd()` in `lib_adp_dji_gm6020.cpp` and `lib_adp_dji_c620.cpp` stores each output.
8. CAN output: `exportTx16()` (DJI motors) gives group ID, slot and value; `exportTxRaw8()` (DM and LK motors) gives a full 8-byte frame. Comments in the DJI adapters say this feeds the TX router, most likely `taskptt_ntfdcan_router`.
9. CAN feedback: `onRxFeedback()` in each `lib_adp_*` file decodes a frame into a state struct guarded by a sequence counter. Tasks read it with `snapshot()`. In the motor adapters, `tick()` marks a silent motor offline.
10. Serial servo (robot only): `lib_serial_servo_h10hm.c` talks to HX-10HM bus servos by UART with DMA receive, a mutex and a semaphore. `README.md` names `SerialServo_Task` as its user.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Chenxi-Li24/OmniX_Engineer/blob/92bb258d01bb0ed41697c8bcf1c464c36482db25/README.md) | Architecture, joint table, CAN bus table, task list, link protocol, build and flash commands |
| [`robot/Core/Src/main.c`](https://github.com/Chenxi-Li24/OmniX_Engineer/blob/92bb258d01bb0ed41697c8bcf1c464c36482db25/robot/Core/Src/main.c) | Robot start-up: clocks, MPU regions, peripherals, CAN filters, scheduler start |
| [`robot/Core/Inc/main.h`](https://github.com/Chenxi-Li24/OmniX_Engineer/blob/92bb258d01bb0ed41697c8bcf1c464c36482db25/robot/Core/Inc/main.h) | Pin names: MCP2518FD chip select and interrupts, BMI088 chip selects, buzzer |
| [`robot/Core/Inc/FreeRTOSConfig.h`](https://github.com/Chenxi-Li24/OmniX_Engineer/blob/92bb258d01bb0ed41697c8bcf1c464c36482db25/robot/Core/Inc/FreeRTOSConfig.h) | Tick rate, heap size, stack overflow check, run-time stats |
| [`robot/Tasks/Src/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/robot/Tasks/Src) | Robot tasks, 6 files. Most likely home of arm, chassis and link logic. Not read for this tour, so open it early |
| [`operator/Core/Src/main.c`](https://github.com/Chenxi-Li24/OmniX_Engineer/blob/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Core/Src/main.c) | Custom controller start-up, same as the robot except for the buzzer tune |
| [`operator/Tasks/Src/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Tasks/Src) | Custom controller tasks, 10 files. Not read for this tour |
| [`operator/Docs/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Docs) | Algorithm reports and calibration documents, according to the README. Not read |
| [`operator/Frameworks/lib_adp_lk_mg8016e/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Frameworks/lib_adp_lk_mg8016e) | LK MG8016E driver (J1 to J3): torque, speed and position modes, encoder reads |
| [`operator/Frameworks/lib_adp_dm_4310/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Frameworks/lib_adp_dm_4310) | DM4310 driver: MIT, position-velocity and velocity modes, multi-turn position |
| [`operator/Frameworks/lib_adp_dm_4340/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Frameworks/lib_adp_dm_4340) | DM4340 driver: the same modes plus position-velocity-torque |
| [`operator/Frameworks/lib_adp_dji_gm6020/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Frameworks/lib_adp_dji_gm6020) | GM6020 driver for swerve steering; `lib_adp_dji_c620` beside it covers the drive ESCs |
| [`robot/Frameworks/taskptt_ntfdcan_router/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/robot/Frameworks/taskptt_ntfdcan_router) | Router task for the three built-in FDCAN buses; `tskptt_exfdcan_router` is the external CAN one |
| [`robot/Frameworks/lib_serial_servo_h10hm/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/robot/Frameworks/lib_serial_servo_h10hm) | HX-10HM bus servo driver; `lib_serial_servo_h12h` beside it is for the H12H |
| [`operator/Frameworks/lib_fault/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/operator/Frameworks/lib_fault) | HardFault report over USART1: registers, stack, fault flags, current task |
| [`robot/Frameworks/lib_adp_navision/`](https://github.com/Chenxi-Li24/OmniX_Engineer/tree/92bb258d01bb0ed41697c8bcf1c464c36482db25/robot/Frameworks/lib_adp_navision) | CAN receivers for navigation speed (`0x401`) and 14 vision targets (from `0x300`) |

## To run it on your robot

- Clock: `SystemClock_Config()` in `robot/Core/Src/main.c` uses the external crystal with PLLM 4, PLLN 55, PLLP 1. The README's 550 MHz then implies a 40 MHz crystal. Redo this for another board. The operator values were not read.
- Pins: `robot/Core/Inc/main.h` fixes `MCP_CS` on PB9, `BMI_ACC_CS` on PE4, `BMI_CS_GYRO` on PA0 and the buzzer on PE13. Change them in CubeMX for another board, and check the operator copy too.
- Motor IDs and buses: the README puts GM6020 IDs 1 to 4 on CAN1, C620 IDs 1 to 4 on CAN2, and the LK joints on CAN1, 2 and 3. The task code that creates the motor objects was not read; look in `robot/Tasks/`.
- DM motor ranges must match the values stored in each motor. Override `DM4310_MIT_P_MAX` (3.2 rad), `DM4310_MIT_V_MAX` (45 rad/s) and `DM4310_MIT_T_MAX` (18 Nm), plus the `_MIN` macros; for the DM4340 call `set_mit_limits()`.
- LK current scale: `lib_adp_lk_mg8016e.cpp` maps raw 2048 to `torque_current_max_A_`, and uses 33 A if that is not positive. Change it for another LK motor.
- IMU mounting: set `IMU_ORIENTATION_SEL` (presets 0 to 6) in the `lib_imu` CMake file. Check the matrix in `lib_imu_orientation.c`, not only the comment at the top.
- Joint zeros: the README converts targets with `deg = (raw - zero) * 240 / 1000`. Every arm needs its own zeros. Where they are stored was not visible.
- Swerve wheel positions, wheel radius, steering zeros, reduction ratios and PID gains were not in the source read. Find them, most likely in `robot/Tasks/`, before the wheels touch the ground.

## Worth reusing

- `lib_adp_lk_mg8016e`: LK MG motor driver with torque, speed and position modes. The .cpp file makes no HAL calls; it needs `CanFrame`, the project's `fp32` typedef and C++ atomics.
- `lib_adp_dm_4310` and `lib_adp_dm_4340`: Damiao drivers with MIT packing and feedback decoding. The .cpp files make no HAL calls; they need `CanFrame`, `fp32` and C++ atomics.
- `lib_adp_dji_c620` and `lib_adp_dji_gm6020`: DJI motor drivers with `C620_ComposeTxFrames()` and `GM6020_ComposeTxFrames()` for bench tests without the router.
- `lib_hardfault.c`: prints fault registers, stacked registers and the FreeRTOS task name. Needs `usart1_critical` and the correct USART1 clock (25 MHz here).
- `lib_serial_servo_h10hm`: HX-10HM servo driver. Needs STM32H7 HAL, CMSIS-RTOS2 and a UART with DMA. Its header says the LED and current register addresses are inferred, so check them.
- `lib_24c02_bl.c`: blocking 24C02 EEPROM driver that splits writes by page. Needs only the STM32 HAL (I2C and `HAL_Delay`).

## Watch out

- `lib_power_control` is an empty header and source file in both firmwares. Do not count on it for the chassis power limit; no other limiter was seen in the source read.
- A comment in `lib_24c02.c` says this non-blocking EEPROM library has problems and should not be used for now. Use the blocking `lib_24c02_bl.c`.
- GM6020 IDs 1 to 4 and C620 IDs 5 to 8 share command ID `0x1FF` and feedback IDs `0x205` to `0x208`. Never put them on the same bus.
- `set_give_cmd()` for the GM6020 clamps to 16384, copied from the C620. The comment there says to set the real range for your own project.
- `Navi` has no timeout: `is_navi_online` stays true if frames stop arriving. Check `last_rx_ms` yourself before driving on `vx`, `vy` or `omega_z`.
- `snapshot()` can fail after three tries. `Navi::state()` and `Vision::state()` then return zeros, and the DM4340 version returns possibly mixed data with `false`. Always check the result.
- The DM4310 multi-turn position restarts from the single-turn value after the motor goes offline and returns. The DM4340 driver does not count turns at all: `pos_rad_total` equals `pos_rad`.
- `robot/` and `operator/` each carry their own copy of nearly every `Frameworks/` module, so a fix must be made twice. The operator board also spends about 2.6 s on a tune before its tasks start.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
