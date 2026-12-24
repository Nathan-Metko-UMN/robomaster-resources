# Engineer custom controller sender: six absolute encoders over USART6 (2025 season)

<!-- source: https://github.com/joyful-jogo/joyful-jogo-Season-25_Engineering-Robot_Custom-Controller -->
<!-- section: embedded/engineer-control -->
<!-- about: Engineer custom controller sender that reads six Brett absolute encoders and sends arm joint angles over wired USART6 to an STM32; three zipped versions, no CRC yet. -->

Sender program for a custom controller that drives the engineer robot's arm. It reads six Brett absolute encoders, one per arm joint, and sends the angles over wired USART6 to an STM32. Published by GitHub user joyful-jogo, who reports it was used on a real robot. The receiver side is not described as included.

[Repository](https://github.com/joyful-jogo/joyful-jogo-Season-25_Engineering-Robot_Custom-Controller) · 2025 · license: not stated · last change 2026-01-02

## What you need

- DJI Type A board (README gives the chip as stm32h427)
- 6 Brett absolute encoders, one per arm joint
- Wired serial link on USART6
- Separate STM32 embedded controller on the arm to receive the data

## Build and run

1. Unzip `use_custroller.zip`, the version the author mainly uses.
2. Connect the six Brett encoders to the sender board.
3. Wire the sender to USART6 on the arm's STM32.
4. Run the sender program, then have the STM32 receive and parse the angles for arm control.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/joyful-jogo/joyful-jogo-Season-25_Engineering-Robot_Custom-Controller/blob/main/README.md) | Chinese overview: system role, the three versions, status and short usage steps |
| [`use_custroller.zip`](https://github.com/joyful-jogo/joyful-jogo-Season-25_Engineering-Robot_Custom-Controller/blob/main/use_custroller.zip) | Main version: reads six encoders and sends angles over USART6; reported in use on a real engineer |
| [`use_custrollere.zip`](https://github.com/joyful-jogo/joyful-jogo-Season-25_Engineering-Robot_Custom-Controller/blob/main/use_custrollere.zip) | Functionally equivalent sender, used mainly for debugging and other experiments |
| [`use_custroller_VTM.zip`](https://github.com/joyful-jogo/joyful-jogo-Season-25_Engineering-Robot_Custom-Controller/blob/main/use_custroller_VTM.zip) | Sender using the older referee system protocol format; not the main maintained version |

## Good to know

- All code is inside three zip files, so it cannot be browsed on GitHub. This note is based on the README and file list only; the archives were not opened.
- The README calls the sender an onboard computer program but also lists a DJI Type A board as its hardware. It is probably board firmware; check the project files to confirm.
- The chip is written as stm32h427, which looks like a typo for STM32F427. Check the target chip in the project before flashing.
- No CRC check yet. The README lists CRC, a more robust data frame, integration with CAN motor control and switching between controller modes as future work.
- The README says the data frame is custom but does not give its layout, baud rate or send rate. You need the source to write a matching receiver.
- Not stated: toolchain, build and flash steps, encoder model and wiring, encoder zeroing, and the controller's mechanical design.
- The author reports that encoder reading, the USART6 link and STM32 parsing all work, but gives no latency, accuracy or error-rate figures.
- No license is stated. The repository was created and last changed on 2026-01-02, and no team is named.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
