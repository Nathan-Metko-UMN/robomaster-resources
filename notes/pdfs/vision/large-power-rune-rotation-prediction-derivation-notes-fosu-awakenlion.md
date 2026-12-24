# Large power rune rotation prediction: derivation notes, FOSU Awakenlion, 2021

<!-- source: https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource -->
<!-- section: vision/energy-rune -->
<!-- about: Short derivation of the large power rune's lead angle by integrating its sinusoidal speed and aligning the program timer to its phase. -->

Two-page math note from Foshan University's 2021 infantry vision repository. It derives how far the large power rune turns before a projectile arrives. It relies on the rune speed function of its time, so check the current rules before reusing any constants.

[Chinese PDF](https://raw.githubusercontent.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/master/%E5%A4%A7%E8%83%BD%E9%87%8F%E6%9C%BA%E5%85%B3%E6%8E%A8%E5%AF%BC.pdf) · [Repo](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource) · 2 pages · Awakenlion, Foshan University · 2021

## Key points

- The aiming problem is reduced to one quantity: the angle the rune turns during a lead time T. T adds up firing delay, projectile flight time, rune light-up time, gimbal travel time and similar delays.
- The small power rune turns at a fixed speed, so its lead angle is simply speed times T.
- The large power rune's speed follows a sinusoid over time, so the note integrates the speed function between a start and an end time to get the angle turned.
- The integral is rearranged so that a measured angle difference and its time difference give the matching time inside the rune's speed cycle. This is how the program's clock gets aligned with the rune's phase.
- Once aligned, the offset between program timer and cycle time is treated as constant. Current timer value plus offset gives the current cycle time, and integrating over the next T seconds gives the lead angle.
- The equations did not survive in the text we extracted, so open the PDF for the formulas. The extracted text shows no test results, error analysis or handling of noisy angle measurements.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Lead time definition, small rune case, integration of the large rune speed function, phase and timer alignment |
| 2 | Closing statement: angle turned by the large rune after interval T |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
