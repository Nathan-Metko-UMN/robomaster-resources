# CAN bus study notes for STM32 and VESC motor control (VESC-Driver repo, 2020)

<!-- source: https://github.com/OuyangJunyuan/VESC-Driver -->
<!-- section: embedded/tutorials -->
<!-- about: Study notes on STM32 CAN with HAL code, VESC extended-ID and duty-cycle format, and fixes for common CAN bugs. -->

Personal study notes (37 pages, dated March 2020) from the VESC-Driver repository, which lets an STM32 command VESC brushless ESCs over CAN or UART. They cover CAN basics, the STM32 bxCAN peripheral, CubeMX and HAL setup, how VESC firmware reads CAN frames, and bugs the author hit.

[Chinese PDF](https://raw.githubusercontent.com/OuyangJunyuan/VESC-Driver/master/note/can%E6%80%BB%E7%BA%BF%E5%AD%A6%E4%B9%A0.pdf) · [Repo](https://github.com/OuyangJunyuan/VESC-Driver) · 37 pages

## Key points

- VESC addressing: frames use 29-bit extended IDs. The low 8 bits hold the controller ID (0-254, with 255 addressing every VESC) and the bits above them hold the command number.
- VESC firmware as read by the author defaults to 500 kbit/s, while the M2006 motor's CAN runs at 1 Mbit/s. The author wanted to move the VESC to 1 Mbit/s so the rates match.
- Duty cycle is sent as an integer scaled by 100000, so 0.2 is 20000 (0x4E20). The payload that worked was 00 00 4E 20 00 00 00 00.
- Wrong byte order is dangerous: 20 4E in the first two bytes overflowed to full duty and the motor ran flat out. With 4E 20 in the last two bytes, the motor did not turn and no CAN error appeared.
- The author blames HAL byte ordering for this. A simpler reading, ours, is that VESC takes the first four bytes as a big-endian 32-bit integer.
- Bit rate = APB1 clock / prescaler / (1 + S1 + S2). Example: 36 MHz, prescaler 3, S1 = 8, S2 = 3 gives 1 Mbit/s. CubeMX takes the real values, while raw registers store each value minus one.
- HAL order: initialize CAN, configure the filter, start CAN, then enable the FIFO0 message-pending interrupt. An all-zero ID and mask accepts every frame. Sample code is included.
- HardFault on an STM32F103: the last argument of HAL_CAN_AddTxMessage is a pointer where HAL writes the mailbox used. Pass the address of your own variable, not a mailbox constant cast to a pointer.
- If CAN initialization fails, check that the transceiver is connected and powered at the right voltage (3.3 V or 5 V), or pull the pin up.
- Back-to-back sends in a loop can fail, so the author adds a short delay. If the mailboxes stay full, read the ESR register and check CANH/CANL, RX/TX and the termination resistors for wiring faults.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | CAN physical layer, signal levels, bit timing |
| 4-5 | Synchronization and frame format |
| 5-8 | STM32 bxCAN registers, modes and transmit mailboxes |
| 9-13 | Receive FIFOs, ID filters and filter priority |
| 14-15 | Error handling, bus-off recovery, interrupts |
| 15-17 | CubeMX settings |
| 17-21 | HAL CAN data structures |
| 22-25 | HAL setup, sending and receiving |
| 25-33 | How VESC firmware sends, receives and decodes CAN frames |
| 33-35 | Bit rate formula and code template |
| 35-37 | Errors the author hit and fixes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
