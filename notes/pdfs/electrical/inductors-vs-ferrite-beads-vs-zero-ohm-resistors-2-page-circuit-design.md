# Inductors vs ferrite beads vs zero-ohm resistors: 2-page circuit design primer (2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Short 2015 primer on choosing between inductors, ferrite beads and 0 ohm resistors, including how to join analog and digital ground. -->

A 2-page text-only primer on when to use an inductor, a ferrite bead or a 0 ohm resistor on a PCB. It is general electronics material shared in a forum post of circuit design files, dated 2015-10-20, with no author or team stated. It does not depend on RoboMaster rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210029btwaa3wuad1uwd31.attach/%E7%94%B5%E6%84%9F%E3%80%81%E7%A3%81%E7%8F%A0%E5%92%8C%E9%9B%B6%E6%AC%A7%E7%94%B5%E9%98%BB%E7%9A%84%E5%8C%BA%E5%88%AB.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 2 pages

## Key points

- Inductors store energy and suit power filters, LC oscillators and low to mid frequency filtering, rarely above 50 MHz. Example given: an ideal 10 mH part is 628 ohm at 10 kHz but about 6.2 Mohm at 100 MHz, so it acts as an open circuit there.
- Ferrite beads turn high-frequency noise into heat. The model is a resistor in parallel with an inductor: low-frequency current takes the inductor, high-frequency current is forced through the resistor.
- The document recommends beads at the supply input of RF circuits, PLLs, oscillators and fast memory such as DDR and SDRAM.
- Analog and digital ground must meet, but not over a large area, or they interfere. Of four ways to join them, the document prefers a 0 ohm resistor: a narrow current path that limits loop current and damps noise at all frequencies.
- Its case against the other ground links: a bead only works well near one noise frequency you must know in advance, a capacitor blocks DC and can leave a ground floating, and an inductor is bulky with many stray parameters.
- If a split ground plane cuts a signal's return path, a 0 ohm resistor across the split gives a shorter return path. This shrinks the loop area and reduces interference in both directions.
- Handy board uses for 0 ohm parts: hold a place for a matching value not yet known, remove one to insert an ammeter and measure a section's current, or hop over a trace when routing is stuck.
- For finished boards it advises soldered 0 ohm links instead of jumpers and DIP switches: users cannot change them by mistake, and empty jumper pins can act as antennas at high frequency.
- Read with care: one passage calls a bead purely reactive at high frequency, which conflicts with its own later (and correct) point that a bead behaves as a resistor there. There are no schematics, part numbers or measurements.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Inductor and ferrite bead behavior, eight uses of 0 ohm resistors, four ways to join analog and digital ground |
| 1-2 | 0 ohm resistor across a split ground plane |
| 2 | Replacing jumpers and DIP switches, other uses, comparison with vias |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
