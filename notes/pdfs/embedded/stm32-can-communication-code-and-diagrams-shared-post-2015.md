# STM32 CAN Communication: Code and Diagrams (shared post, 2015)

<!-- source: https://bbs.robomaster.com/article/110 -->
<!-- section: embedded/tutorials -->
<!-- about: Short 2015 beginner tutorial on STM32 CAN: bus levels, interrupt setup, ID filters, frame format and a two-board send test. -->

A 6-page beginner walkthrough of CAN on an STM32 Cortex-M3 chip with a TJA1050 transceiver, shared as a forum post dated 2015-02-27. The team is not stated. It uses the old Standard Peripheral Library style, so treat the code as background, not a template.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/28/005224jhglhcyizfgafh9a.attach/STM32%E7%9A%84CAN%E9%80%9A%E4%BF%A1%E5%AE%9E%E7%8E%B0%EF%BC%88%E4%BB%A3%E7%A0%81%20%E5%9B%BE%E7%A4%BA%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/110) · 6 pages

## Key points

- Bus levels: a dominant bit (logic 0) shows about 2 V between CANH and CANL. A recessive bit (logic 1) has both lines near 2.5 V with no difference.
- Setup is split into four steps: GPIO (pins PB8/PB9), interrupt controller, CAN mode, and acceptance filter. Only the interrupt function is printed in full in the text.
- The receive interrupt is CAN1 RX0, which shares its vector with low-priority USB on this chip. It is set to preemption priority 0 and subpriority 0 under priority group 1.
- The author describes the M3 CAN block as three transmit mailboxes, 14 acceptance filters and two receive FIFOs. The example receives through FIFO 0.
- Filters work in two modes: list mode accepts only exact ID matches, like a whitelist, while mask mode compares only selected ID bits, like a keyword search.
- Frame basics covered: standard versus extended IDs (extended is 11+18 = 29 bits), the IDE bit that tells them apart, CRC, and arbitration, where the node pulling the line low wins the bus.
- The demo sends the text ABCD from one board to another. Both use the same CAN setup, the receiving board is powered first, and wiring is CANH to CANH and CANL to CANL, never crossed.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Transceiver, bus levels, top-level setup function |
| 2 | Receive interrupt setup code |
| 3 | Mailboxes, filters and FIFOs |
| 4 | Filter modes and what a frame is |
| 5 | Frame fields, arbitration, sending a message |
| 6 | Receiving board and wiring notes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
