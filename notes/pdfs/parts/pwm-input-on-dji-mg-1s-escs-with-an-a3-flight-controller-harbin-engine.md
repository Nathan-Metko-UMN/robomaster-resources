# PWM Input on DJI MG-1S ESCs with an A3 Flight Controller (Harbin Engineering University)

<!-- source: https://bbs.robomaster.com/article/114683 -->
<!-- section: parts/escs-boards -->
<!-- about: Untested 3-page guide to downgrading DJI MG-1S drone ESCs through an A3 flight controller so they run on plain PWM. -->

A 3-page illustrated how-to for making DJI MG-1S agricultural drone ESCs accept plain PWM throttle. It was compiled in December 2024 by a member of Harbin Engineering University from a Bilibili video (BV1DoUeYkEEv). The compiler has not tested it and does not promise it works.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/0edaeeecc2f54653b02c1cd713d85d14/MG1S%E7%94%B5%E8%B0%83%E5%88%B7PWM%E4%BF%A1%E5%8F%B7%E9%A9%B1%E5%8A%A8%E6%96%B9%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/114683) · 3 pages · Harbin Engineering University

## Key points

- Core idea: only the oldest MG-1S firmware lets the ESC run from PWM alone. Every other version also needs RS-485 communication, so the ESC must be downgraded.
- Hardware: a DJI A3 flight controller. The source also lists the N3, but the compiler doubts that it works and shows only the A3. A virtual machine is listed for remote flashing, and its snapshot is also used to flash the A3.
- Procedure: use the virtual machine snapshot to put 1S firmware on the A3, wire up the ESCs, then connect DJI Assistant 2 for MG and downgrade to the lowest 1S version offered.
- RS-485 wiring: use the ESC port on the right side of the A3. Pin 2 is 485B and pin 3 is 485A; do not swap them. On the ESC cable, red and yellow are the RS-485 pair.
- PWM wiring: join the two white wires (PWM) together and the two gray wires (GND) together, then plug into any of M1 to M8. Those headers run GND on top, VCC in the middle, PWM at the bottom. Connect as many ESCs as you want to flash.
- Signs of progress: the ESC light blinks during the downgrade and the motor makes a sound when it finishes.
- Gaps: the document assumes you can already flash A3 firmware. Its text gives no firmware version number, snapshot link, or PWM frequency and pulse range.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Untested warning, source video, required hardware |
| 2 | RS-485 and PWM wiring to the A3, firmware downgrade, wire colors |
| 3 | Joining the wire pairs, M1 to M8 ports, summary |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
