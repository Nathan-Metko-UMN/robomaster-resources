# ZLLC_2027: STM32H723 FreeRTOS robot firmware framework, ZLLC (NEU Qinhuangdao), 2027

<!-- source: https://github.com/ZLLC-NEUQ/ZLLC_2027 -->
<!-- section: embedded/frameworks -->
<!-- about: ZLLC's 2027 STM32H723 chassis and gimbal firmware with four FreeRTOS tasks, VQF attitude filter, bus fault recovery and the 2027 V1.0.0 referee protocol. -->

Embedded control framework for chassis and gimbal boards by team ZLLC. It moves the team's 2026 bare-metal code to four FreeRTOS tasks and adds the 2027 V1.0.0 referee protocol. Core control, CAN and UART paths exist; USB auto-aim input and on-robot checks of some links are unfinished.

[Repository](https://github.com/ZLLC-NEUQ/ZLLC_2027) · C · Mosasaurus (Northeastern University at Qinhuangdao) · 2027 · license: not stated · last change 2026-12-20

## What you need

- STM32H723VGTx main controller, one for the chassis role and one for the gimbal role; board model not stated
- Keil uVision, or VS Code with the EIDE extension; tool versions not stated
- DR16 or VT13 remote control receiver
- Referee system power management module, User serial port, 115200 baud 8N1, wired to USART10 on the chassis board
- CAN buses at 1 Mbps; all three FDCAN ports accept classic and FD frames
- Onboard computer that sends aim angles over CAN1, if auto-aim is used
- Debugger with a live watch window for the built-in diagnostics; J-Link files are in the repository

## Build and run

1. Open `ZLLC_2027.code-workspace` in VS Code, or `MDK-ARM/ZLLC_2027.uvprojx` in Keil uVision.
2. In `User/Congfig/Inc/config.h` (folder name is misspelled in the project), enable exactly one of `CHASSIS` or `GIMBAL`.
3. Check the other switches in `config.h`: `PERFORMANCE_TEST_ENABLE`, `EKF_USE_TCM`, `IMU_USE_VQF` and `VQF_USE_TCM` all default to 1.
4. Build the `ZLLC_2027` target, not the old `Sentry` target. Confirm that it links with `MDK-ARM/ekf_tcm.sct`.
5. Flash the output of that same build: `MDK-ARM/output/` for Keil, `MDK-ARM/ZLLC_2027/` for EIDE in the MDK folder, `build/ZLLC_2027/` for root EIDE.
6. Rebuild after every role or macro change, then repeat for the other board.
7. On first power-up, watch `Control_Frequency` and `IMU_Frequency` (about 1000 Hz expected), `ulControl_DeadlineMissed` and `RTOS_Memory` before tuning control.

## Where things are

| Path | What is there |
|---|---|
| [`User/Congfig/Inc/config.h`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Congfig/Inc/config.h) | Board role, filter, memory, timing and CAN FD switches |
| [`User/Task/Src/freertos_tasks.cpp`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Task/Src/freertos_tasks.cpp) | Task creation, queues and periodic scheduling |
| [`User/Task/Src/tsk_config_and_callback.cpp`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Task/Src/tsk_config_and_callback.cpp) | Startup, object binding and bus callbacks |
| [`User/Task/Inc/priority_config.h`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Task/Inc/priority_config.h) | FreeRTOS task priorities |
| [`User/Chariot/`](https://github.com/ZLLC-NEUQ/ZLLC_2027/tree/master/User/Chariot) | Chassis, gimbal and shooter control |
| [`User/Interaction/`](https://github.com/ZLLC-NEUQ/ZLLC_2027/tree/master/User/Interaction) | Operator input, robot modes and remote link state machine |
| [`User/Device/Src/dvc_referee.cpp`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Device/Src/dvc_referee.cpp) | 2027 referee protocol parser and senders |
| [`User/Driver/Src/drv_can.cpp`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Driver/Src/drv_can.cpp) | CAN and CAN FD transfer, diagnostics and recovery |
| [`User/Driver/Src/drv_uart.cpp`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Driver/Src/drv_uart.cpp) | UART transfer and fault recovery |
| [`User/Device/Src/dvc_performance.cpp`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/User/Device/Src/dvc_performance.cpp) | Execution time, frequency and memory statistics |
| [`Docs/Referee_2027.md`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/Docs/Referee_2027.md) | Referee command fields, send limits and video link example |
| [`Docs/VQF_FreeRTOS.md`](https://github.com/ZLLC-NEUQ/ZLLC_2027/blob/master/Docs/VQF_FreeRTOS.md) | VQF parameters, axis conventions and memory layout |

## Good to know

- Tasks: IMU, Control and Alive run every 1 ms; Background waits 50 ms after each pass. Main control math runs every 2 ms, after a startup wait of about 2 s. The old bare-metal loop was also 1 ms, so the gain is structure, not loop rate.
- Auto-aim input works only over CAN1, standard ID `0xA1`: alive, fire, then yaw and pitch as little-endian int16 in radians x 10000. Angles are used only in MINIPC mode, with the link online and alive not 0. The USB interface has no working parser.
- The attitude filter is six-axis VQF by default. Set `IMU_USE_VQF` to 0 to return to the quaternion EKF.
- CAN FD sending is off on all three ports by default and has no bit rate switching. Frames of 9 to 64 bytes need `ENABLE_CANx_FD` set to 1. Both CAN types are parsed inside the receive interrupt, so callbacks must be short.
- UART recovery covers USART1, UART5 and USART10 only; UART7, 8 and 9 are not included. CAN bus-off recovery retries every 100 ms after a failure.
- Referee command `0x0202` no longer carries chassis voltage, current or power, so the old getters return 0. Take live values from the power supply or supercapacitor module.
- Video link and radar station wireless parsers exist, but their physical ports must be connected by the user. The README says real UART/DMA, video and wireless links still need testing on hardware.
- D-Cache is off because the DMA buffers are not ready for it. DMA1 and DMA2 cannot access DTCM, so do not move UART buffers there.
- The README gives no measured timing results, wiring diagram, motor list or named robot type. No license is stated, so ask the team before reusing the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
