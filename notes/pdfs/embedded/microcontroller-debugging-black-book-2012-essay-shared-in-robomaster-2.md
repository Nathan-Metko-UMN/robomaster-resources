# Microcontroller Debugging "Black Book" (2012 essay, shared in RoboMaster 2016)

<!-- source: https://bbs.robomaster.com/article/2479 -->
<!-- section: embedded/tutorials -->
<!-- about: General guide to debugging microcontroller programs, with worked cases on timing bugs, intermittent faults and proving a fix. -->

A general guide to finding bugs in microcontroller programs, written in 2012 by an industry engineer and shared on the RoboMaster forum in April 2016. It covers no robot and no RoboMaster code. Examples use 8-bit chips such as the 8051, but the method still applies.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201604/21/200921okf22ky2iizy2xo1.attach/%E7%A8%8B%E5%BA%8F%E8%B0%83%E8%AF%95%E9%BB%91%E5%AE%9D%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/2479) · 22 pages · 2016

## Key points

- Build and test one module at a time. For a clock that ran at 1.04 s instead of 1 s, the author first toggles a pin in the bare timer interrupt (1 ms period gives a 2 ms square wave), checks it on a scope, then adds the software counter, then the display.
- Hard faults are always present. Soft faults appear only under certain conditions, often from marginal timing, voltage, signal level or heat. Swapping a part and seeing the fault vanish does not prove that part was the cause.
- Example of a misdiagnosis: technicians replaced card sockets for years on a reader that failed to detect cards. The real cause was a card reset time in software shorter than the datasheet minimum.
- Rough guide: a fault on only a few units, or one that changes with temperature or voltage, suggests hardware. A fault on nearly all units suggests software. Exception: code that ran only on the old prototype relied on data in its EEPROM, while new chips were blank (0xFF).
- Confirm a fix three ways: putting the bug back brings the symptom back, you can trace each step from bug to symptom, and no observed symptom contradicts the explanation. If one does, suspect a second bug.
- For a rare fault (about 1% of power-ups), the team took 10 units known to fail, added a pull-down resistor to a floating enable pin on 5, and had the production line test all 10 without knowing which were modified. Only the 5 unmodified units failed.
- Standard search methods: swap parts or software modules between good and bad systems, isolate a module with simple known data, and check each module's inputs and outputs. A hard-coded display value of 12, for example, separates a display bug from a sensor bug.
- Modules that pass alone but fail together suggest a timing bug. In the serial port example, a send inside the receive interrupt clears the transmit-done flag that the main code is polling, so the main code waits forever.
- To test for a timing bug, insert a short delay such as 1 ms between two suspect functions and see if the symptom moves or disappears. This works well for timer-driven faults and poorly for faults triggered by external events.
- When a system hangs, do not power-cycle it at once. Keep it in the hung state, record what happened before the hang and log the pin levels. For intermittent faults, monitor suspect variables in code and signal with a buzzer or screen message.
- Chips and compilers have bugs too, so read the latest errata. In one case, adding a single harmless instruction crashed an 8051 program because the Keil assembler turned a generic CALL into a wrong-range call without a warning.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Preface, audience and author's reuse terms |
| 2-4 | Sequential and interrupt programs, modular design |
| 4-8 | Worked example: inaccurate 1 s timer, testing by module, comments |
| 8-9 | Hard and soft faults, card reader case |
| 10-11 | Telling hardware from software faults, EEPROM case |
| 11-13 | How to reason from symptoms to a bug |
| 13-14 | Collecting evidence: temperature display example |
| 14-15 | Confirming that you found the real bug |
| 15-16 | Blind test for a rare 1% fault |
| 16-18 | Swapping, module isolation, input and output checks |
| 18-21 | Timing bugs, shared flags, delay insertion |
| 21 | Trapping intermittent faults and hangs |
| 21-22 | Chip and compiler bugs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
