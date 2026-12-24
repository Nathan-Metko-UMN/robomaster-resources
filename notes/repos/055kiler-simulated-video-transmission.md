# Simulated Video Transmission: STM32F103 UART bridge for a custom controller, 2026 season

<!-- source: https://github.com/055KiLer/simulated-video-transmission -->
<!-- section: electrical/communication -->
<!-- about: STM32F103 firmware that bridges a custom controller's RS232 port (115200) and a robot's video link UART (921600) in both directions, tested only in loopback. -->

Firmware for an STM32F103C8T6 board that passes bytes unchanged in both directions between a custom controller's DB9 port (RS232, 115200) and a robot's video link UART (TTL, 921600). An internal project of an unnamed RoboMaster team. Loopback tests are done; tests with a real controller and robot are not.

[Repository](https://github.com/055KiLer/simulated-video-transmission) · C · 2026 · license: not stated · last change 2026-10-17

## What you need

- STM32F103C8T6 development board, 8 MHz external crystal, run at 72 MHz
- RS232 to TTL converter module
- Custom controller with a DB9 RS232 port at 115200 8N1
- Robot video link UART, TTL at 921600 8N1
- USB debugger with a virtual serial port (the scripts default to an ST-Link on COM10)
- Keil MDK, or VS Code with the EIDE plugin
- STM32CubeMX, only to regenerate the project
- PowerShell and Python for the PC test scripts

## Build and run

1. Keil: open `Simulated Video Transmission/MDK-ARM/Simulated Video Transmission.uvprojx` and build.
2. Or EIDE in VS Code: open the `MDK-ARM` folder and build. The first build downloads the CMSIS device pack and creates `.cmsis/`.
3. Flash the board, then confirm SYSCLK is 72 MHz before anything else.
4. Wire the loopback: debugger TX to PA3, debugger RX to PA2, common GND, and a jumper from PA9 to PA10.
5. Find your serial port name, then send a test frame: `tools/loopback_test.ps1 -PortName COM10 -Baud 115200`
6. Run the stress test (packet length sweep, buffer wraparound, about 40 s at 30 Hz): `tools/stress_test.ps1 -PortName COM10 -Baud 115200`
7. Capture raw bytes from the controller port: `tools/capture.ps1 -PortName COM3 -Baud 115200 -Seconds 30 -OutFile capture.bin`
8. Check CRCs and list the command codes: `python tools/parse_capture.py capture.bin -v`

## Where things are

| Path | What is there |
|---|---|
| [`Simulated Video Transmission/`](https://github.com/055KiLer/simulated-video-transmission/tree/main/Simulated%20Video%20Transmission) | CubeMX project: the .ioc file and source code |
| Simulated Video Transmission/Core/Src/main.c | Bridge logic: ring buffers, forwarding loop, recovery from UART errors |
| Simulated Video Transmission/Core/Src/stm32f1xx_it.c | USART1 and USART2 interrupts with idle-line handling |
| Simulated Video Transmission/MDK-ARM/ | Keil project and EIDE configuration |
| [`tools/`](https://github.com/055KiLer/simulated-video-transmission/tree/main/tools) | PC scripts for loopback, stress test, capture and frame parsing |
| [`docs/`](https://github.com/055KiLer/simulated-video-transmission/tree/main/docs) | Official RoboMaster 2026 communication protocol V2.0.0 PDF and the team's extracted notes |
| [`README.md`](https://github.com/055KiLer/simulated-video-transmission/blob/main/README.md) | Data path, pin table, build, tests and status, in Chinese |

## Good to know

- Reception uses circular DMA: 512 B on USART1 and 128 B on USART2. The idle-line interrupt records the write position and the main loop forwards new bytes with blocking `HAL_UART_Transmit`.
- Loopback results: no errors in the packet length sweep and 512 B wraparound tests. A long 30 Hz run lost 3 of 1200 frames (0.25%).
- Not yet tested with the RS232 module, a real controller or a robot main controller. The command codes actually present on the DB9 port are unconfirmed, so filtering by command code may still be needed.
- A continuous burst over 128 B into USART2 overwrites unread data. The README gives 39 B as the largest protocol frame. Longer bursts need the half-transfer interrupt or a larger buffer.
- If the external crystal fails to start, the README says the clock silently falls back to the internal oscillator, which makes the 921600 baud rate wrong.
- On the F1 HAL, a framing, noise or overrun error aborts receive DMA permanently. The main loop checks for this each pass, clears the flags, resets the pointers and restarts DMA.
- The design documents also plan USART3 debug output, a watchdog and a heartbeat LED on PC13. The firmware does not include them.
- Open questions for use in a match: GH1.25 connector pin order, board power supply, and whether the referee system reports the video link module offline when a wire replaces it.
- No license is stated. The README and the four design documents in the top folder are in Chinese; those cover wiring, CubeMX settings, parts list and schedule. The README gives no flashing steps.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
