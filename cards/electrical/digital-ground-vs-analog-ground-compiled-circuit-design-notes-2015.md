# Digital Ground vs Analog Ground: compiled circuit design notes (2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Short 2015 primer on separating digital and analog ground on a PCB and joining them with 0 ohm resistors, beads or inductors. -->

A 5-page text compilation, dated 2015-10-20, on why PCB designers separate digital and analog ground and how to rejoin them. Author not stated; it was shared in a forum post of circuit design material. It is general electronics, not tied to a robot or season, and reads like merged forum answers.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210033udtzdyhifjy3tz25.attach/%E6%95%B0%E5%AD%97%E5%9C%B0%E4%B8%8E%E6%A8%A1%E6%8B%9F%E5%9C%B0%E9%97%AE%E9%A2%98.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 5 pages

## Key points

- Core idea: the two grounds disturb each other because they share copper that has resistance. The shared trace shifts the ground level by (digital current + analog current) x trace resistance, so each circuit sees the other's current as an error voltage.
- The same logic applies inside an analog circuit: give high-current and low-current loops separate return paths.
- Sorting nets: references for analog signals, the working supply and Vref count as analog ground; data, address and control logic count as digital ground. Check the datasheet for pins marked AGND and DGND.
- The grounds must still meet, normally at one point. Left unconnected, they float, develop a voltage difference and collect static charge; joined over a large area, they interfere.
- Four ways to join them are compared. A ferrite bead only suppresses noise near a known frequency, a capacitor blocks DC and leaves the ground floating, and an inductor is bulky with stray effects. The text favors a 0 ohm resistor.
- If a signal crosses a split ground plane, its return current must detour around a large loop. A 0 ohm resistor bridging the split gives a shorter return path and less interference.
- Rule of thumb given for 0 ohm resistors: about 1 A for 0603 and 2 A for 0805. They can also replace jumpers and DIP switches, or hold a footprint for a bead or inductor to be fitted later.
- Reading bead ratings: the ohm value is impedance at a stated frequency, usually 100 MHz. The example 2012B601 means 600 ohm at 100 MHz; pick a bead from its impedance curve and your noise frequency.
- Separate routing is recommended but not treated as mandatory: a board that meets its signal requirements without it is acceptable. Digital switching harmonics corrupt ADC readings, and high-precision sigma-delta ADCs may suffer more.
- Caution: the text contradicts itself. One part rejects beads for unknown noise and prefers 0 ohm resistors, while a later part recommends beads where the grounds meet. Check against a current layout guide.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Why shared ground traces cause interference, with an elevator analogy |
| 2 | Telling analog from digital ground; why they must be joined |
| 2-3 | Bead, capacitor, inductor and 0 ohm resistor compared |
| 3-4 | Other uses and current ratings of 0 ohm resistors |
| 4 | Beads versus inductors; how to read bead ratings |
| 5 | Digital switching noise, ADC accuracy and when separate routing is needed |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
