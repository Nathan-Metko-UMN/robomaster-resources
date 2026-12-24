# Code tour: CAT_BSP (H7_BSP): STM32H7 FreeRTOS firmware base for the Damiao DM-MC02 board

<!-- source: https://github.com/MermaidFAR/H7_BSP -->
<!-- section: embedded/frameworks -->
<!-- about: STM32H723 FreeRTOS firmware base for the Damiao DM-MC02 board with CAN, IMU, health monitoring and DJI, Damiao and QD4310 motor drivers; the robot control task is left empty. -->

C and C++ firmware base for the Damiao DM-MC02 board (STM32H723VGT6, 480 MHz) with STM32 HAL and FreeRTOS 10.3.1. Bus drivers, motor drivers, IMU task, health monitor and helper modules are in place. `Control_Task` is an empty skeleton, so it does not drive a robot until you add the application.

[Repository](https://github.com/MermaidFAR/H7_BSP) · license: MIT · commit `e5f39e6` of 2026-12-13

## How it runs

1. `Core/Src/main.c`: sets the MPU (64 KiB non-cacheable at 0x24000000), turns on both caches, sets clocks, runs the CubeMX peripheral inits, then calls `System_Init()` and starts the RTOS kernel.
2. `Core/Src/freertos.c`: `MX_FREERTOS_Init()` calls `BSP_CAN_ConfigInit()`, then creates eight tasks. Order of priority: `BMI088Task` (High2), `ControlTask` (High1), `CanTxTask` (High), `TransportTask` (Normal), and four at Low.
3. `User_File/Task/BMI088_Task.cpp`: SPI receive callbacks set thread flags. The task continues the FIFO transfer, calls `BSP_BMI088.Calculate()` until the gyro queue is empty (about 2 kHz data), then publishes health and telemetry.
4. `User_File/BSP/CAN/bsp_can.c`: `HAL_FDCAN_RxFifo0Callback()` empties FIFO0 and calls every callback registered for that bus and ID. Motor feedback is decoded there, in interrupt context.
5. `User_File/Task/Control_Task.cpp`: waits for flag 0x0001 (from `TIM4` at 1 kHz, per the README). If `Sys_Health_Is_Safe()` is false it closes the motion gate and discards pending motion frames. Otherwise it opens the gate; your control code goes here.
6. `User_File/Device/Peripheral/Motor/DJImotor/dji_motor.cpp`: `Class_DJIMotor_Group::Control(ref1..ref4)` stores targets, runs the PID loops and publishes one 8-byte frame for up to four motors into a periodic CAN slot.
7. `User_File/Task/Can_Tx_Task.cpp`: loops over `BSP_CAN_Recover()`, `BSP_CAN_SendAsync()` (queued commands) and `BSP_CAN_SendPer()` (latest periodic frames). It wakes on `BSP_CAN_TX_READY_FLAG` or after 1 ms.
8. `User_File/Task/Status_Task.cpp`: runs `Sys_Health_Update()` at 20 Hz and shows the state on the WS2812: green OK, blue warning, cyan starting, yellow offline, red fault. A fault also gives a 50 ms, 2400 Hz beep each second.
9. `User_File/Task/Transport_Task.cpp` (source not shown): the README names it as the example for `EricTool_USB` and `EricTool_UART`, which plot JustFloat data and accept `variable:value#` tuning commands.

## Read in this order

| File | What is there |
|---|---|
| [`README.en.md`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/README.en.md) | English overview, build commands, minimal control task example and folder layout |
| [`User_File/Task/Control_Task.cpp`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/Task/Control_Task.cpp) | Where your robot code goes; now only the safety check and motion gate |
| [`Core/Src/freertos.c`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/Core/Src/freertos.c) | Task list, stack sizes, priorities, stack overflow hook |
| [`Core/Src/main.c`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/Core/Src/main.c) | Start-up order, clock tree, MPU region |
| [`User_File/System/Init/sys_init.cpp`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/System/Init/sys_init.cpp) | `System_Init()`: peripheral and device start-up and error flags (source not shown) |
| [`User_File/BSP/CAN/`](https://github.com/MermaidFAR/H7_BSP/tree/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/BSP/CAN) | CAN layer: receive callbacks, a 16-deep send queue per bus, 32 periodic slots, motion gate, frame expiry, Bus-Off recovery |
| [`User_File/Device/Peripheral/Motor/DJImotor/dji_motor.h`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/Device/Peripheral/Motor/DJImotor/dji_motor.h) | M2006, M3508 and GM6020 config struct, feedback units, motor and group classes; `dji_motor.md` sits beside it |
| [`User_File/Device/Peripheral/Motor/DMmotor/dm_motor.h`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/Device/Peripheral/Motor/DMmotor/dm_motor.h) | Damiao motor class: MIT, position-speed, speed and force-position modes |
| [`User_File/Device/Peripheral/Motor/QDrive/qd4310.h`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/Device/Peripheral/Motor/QDrive/qd4310.h) | QD4310 motor driver (source not shown) |
| [`User_File/System/Health/`](https://github.com/MermaidFAR/H7_BSP/tree/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/System/Health) | 20 Hz health monitor and `Sys_Health_Is_Safe()` (source not shown) |
| [`User_File/Application/SpinMode/spin_mode.h`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/Application/SpinMode/spin_mode.h) | Rotates gimbal-frame velocity to the chassis frame and gives gimbal rate feedforward |
| [`User_File/Application/PowerControl/power_control.h`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/Application/PowerControl/power_control.h) | Chassis power model and torque scaling for up to 4 motors |
| [`User_File/BSP/`](https://github.com/MermaidFAR/H7_BSP/tree/e5f39e6a8865607d0aeebe05d6549904f787310f/User_File/BSP) | UART, SPI, USB, OSPI and ADC drivers; their buffers sit in the `.dma_buffer` section |
| [`docs/modules/algorithms.md`](https://github.com/MermaidFAR/H7_BSP/blob/e5f39e6a8865607d0aeebe05d6549904f787310f/docs/modules/algorithms.md) | Chinese reference for the algorithm library, which the README places in `User_File/Middleware/Algorithm` (source not shown) |
| [`User_Config/`](https://github.com/MermaidFAR/H7_BSP/tree/e5f39e6a8865607d0aeebe05d6549904f787310f/User_Config) | Project linker script, FreeRTOS patches, OpenOCD configs and flashing scripts |
| [`Tests/`](https://github.com/MermaidFAR/H7_BSP/tree/e5f39e6a8865607d0aeebe05d6549904f787310f/Tests) | Test programs with stubs for algorithms, SPI recovery, power control, storage, USB and a virtual robot rig |

## To run it on your robot

- Motors: before the loop in `Control_Task`, fill `Struct_DJIMotor_Init_Config` with `hfdcan`, `can_id` (1 to 8, GM6020 1 to 7), `motor_type`, loops, PID gains and `reverse`. Each enabled loop needs `D_T` equal to your control period.
- Gear ratio: `gear_ratio` defaults to 36 for M2006, 19 for M3508 and 1 for GM6020 in `dji_motor.cpp`. Set it for other gearboxes, because angle and speed targets are on the output side.
- Damiao motors: pass `can_id`, `master_id`, mode and ranges to `Class_DMMotor::Init()` in `dm_motor.h`. Defaults are 12.5 rad, 30 rad/s, 10 N*m and a 100 ms feedback timeout; check them against each motor's own settings.
- CAN wiring in `Core/Src/fdcan.c`: FDCAN1 on PD0/PD1, FDCAN2 on PB5/PB6, FDCAN3 on PD12/PD13. All use classic CAN with 8-byte frames; the timing works out to 1 Mbit/s with the 480 MHz clock setup.
- Another board: change pins, clocks and DMA in `H7_BSP.ioc`, then check the hand-written pin defines in `Core/Inc/main.h`, the MPU region in `main.c` and the memory map in `User_Config/Linker/h7_memory.ld`.
- Power: fill `PowerControlConfig_t` (static power W, friction and copper coefficients, reserve W) with values for your chassis and call `Set_Input()` with new torques, speeds and `power_limit_w` each cycle. No tuned values appear in the source shown.
- Gimbal zero: set `zero_point` (rad) in `SpinConfig_t` to the yaw reading when gimbal and chassis are aligned. Axes are X forward, Y left, counterclockwise positive.
- Supply voltage: `bsp_power.cpp` assumes a 3.3 V reference and an 11:1 divider on PC4. Change both on other hardware. The two 24 V outputs and the 5 V output default to off in `Class_Power::Init()`.

## Worth reusing

- `bsp_can.c/.h`: CAN layer with latest-value slots, ordered queues, 20 ms frame expiry and a motion gate. Needs STM32 FDCAN HAL, CMSIS-RTOS V2, `sys_critical.h` and `sys_timestamp.h`.
- `power_control.cpp/.h`: scales all wheel torques by one factor to fit a power limit, with optional online loss estimation. No hardware or RTOS use; needs `alg_rls.h` and `alg_basic.h`.
- `spin_mode.cpp/.h`: gimbal-to-chassis velocity rotation for follow and spinning modes. No hardware use; needs `alg_fsm.h` and `alg_matrix.h`.
- `dji_motor.cpp/.h`: M2006, M3508 and GM6020 driver with cascaded PID and group frames. Needs `alg_pid.h`, `bsp_can.h`, `sys_health.h` and the timestamp module.
- `bsp_uart.cpp/.h`: double-buffer DMA receive to idle, with restart after errors from task context. Needs the `.dma_buffer` memory section, `init_finished` and a 1 ms caller.
- `bsp_spi.cpp/.h`: SPI transactions with chip select, a register snapshot on SPI2 timeout and `SPI_Recover()`. Needs the `.dma_buffer` section.

## Watch out

- Unfinished parts: `Control_Task` computes nothing, `Ins_Task` only waits, and `Storage_Task` exits at once. The file tree lists no referee system, remote receiver or auto-aim module.
- The unsafe branch in `Control_Task.cpp` only blocks and discards motion frames. You must add zero-torque or disable commands for each actuator. `CAN_Tx_PerformSafe()` sends all-zero stop frames while the gate is closed.
- `Class_DJIMotor` is enabled as soon as `Init()` succeeds and can output after the first valid feedback. `Can_MotionAllowed` also starts as true.
- In `Class_DJIMotor_Group`, `Update(ref1, ...)` and `Control()` with no arguments only compute; call `Send()` after them. `Control(ref1, ...)` also sends. Initialize every motor sharing a frame first, then a group that contains all of them.
- Fixed limits: 32 receive callbacks and 32 transmit slots in total, 24 DJI motors, 4 motors in `PowerControl`. Each published frame is sent once and dropped after 20 ms of waiting, so publish every cycle.
- UART4, UART8 and UART9 are initialized but not handled by `bsp_uart.cpp`. UART5 has no transmit DMA, so sending on it blocks for up to 10 ms.
- Use STM32CubeMX 6.15.0 with FW_H7 V1.12.1 and refuse migration; the README warns that it can overwrite FreeRTOS and break the patches. The build stops if the generated linker option changes.
- `Error_Handler()` disables interrupts and loops forever, and stack overflow hits a breakpoint; neither sends a motor stop. The repository is MIT, but several drivers carry USTC-RoboWalker notices and SystemView has SEGGER terms.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
