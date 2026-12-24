# Renesas "Introduction to CAN" guide, Rev. 1.00 (2006), shared on the RoboMaster forum

<!-- source: https://bbs.robomaster.com/article/2341 -->
<!-- section: electrical/communication -->
<!-- about: Renesas beginner guide to classic CAN: wiring, voltage levels, frames, arbitration, error states and bit timing. -->

A 51-page PDF (48 numbered pages) introducing the CAN bus to beginners, by chip maker Renesas, dated February 2006 and shared as a RoboMaster post in 2016. It covers classic CAN only (up to 8 data bytes, 1 Mbps) and has no robot-specific content, code or motor protocols.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/17/193411qe9wotyyuqgy7oub.attach/can%E5%85%A5%E9%97%A8%E6%95%99%E7%A8%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/2341) · 51 pages · Renesas (chip maker, not a RoboMaster team)

## Key points

- High-speed CAN (ISO 11898) runs from 125 kbps to 1 Mbps. The guide lists 40 m maximum bus length at 1 Mbps and at most 30 nodes.
- High-speed CAN is a closed loop on twisted pair with 120 ohm termination (85 to 130 ohm allowed). Low-speed ISO 11519-2 uses an open loop with 2.2 kohm termination and needs different transceiver chips.
- Voltages to expect on a scope for high-speed CAN: both lines near 2.5 V when recessive (logic 1); about 3.5 V on CAN_H and 1.5 V on CAN_L when dominant (logic 0), a 2 V difference.
- Every node on one bus must use the same bit rate. A single node set wrongly sends error signals and disturbs the whole network.
- An ID sets message priority, not a destination address. When nodes start together, they compare IDs bit by bit; a dominant bit wins, and the loser stops sending and switches to receiving.
- A data frame carries 0 to 8 bytes, with an 11-bit standard ID or a 29-bit extended ID. With the same ID, a data frame beats a remote frame, and a standard frame beats an extended one.
- Each node keeps send and receive error counters. Above 127 on either it becomes error passive; above 255 on the send counter it goes bus-off and can neither send nor receive.
- A failed transmission usually adds 8 to the send counter and a good one subtracts 1. A bus-off node returns after seeing 128 runs of 11 recessive bits.
- An ACK error means the sender saw no receiver confirm the frame. The other four error types are bit, stuff, CRC and form errors; the guide tabulates which node detects each one.
- One bit lasts 8 to 25 time quanta, split into sync (1), propagation (1-8), phase 1 (1-8) and phase 2 (2-8). The sample point is at the end of phase 1. A larger jump width tolerates more clock error but lowers speed.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | What CAN is, example networks, bus wiring and main features |
| 9-11 | Error states and error counter rules |
| 12-14 | How CAN maps to the OSI layers |
| 15-19 | ISO 11898 vs ISO 11519-2: voltages, termination, bus length, transceivers |
| 20 | Related standards such as CANopen and DeviceNet |
| 21-30 | Frame types and data frame fields |
| 31-35 | Remote, error and overload frames, and interframe space |
| 36-38 | Arbitration and priority |
| 39 | Bit stuffing |
| 40-42 | Error types and error frame timing |
| 43-44 | Bit timing and sample point |
| 45-48 | Hard sync, resync and their rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
