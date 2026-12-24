# HPM5361 firmware tutorial for STM32 users, PnX (HKUST Guangzhou), season 2025

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/HPM-MCU-Tutorial -->
<!-- section: embedded/tutorials -->
<!-- about: Chinese tutorial and example drivers for HPMicro HPM5361 firmware (CAN, UART with DMA, interrupts, clocks), based on PnX's single-board 2025 engineer robot. -->

A written tutorial, mostly in the repository's Wiki, on using the HPMicro HPM5361 microcontroller for robot firmware, plus example driver code. It comes from PnX's 2025 engineer robot, which ran all embedded control on one HPM5361 board. The README still lists two of the ten chapters as planned.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/HPM-MCU-Tutorial) · C · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2025 · license: CC BY-NC 4.0 (docs and wiki) · last change 2026-01-31

## What you need

- HPMicro HPM5361 board (the README names no specific board)
- HPM SDK (indexed as version 1.11)
- HPM development environment, set up in Wiki chapter 02

## Build and run

1. Open the repository Wiki and start at chapter 00, the preface and reading guide.
2. Follow chapter 02 to set up the HPM development environment.
3. Read chapters 03 to 06 in order: interrupts, CAN, UART with DMA, then clocks and the system time base. Try each on your own hardware next to the official SDK.
4. Take the drivers you need from `example_code/` and correct the header includes to match your SDK version.

## Where things are

| Path | What is there |
|---|---|
| Wiki (GitHub tab, not in the file tree) | The main content: chapters 00 to 09, from chip choice to references |
| [`example_code/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/HPM-MCU-Tutorial/tree/main/example_code) | Board support drivers written by the author |
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/HPM-MCU-Tutorial/blob/main/README.md) | Scope, reasons for choosing the HPM5361, chapter list and license terms |
| [`CHANGELOG.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/HPM-MCU-Tutorial/blob/main/CHANGELOG.md) | Change history |
| [`CONTRIBUTING.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/HPM-MCU-Tutorial/blob/main/CONTRIBUTING.md) | Contribution guide |
| [`LICENSE`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/HPM-MCU-Tutorial/blob/main/LICENSE) | License file |

## Good to know

- The team chose the HPM5361 for its multiple MCAN (CAN) controllers, many UARTs with DMA and high clock speed. The aim was to run many motors and serial links without several boards talking to each other.
- PnX reports that the single-board setup ran stably on its 2025 engineer robot, but the README gives no measurements such as bus load, loop rate or motor count.
- The README lists chapter 07 (development tools and debugging) and chapter 08 (common problems and engineering experience) as planned. The library index describes the debugging chapter as a stub.
- Some header includes in the example code may conflict with the latest HPM SDK and need editing. Other HPMicro chips may also behave differently.
- This is a tutorial with sample drivers. The README does not present it as complete robot firmware and gives no build or flash commands, wiring or pin map.
- The documentation and Wiki are under CC BY-NC 4.0. The README also rules out commercial training, paid courses and other commercial use. It does not say separately which terms cover the example code.
- The README is in Chinese. It points PnX members to an internal knowledge base for the team's own copy.
- The repository was created on 2026-01-30 and last changed on 2026-01-31.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
