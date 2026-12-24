# STM32 UART Link to the Onboard Computer (RM2024 Serial Driver), HKUST ENTERPRIZE, 2024

<!-- source: https://github.com/hkustenterprize/RM2024-SerialDriver-STM32 -->
<!-- section: embedded/drivers -->
<!-- about: HKUST ENTERPRIZE's 2024 STM32 serial driver report: 2 Mbit/s each way over UART DMA, with a lock-free send buffer, CRC-checked frames and a load test. -->

Design report for the STM32 half of HKUST ENTERPRIZE's 2024 serial link between the embedded controller and the onboard computer. It covers settings, buffer design, packet format, unpacking code and a load test. The onboard computer half is a separate repo, hkustenterprize/RM2024-RosComm.

[Chinese PDF](https://raw.githubusercontent.com/hkustenterprize/RM2024-SerialDriver-STM32/main/Doc/serial_driver_MCU_doc.pdf) · [Repo](https://github.com/hkustenterprize/RM2024-SerialDriver-STM32) · 20 pages · ENTERPRIZE, Hong Kong University of Science and Technology (HKUST) · 2024

## Key points

- Why it was built: raising the baud rate on the old module made frames arrive merged or split, so one idle-line interrupt no longer meant one frame. The team's two-headed sentry also needed many message types.
- Claimed result: stable 2 Mbit/s in each direction at once with a CRC error rate under 0.01%. The team says it ran on every robot at the 2024 overseas regional and the repechage.
- UART settings: 2 Mbit/s, 8 data bits, no parity, 2 stop bits, 16x oversampling, single-sample on, no CTS/RTS. TX DMA is in normal mode and RX DMA in circular mode, both byte-aligned.
- Hardware is the team's own STM32F407VE and STM32G473VE boards with a CH343P USB-to-TTL chip. Flow control was dropped because it sometimes hung the chip and gave little speed gain.
- 16x oversampling is preferred because the CH343P and the MCU share no clock, and lower oversampling tolerates less clock mismatch. Single-sample cut CRC errors but raised noise errors; overall it was slightly better on.
- Frame layout: start byte, payload length, message ID (1 byte each), header CRC16, payload, then CRC16 over the whole frame. The header has its own CRC so a corrupt length cannot cause an out-of-bounds read.
- Sending: several tasks share one ring buffer without a mutex. Each reserves space by moving a tail index in a very short critical section, then copies its data. The head index moves only when all nested writes are done.
- Receiving: idle, half-full and full DMA interrupts only update the write index and wake a task. That task unpacks frames, keeps incomplete ones for the next pass, and calls the callback registered for each message ID.
- Recovery: frame or noise errors stop the circular DMA, so an error callback restarts it. A timer also restarts reception when no valid frame has arrived for a set time.
- Load test: four sending tasks on a 170 MHz STM32G473 against an Intel NUC i5 running ROS 2, left for 1.5 hours. The team reports negligible CRC errors, one UART peripheral error and low CPU load near full bandwidth. See pages 19-20 for the figures.
- Admitted gaps: latency was never measured, although the team sometimes felt extra delay while tuning vision. The send API still copies memory twice.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Motivation, features, links to related repos |
| 2-3 | Board, UART and DMA settings with reasons |
| 3-5 | Why plain HAL DMA calls are not enough; ring buffer basics |
| 5-6 | Frame and header format |
| 6-10 | Send side: lock-free multi-writer buffer and code |
| 10-11 | Receive side: circular DMA, callback and task |
| 12-14 | Unpacking algorithm and status codes |
| 14-15 | Error handling and timeout restart |
| 15-19 | Load test setup and test code |
| 19-20 | Results, CPU load, known gaps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
