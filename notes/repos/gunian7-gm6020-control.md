# GM6020_control: GM6020 motor control guide and C code for the RoboMaster C board

<!-- source: https://github.com/Gunian7/GM6020_control -->
<!-- section: embedded/drivers -->
<!-- about: C code and CubeMX guide for running a GM6020 motor from the RoboMaster C board over CAN, with serial commands for position, speed and PID; the README CAN clock value is wrong. -->

C code and a setup guide for driving a GM6020 motor over CAN from a RoboMaster C board (STM32F407IG). It offers position, speed and open-loop voltage modes, with commands and PID tuning over a serial port. It is a motor exercise by GitHub user Gunian7, not full robot firmware; no team is named.

[Repository](https://github.com/Gunian7/GM6020_control) · C · license: not stated · last change 2026-06-10

## What you need

- RoboMaster Development Board Type C (STM32F407IG)
- GM6020 motor, 24 V rated (README gives 8 to 28 V)
- 24 V DC supply with XT30 connectors
- 2-pin CAN cable and 120 ohm termination (GM6020 DIP switch 4 set to ON)
- USB-to-serial adapter or similar for USART1, 115200 baud, 8-N-1
- STM32CubeMX (version not stated)
- Keil MDK-ARM or STM32CubeIDE
- FreeRTOS with the CMSIS_V2 interface

## Build and run

1. Wire CAN1 on the C board to the motor (black = CANL, red = CANH), power both from 24 V, set the motor ID on its DIP switch and turn switch 4 ON for termination.
2. In CubeMX, create an STM32F407IG project with HCLK at 168 MHz. Set USART1 to asynchronous, 115200 baud, TX = PA9, RX = PB7.
3. Enable CAN1 and move it from PB8/PB9 to PD0 (RX) and PD1 (TX). Enable the CAN1 RX0 and SCE interrupts. Set the bit timing for 1 Mbps, but see the clock warning in the notes before copying the README values.
4. Enable FreeRTOS (CMSIS_V2). Add task `gm6020_control` (Normal, stack 512, entry `GM6020_ControlTask`) and task `cmd_task` (BelowNormal, stack 256, entry `GM6020_CmdTask`).
5. Check that the USART1 global interrupt is on, then generate the project. Copy `pid`, `gm6020`, `gm6020_task` and `gm6020_cmd` into it: `.c` files to `Core/Src`, `.h` files to `Core/Inc`.
6. In `main.c`, include `gm6020_task.h` and define `gm6020_control_t g_gm6020_motors[GM6020_MAX_MOTORS];`.
7. In `main()`, near `MX_FREERTOS_Init()`, call `HAL_CAN_Start(&hcan1);` and `HAL_CAN_ActivateNotification(&hcan1, CAN_IT_RX_FIFO0_MSG_PENDING);`. Build and flash.
8. Open a serial terminal and type `HELP`. Commands: `POS 90` (degrees), `SPD 50` (rpm), `VOL 5000` (open loop), `STOP`, `STATUS`, `PID 20 1 0` (speed loop), `APID 8 0 0` (angle loop).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Gunian7/GM6020_control/blob/main/README.md) | Full guide in Chinese: wiring, CubeMX settings, code integration, serial commands, PID tuning, troubleshooting |
| [`gm6020_control/`](https://github.com/Gunian7/GM6020_control/tree/main/gm6020_control) | By the README, the source files to copy into a CubeMX project: PID, motor driver, control task and serial command task |
| [`gm6020_test.c`](https://github.com/Gunian7/GM6020_control/blob/main/gm6020_test.c) | Separate C file, a test by its name; the README does not explain it |
| [`analyze_step_response.py`](https://github.com/Gunian7/GM6020_control/blob/main/analyze_step_response.py) | Python script for step-response analysis, judging by its name; the README does not explain it |

## Good to know

- Clock error in the README: it assumes APB1 = 84 MHz for CAN, but the STM32F407 limit for the APB1 peripheral clock is 42 MHz (84 MHz is the APB1 timer clock).
- The README bit timing (prescaler 4, segments 16 and 4) gives 1 Mbps only at 84 MHz. At 42 MHz it gives 500 kbps, and the motor needs 1 Mbps. Prescaler 2 with the same segments gives 1 Mbps.
- Position mode is a cascade: an outer angle loop feeds an inner speed loop. Both can be tuned over serial without reflashing.
- Suggested starting gains: speed loop Kp 15, Ki 0.5, Kd 0, output limit 25000, integral limit 5000; angle loop Kp 8, Ki 0, Kd 0, output limit 300, integral limit 100.
- Pin traps: CubeMX puts CAN1 on PB8/PB9 by default, but the C board connector uses PD0/PD1. The USART1 connector is labeled UART2 on the case.
- Motor LED codes, per second: green N blinks = normal, motor ID N; orange 2 = duplicate ID on the CAN bus; red 1 = supply voltage too high; red 4 = motor above 125 °C, so stop and let it cool.
- The README does not describe a ready-made project: you generate your own in CubeMX and add the files. Its source path is on the author's own computer; use the repository folder instead.
- The README gives no measured step response, tracking error or load test, and does not say how to use the Python script.
- No license is stated, so ask the author before reusing the code. The repository had 0 stars and its last change was on 2026-06-10, four days after creation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
