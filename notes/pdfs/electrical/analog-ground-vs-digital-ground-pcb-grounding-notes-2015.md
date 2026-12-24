# Analog Ground vs Digital Ground: PCB Grounding Notes (2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Short 2015 note on splitting analog and digital ground on a PCB and joining them with a bead, capacitor, inductor or 0 ohm resistor. -->

A 2-page, text-only PCB note dated October 2015 on when to split analog and digital ground and how to rejoin them. Author and team are not stated. It was shared in a forum post of circuit design material and is general electronics advice, not tied to a robot or season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210029bxhdpwctm9izhpi9.attach/%E5%AF%B9%E6%A8%A1%E6%8B%9F%E5%9C%B0%E5%92%8C%E6%95%B0%E5%AD%97%E5%9C%B0%E7%9A%84%E5%86%8D%E8%AE%A4%E8%AF%86.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 2 pages

## Key points

- Why split: digital circuits usually switch at higher frequencies, and their return currents can couple into analog circuits through a shared ground. Splitting keeps each return current in its own area. The author says not every mixed board needs it.
- Sorting parts: class a component by the main chip it serves. A supply feeding a microcontroller counts as digital; one feeding analog circuitry counts as analog. A D/A converter is half and half, so its digital inputs are handled first and the rest goes on the analog side.
- Low-frequency analog: use short, wide ground traces and a single-point ground, and avoid ground loops. This stops blocks from disturbing each other through shared ground impedance.
- High-frequency and digital: ground inductance matters more and single-point grounding lengthens traces, so mix separate and single-point grounding. For high frequency, use wide grounds, fill around signal traces with ground, and form ground loops to cut radiated noise, but keep the loop area small.
- Joining the grounds: with an A/D converter, connect them only there. A ferrite bead suits noise at a known frequency, a capacitor leaves the ground floating at DC, and an inductor is bulky with stray effects. The author favors a 0 ohm resistor, saying it limits loop current and attenuates noise at all frequencies.
- Caution: the text gives no schematics, layouts or measurements, and it is one author's opinion. Check it against current PCB layout guidance and the converter's datasheet before splitting a ground plane.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why and when to split grounds, sorting parts into analog or digital, low- and high-frequency grounding, bead and capacitor links |
| 2 | Drawbacks of inductors and the case for a 0 ohm resistor |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
