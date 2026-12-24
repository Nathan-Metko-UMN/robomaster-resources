# Communication_H7: STM32H7 serial communication board firmware for a sentry

<!-- source: https://github.com/unrealmanchen/Communication_H7 -->
<!-- section: embedded/drivers -->
<!-- about: STM32H7 firmware for an 8-UART sentry communication board, with a log tracing up to 70% packet loss to DMA and idle-interrupt handling and describing the ring buffer rewrite. -->

Firmware for a sentry communication board that handles 8 UARTs, including referee system data. The README is a debugging log of packet loss and boot lockups, and of the rewrite that addressed them. The author traced the fault to this board only after arriving in Shenyang. Team and season are not stated.

[Repository](https://github.com/unrealmanchen/Communication_H7) · C · license: not stated · last change 2026-11-09

## What you need

- STM32H7 board (exact chip not in the README; see `Communication_H7.ioc`)
- STM32CubeMX, to open the `.ioc` file
- Keil MDK-ARM, suggested by the `MDK-ARM/` folder
- An RTOS with the CMSIS mailbox API (version not stated)

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/unrealmanchen/Communication_H7/blob/main/readme.md) | Debugging log: receive errors, thread safety, UART start order, transmit redesign, lessons learned |
| [`Communication_H7.ioc`](https://github.com/unrealmanchen/Communication_H7/blob/main/Communication_H7.ioc) | STM32CubeMX project: chip, pins and peripheral setup |
| [`Core/`](https://github.com/unrealmanchen/Communication_H7/tree/main/Core) | CubeMX core code; the README places the `BREAKPOINT` macro in `main.h` here |
| [`app/`](https://github.com/unrealmanchen/Communication_H7/tree/main/app) | Application code; relation to `app_new/` is not explained |
| [`app_new/`](https://github.com/unrealmanchen/Communication_H7/tree/main/app_new) | Application code, by its name probably the rewritten version |
| [`bsp/`](https://github.com/unrealmanchen/Communication_H7/tree/main/bsp) | Board support code, judging by the folder name |
| [`task/`](https://github.com/unrealmanchen/Communication_H7/tree/main/task) | RTOS tasks, judging by the folder name |
| [`MDK-ARM/`](https://github.com/unrealmanchen/Communication_H7/tree/main/MDK-ARM) | Keil project folder |
| Serial stress-test folder (Chinese name) | Serial port stress-test software |
| Word document (Chinese name) | Document on sentry chassis communication |

## Good to know

- Old receive code: DMA double buffering split the data, and the idle interrupt rejoined and parsed it inside the interrupt. Loss was 0.1% with two ports under stress test and up to 70% with many ports at high speed.
- The author's guess for the match failures: dense traffic almost never triggered the idle interrupt, so the length calculation overflowed 32 bits and the error check dropped the whole packet.
- Reading the DMA NDTR register in the transfer-complete interrupt lost about 10% of packets, because DMA has already switched to the other buffer. Use the full buffer length there instead.
- New receive design: interrupts only push bytes into a ring buffer, and a separate thread parses them one at a time with a state machine. The README gives no packet loss figure for the new code.
- Boot lockup: enabling UART DMA requests and the idle interrupt before DMA was running could cause an overrun and hang the board if data was already arriving. The fix sets up DMA and clears the flags first.
- Transmit uses a CMSIS mailbox and a semaphore. The DMA-complete callback starts the next send, which removes the transmit threads and saves stack across 8 ports.
- Globals in the `up_decode` function became local variables, since several threads now call it. The author also advises giving the DMA-complete interrupt a higher priority than the idle interrupt.
- `BREAKPOINT` in `main.h` is a `BKPT #0` instruction. Without a debugger attached it causes a hard fault, so define it as 0 for normal runs.
- No build, flash, wiring or protocol instructions, and no license. The author expects only the receive code to be reused, and urges early integration: early sentry drifting was blamed on navigation but may have come from this board.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
