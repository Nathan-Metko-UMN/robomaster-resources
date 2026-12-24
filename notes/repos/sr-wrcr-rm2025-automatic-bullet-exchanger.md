# One-button ammo purchase and revive controller for the operator PC, season 2025

<!-- source: https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger -->
<!-- section: embedded/referee-ui -->
<!-- about: STM32F103C8T6 button box that buys ammo or revives a robot with one press by sending mouse and key sequences to the match client over RS232. -->

STM32F103C8T6 button box that sends mouse and keyboard sequences to the RoboMaster match client over RS232, so one press buys ammo or revives a robot. It connects to the operator's PC, not to a robot. The README names no team and reports no match results.

[Repository](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger) · C · 2025 · license: GPL-3.0 · last change 2025-08-27

## What you need

- STM32F103C8T6 microcontroller
- TTL to RS232 module (MAX3232 or similar) with a DB9 connector, or an RS232 to USB cable; FTDI-chip cables are recommended
- Tactile push buttons, status LED, resistors, capacitors
- 3.7 V lithium battery with a charge/discharge module
- ST-Link, J-Link or USB to TTL adapter for flashing
- STM32CubeIDE with ARM-GCC, STM32 HAL library
- Operator PC running the RoboMaster client at match resolution and 100% display scaling

## Build and run

1. Clone it: `git clone https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger.git`
2. Open the project root in STM32CubeIDE. If your board differs, change the pins (for example the UART port) in `rm2025_auto_ammo_exchanger.ioc` with STM32CubeMX.
3. On the operator PC, run the client at match resolution and 100% scaling, then read the position of each button with a tool that shows mouse coordinates, such as Snipaste.
4. Enter the coordinates in the macros the README places in `main.h` or `config.h`: `BUY_BTN_X`, `BUY_BTN_Y`, `CONFIRM_BTN_X`, `CONFIRM_BTN_Y`.
5. Check `UI_RESPONSE_DELAY_MS` (example 70), `DEBOUNCE_DELAY_MS` (example 20), `UART_HANDLE` (`&huart1`) and `COMM_BAUDRATE` (115200).
6. Run Build All, then flash the `.elf` or `.bin` over SWD.
7. Wire the MCU `UART_TX` to `TXD_IN` on the RS232 module, connect the module's DB9 plug to the PC, and share ground.
8. Power the box and press a button to start its sequence.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/blob/main/README.md) | Chinese README: parts list, wiring, calibration, troubleshooting |
| [`rm2025_auto_ammo_exchanger.ioc`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/blob/main/rm2025_auto_ammo_exchanger.ioc) | STM32CubeMX pin and peripheral configuration |
| [`Src/`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/tree/main/Src) | Source folder; contents not listed individually |
| [`Inc/`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/tree/main/Inc) | Header folder; look here first for `main.h` or `config.h` |
| [`rm_referee_system/`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/tree/main/rm_referee_system) | By its name, referee system protocol code; look here for `referee.h` and `custom_client_data_t` |
| [`MDK-ARM/`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/tree/main/MDK-ARM) | By its name, a Keil MDK project folder; the README does not mention it |
| [`Drivers/`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/tree/main/Drivers) | Driver library folder |
| [`LICENSE`](https://github.com/sr-wrcr/rm2025--automatic-bullet-exchanger/blob/main/LICENSE) | GPL-3.0 text |

## Good to know

- Rule compliance is left to the user: the author accepts no responsibility for rule risks or penalties. Check the current rules on automated client input before using it in a match.
- Clicks go to fixed screen coordinates. Any change of resolution, scaling or client layout requires recalibration. The README's coordinates are examples only.
- The firmware is a polling loop with a finite state machine and no RTOS. A debounced falling edge on a button sends a key command, then a mouse sequence, then a shared confirm sequence.
- The README says frames follow the referee system serial protocol: header byte `0xA5`, command ID `0x0306`, data struct `custom_client_data_t` in `referee.h`.
- The README's frame table ends in CRC8 (1 byte). Check the frame layout and checksum against the official protocol document before reusing the code.
- The README names STM32CubeIDE, but the repository also has an `MDK-ARM/` folder. Confirm which toolchain the project files support before building.
- If one press triggers several actions, raise `DEBOUNCE_DELAY_MS`. If nothing happens, check power, cable, baud rate and the COM port, or watch `UART_TX` with a 3.3 V USB to TTL adapter.
- No schematic or PCB files appear in the top-level list, and the README text gives no button pin map. Expect to read the `.ioc` file and build your own board.
- GPL-3.0: derivative works you distribute must use the same license. The repository was created and last changed on 2025-08-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
