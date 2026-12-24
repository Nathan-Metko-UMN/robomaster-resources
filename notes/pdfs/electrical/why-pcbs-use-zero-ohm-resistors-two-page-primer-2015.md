# Why PCBs use zero-ohm resistors: two-page primer (2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Two-page primer on why boards use 0 ohm resistors: joining grounds, return paths, configuration, debugging and current measurement. -->

Two-page general electronics note, dated 2015, listing reasons to place 0 ohm resistors on a board. Its text carries EDA365 forum watermarks and it was shared in a RoboMaster post of circuit design material. Author not stated. It is not tied to any robot, season or rule set.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210032p1o661qyvq2vr9o9.attach/%E9%9B%B6%E6%AC%A7%E5%A7%86%E7%94%B5%E9%98%BB%E7%9A%84%E4%BD%9C%E7%94%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 2 pages

## Key points

- Ground joining: keep analog and digital ground as separate nets and join them at one point through a 0 ohm part. This also makes large copper pours easier to manage in layout.
- The note prefers 0 ohm over the other ways to join grounds: a bead only suppresses noise near one frequency, a capacitor blocks DC and leaves a floating ground, and an inductor is bulky with stray parameters.
- Split planes: a signal crossing a gap in the ground plane loses its short return path and forms a large loop. A 0 ohm part bridging the gap restores a shorter return and cuts interference.
- Configuration: soldered 0 ohm parts can set addresses or select functions in place of jumpers or DIP switches. Users cannot change them by accident, and empty jumper pins can act as antennas at high frequency.
- Debugging: reserve a series position when the final value is unknown, such as in a matching circuit. Fit 0 ohm first, then swap in the tuned value.
- Current measurement: remove the 0 ohm part feeding a circuit block and connect an ammeter across the gap to read that block's current draw.
- Fuse use: it can blow before a PCB trace does, but the note advises against this and calls it a cost-saving compromise. Parts are sold by power rating, for example 1/8 W and 1/4 W.
- Routing: it can serve as a jumper over another trace when a route will not fit. The note says it has less parasitic inductance than a via and does not cut into the ground plane.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Main uses, joining analog and digital ground, bridging split planes, configuration |
| 1-2 | Other uses: debugging, routing, EMC, current measurement, single-point grounding |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
