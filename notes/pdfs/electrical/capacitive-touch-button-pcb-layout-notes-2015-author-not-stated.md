# Capacitive touch button PCB layout notes (2015, author not stated)

<!-- source: https://bbs.robomaster.com/article/148 -->
<!-- section: electrical/design-skills -->
<!-- about: Short 2015 note with PCB layout rules for capacitive touch buttons: pad size, ground gap, cover layer, trace width and noise. -->

A 5-page general electronics note dated March 2015 on how to lay out capacitive touch buttons as copper pads on a PCB, under a cover layer. No team or robot is named, and it does not rely on any RoboMaster rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/04/112708tug1hxrffm81yfm1.attach/%E7%94%B5%E5%AE%B9%E5%BC%8F%E8%A7%A6%E6%91%B8%E6%8C%89%E9%94%AE%E5%B8%83%E7%BA%BF.pdf) · [Forum post](https://bbs.robomaster.com/article/148) · 5 pages

## Key points

- Principle: the button is just a copper pad. A finger adds body capacitance in parallel with the pad-to-ground capacitance, and the circuit senses it through charge/discharge time, oscillation frequency or pulse width.
- Target a baseline of about 5-10 pF with no finger present. A finger adds only a few pF and varies between people, so too much baseline capacitance hides the touch.
- Pad and ground: make the pad about the size of the finger contact area, with solid ground around it on the same layer at a gap of about 0.5 mm. This raises baseline capacitance but also improves sensitivity.
- Opposite side of the board: less ground under the pad is better for sensitivity, but some helps against noise. The compromise given is hatched ground at 50% copper coverage with minimum line width; reduce it further on thinner boards.
- Cover layer: keep it as thin as possible, use a material with a dielectric constant of 2-8, and leave no air gap between pad and cover. Adhesive such as 3M glue can fill the space.
- Pad traces: keep them short and thin, typically 0.16 mm, and well away from ground and from each other. Do not run them parallel to other signals.
- Noise: keep pads and their traces away from high-current and high-frequency lines, and avoid routing signals directly under a pad.

## Where to look

| Pages | Topic |
|---|---|
| 1 | How touch buttons work and how a press is detected |
| 2 | Capacitance factors and the 5-10 pF baseline |
| 3 | What affects sensitivity: pad, ground gap, cover, board |
| 4 | Layout rules for pads, ground, cover layer and traces |
| 5 | Hatched ground line width |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
