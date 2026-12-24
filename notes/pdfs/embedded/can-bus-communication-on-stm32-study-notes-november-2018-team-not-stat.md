# CAN Bus Communication on STM32: study notes, November 2018 (team not stated)

<!-- source: https://bbs.robomaster.com/article/4989 -->
<!-- section: embedded/tutorials -->
<!-- about: Short 2018 beginner notes on CAN frames, arbitration, STM32 filters, FIFO handling, baud rate calculation and test modes. -->

Seven pages of beginner notes on the CAN protocol and the STM32 bxCAN peripheral, dated November 2018 and shared in a forum post. The author's team is not stated. It is general CAN theory with no RoboMaster motor or ESC specifics, so rule changes do not affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/04/232631tywxyfofa75wykoo.attach/CAN%E9%80%9A%E4%BF%A1.pdf) · [Forum post](https://bbs.robomaster.com/article/4989) · 7 pages

## Key points

- Signal levels: a dominant bit is logic 0 with about 2.5 V between CAN_H and CAN_L; a recessive bit is logic 1 with 0 V. One node driving dominant sets the whole bus dominant. Each end of the bus needs a 120 ohm terminating resistor to limit reflections.
- A CAN ID sets message priority, not a destination address. If several nodes start together, the ID is compared bit by bit; the losers stop sending and switch to receiving, while the winner continues undisturbed.
- Every node must run at the same bit rate, because one mismatched node emits error signals and disrupts the whole network. A sender that detects an error stops and resends until it succeeds, and a node with a lasting fault can be cut off from the bus.
- Standard frames have 11-bit IDs and extended frames 29-bit IDs. A data frame carries 0 to 8 bytes and is protected by a 15-bit CRC. A receiver confirms a good frame by driving the ACK slot dominant.
- STM32 filters: mask mode accepts a group of IDs, list mode accepts exact IDs. Each filter bank works as one 32-bit or two 16-bit filters, and the two CAN controllers described share 28 filter banks, split through the CAN_FMR register.
- Worked mask example: with F0R1 = 0xFFFF0000 and F0R2 = 0xFF00FF00, only bits 31-24 and 15-8 are checked, so any received image of the form 0xFFxx00xx passes.
- Received frames go into a FIFO three messages deep. Read at least one before it overflows, or messages are lost.
- Bit timing example: a 36 MHz APB1 clock with register values TS1=6, TS2=7 and BRP=4 gives 36000/((7+8+1)*5) = 450 kbps. Each register holds the real value minus one.
- Test modes: silent mode does not transmit, loopback mode transmits and also receives its own frames while ignoring the RX pin, and silent loopback stays entirely internal. Loopback is useful for a self-test.

## Where to look

| Pages | Topic |
|---|---|
| 1 | CAN basics, priority, error handling, signal levels, termination |
| 2-3 | Frame types and data frame fields |
| 3 | Bit timing segments and arbitration |
| 4-5 | STM32 filter banks, mask and list modes, worked example |
| 5-6 | Transmit and receive flow, FIFO overflow |
| 6 | STM32 bit timing and baud rate calculation |
| 6-7 | Silent, loopback and combined test modes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
