# One-Button Ammo Purchase Custom Controller, Capital Normal University PIE, RM2025

<!-- source: https://bbs.robomaster.com/article/803886 -->
<!-- section: mechanical/custom-controller -->
<!-- about: Build report for an STM32 button box that buys 50, 100 or 200 projectiles in one press by sending simulated mouse and key data over RS232. -->

Open-source report by the PIE team on a small battery-powered button box that buys 50, 100 or 200 projectiles with one press. Built for the 2025 season. Its screen coordinates match that season's client, so recheck them, the protocol and the custom controller rules before reuse.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/85cdc2937022495bab4c6203962d4a941756272968200/RoboMaster%E4%B8%80%E9%94%AE%E6%93%8D%E4%BD%9C%E8%87%AA%E5%AE%9A%E4%B9%89%E6%8E%A7%E5%88%B6%E5%99%A8%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.docx) · [Forum post](https://bbs.robomaster.com/article/803886) · PIE, Capital Normal University · 2025

## Key points

- How it works: the box sends simulated key and mouse data to the player client in referee serial protocol frames, command ID 0x0306. One press opens the shop, picks the amount, confirms and closes the shop.
- Hardware: STM32F103C8T6 board, MAX3232 level shifter, 3.7 V lithium polymer cell with a 3.3 V LDO, TP4056 charging over USB-C, and three 16 mm mushroom-head buttons. The team chose an LDO over a switching supply for lower noise.
- Wiring to the operator-room RS232 cable uses three DB9 pins: controller output on pin 2, input on pin 3, ground on pin 5. For PC testing the team strongly recommends an RS232-to-USB cable with FTDI chips, since cheap cables are a common fault source.
- The 0x0306 payload is 8 bytes: 16-bit key value, 12-bit X plus 4-bit left button, 12-bit Y plus 4-bit right button, and 16 reserved bits. Use the bit-field struct in the appendix; the simplified one in the main text has a different layout.
- Published sequence: key value 79 (the O key, small-projectile shop), click (1160, 560) for 50 or (1210, 560) for 100, then (960, 670) and (860, 560) to confirm, then key 79 again. The 200 button clicks the 100 option twice.
- Coordinates must be measured on the operator's PC at the match resolution and display scaling. The team blames nearly all missed clicks on wrong coordinates or a scaling mismatch, and advises checking the shop layout before each match.
- Delay tuning: start near 70 ms per step and shorten it to the lowest value that still works every time. The published code uses 25 ms, which is faster than the 30 Hz limit quoted in its own code comment, so check for lost frames.
- The team claims under 120 ms average from press to completed purchase, against over 1 s by hand. Our count of the 25 ms waits in the published code gives roughly 200 ms or more, so measure it yourself. No test data tables are given.
- Debounce combines an RC filter on each button line with a software delay and edge detection, so one press gives one purchase. If presses repeat, the team suggests raising the software delay from 10 ms to 20 or 30 ms.
- The case is 3D printed in PLA or ABS and closed with brass inserts and M4 countersunk screws. The package holds the base and lid STL files and the PCB; full code is at github.com/sr-wrcr/rm2025--automatic-bullet-exchanger under GPL-3.0.
- The team wants a smaller box and cheaper buttons. Ideas for the next version: low-profile keyboard switches, a smaller MCU package, a PC setup tool, and acting as a USB keyboard and mouse. Revive and remote ammo buttons are not in the published code.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
