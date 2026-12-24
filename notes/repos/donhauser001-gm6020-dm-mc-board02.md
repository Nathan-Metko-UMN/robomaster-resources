# GM6020-DM-MC-Board02: dual GM6020 motor firmware for the Damiao STM32H723 board

<!-- source: https://github.com/donhauser001/GM6020-DM-MC-Board02 -->
<!-- section: embedded/drivers -->
<!-- about: PlatformIO firmware for the Damiao DM-MC-Board02 (STM32H723) that sends voltage commands to two GM6020 motors over FDCAN and logs their feedback. -->

Bench-level firmware that drives two DJI GM6020 gimbal motors from a Damiao DM-MC-Board02 over FDCAN, reads their feedback and logs it over USB and UART. By GitHub user donhauser001; no team or robot is named. The README describes voltage commands only, no angle or speed loop.

[Repository](https://github.com/donhauser001/GM6020-DM-MC-Board02) · C · license: not stated · last change 2026-02-19

## What you need

- Damiao DM-MC-Board02 main controller (STM32H723VGT6, Cortex-M7, 480 MHz)
- 2 x DJI RoboMaster GM6020 motors, set to ID 2 and ID 6
- 24 V DC supply
- CAN bus at 1 Mbps, standard frames, on PD0 (RX) and PD1 (TX)
- ST-Link debugger
- PlatformIO, as CLI or VSCode/Cursor extension (version not stated)
- Optional serial link on USART1: PA9 (TX), PA10 (RX), 115200 bps

## Build and run

1. Install PlatformIO and connect an ST-Link to the board.
2. Set the motor ID switches to 2 (Motor A) and 6 (Motor B), or change `MOTOR_A_ID` and `MOTOR_B_ID` at the top of `src/gm6020_main.c`.
3. Set `VOLTAGE_CMD` in the same file. The README shows 5000; the range is -30000 to 30000. Secure the motors first, since a nonzero value makes them turn.
4. Build with `pio run`.
5. Flash with `pio run --target upload`.
6. Read the UART log with `pio device monitor --baud 115200`, or open the USB serial device `GM6020 Controller CDC` at any baud rate.
7. Check the once-per-second log: each motor should show `ON` with a rising `rx` count, and `txFail` should stay at 0.

## Where things are

| Path | What is there |
|---|---|
| `src/gm6020_main.c` | Entry point, peripheral setup, CAN send/receive loop, and the motor ID and voltage macros |
| `src/stm32h7xx_it.c` | Interrupt handlers for SysTick and FDCAN1 |
| `src/usbd_conf.c` | Low-level USB OTG HS driver and configuration |
| `src/usbd_desc.c` | USB CDC device descriptors |
| `src/usbd_cdc_if.c` | USB CDC application interface |
| [`platformio.ini`](https://github.com/donhauser001/GM6020-DM-MC-Board02/blob/main/platformio.ini) | PlatformIO build configuration |
| [`extra_script.py`](https://github.com/donhauser001/GM6020-DM-MC-Board02/blob/main/extra_script.py) | Pre-build script that adds the USB Device Library |
| [`docs/`](https://github.com/donhauser001/GM6020-DM-MC-Board02/tree/main/docs) | Development notes (clocks, protocol, program flow), GM6020 hardware reference, board manual V1.1 PDF and manual images; file names are mostly Chinese |

## Good to know

- Control is a fixed voltage command set at compile time. The README mentions no PID, angle or speed loop, so gimbal use needs a closed loop added.
- Command frames: Motor A (ID 2) uses 0x1FF and Motor B (ID 6) uses 0x2FF, both in DATA[2-3] as big-endian int16, -30000 to 30000.
- Feedback frames arrive at 1 kHz: 0x206 for Motor A and 0x20A for Motor B. They carry angle (0 to 8191), speed in rpm, torque current and temperature in degrees C.
- ID macros accept 1 to 7. The README does not say whether frame IDs and byte positions follow the macros, so check the CAN code before using other IDs.
- The three switched power outputs (PC13, PC14, PC15) turn on automatically at power-up. Check what is wired to them first.
- The board also plays a startup tune on the buzzer (PB15) and runs a rainbow effect on the WS2812 LED (PA7) as a running indicator.
- The README says MIT, but the file list has no license file and GitHub shows none. Ask the author before reusing the code.
- Created and last changed on 2026-02-19, with 0 stars. The README gives sample log output but no performance measurements.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
