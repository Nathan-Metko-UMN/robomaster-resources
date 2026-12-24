# Splitting Digital and Analog Ground on Mixed-Signal PCBs (2-page article, 2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Two-page article on why mixed-signal PCBs should usually use one ground plane with separate analog and digital areas, plus A/D converter grounding and a layout checklist. -->

A two-page general PCB design article carrying the header of a Shenyang microcontroller website, shared in a RoboMaster forum post of circuit design material. File date is 2015. It is not about a specific robot or season, and its advice does not depend on competition rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210028x6bi56xwxmkz49iv.attach/elecfans.com%E2%80%94%E6%95%B0%E5%AD%97%E5%9C%B0%E5%92%8C%E6%91%B8%E5%BA%95%E5%88%86%E5%89%B2.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 2 pages

## Key points

- Main advice: keep one continuous ground plane and separate the board into analog and digital areas by placement and routing, instead of cutting the ground.
- Two EMC rules drive this: keep current loops small and use only one reference plane. Large loops radiate like loop antennas, and two separate references can act as a dipole antenna.
- The worst mistake is routing a signal across a ground gap. Its return current must detour through a large loop, which raises radiation, ground inductance and crosstalk. Joining the split grounds only back at the power supply makes the loop very large.
- High-frequency return current flows in the adjacent plane directly under its trace, whether that plane is ground or power. Digital noise therefore reaches analog circuits mainly when a trace is routed through the wrong area.
- If a split is unavoidable, join the grounds at one point and route signals over that bridge. Optocouplers, transformers or differential pairs are the other ways to cross.
- With one A/D converter, a split can work if the grounds join under the chip, the bridge is as wide as the chip and no trace crosses the gap. With many converters (the example is 10), this creates many joins and defeats the split, so use a unified ground.
- Connect a converter's AGND and DGND pins to the same low-impedance ground with the shortest leads. Extra impedance at DGND couples more digital noise into the chip's analog side.
- If unsure, lay out a split board with places for jumpers or 0 ohm resistors less than 1/2 inch apart, then test function and EMC with the grounds split and joined. The article says the unified ground wins in almost every case.
- Power is treated differently: analog and digital supply planes should be split. Signals next to the power layer must not cross that gap; any that must cross belong on a layer next to a large ground plane.
- Split grounds still make sense in three cases: medical devices needing very low leakage current, industrial controllers driving noisy high-power machinery, and boards with special layout constraints.

## Where to look

| Pages | Topic |
|---|---|
| 1 | EMC principles, problems with split grounds, ways to cross a gap, return current paths, case for a unified ground |
| 2 | A/D converter grounding, split versus unified test method, when to split, power planes, 11-item layout checklist |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
