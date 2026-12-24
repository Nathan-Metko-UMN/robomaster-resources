# PCB Layout and Routing Tips: "100 Questions" Q&A (36 answered, general electronics, 2015)

<!-- source: https://bbs.robomaster.com/article/1239 -->
<!-- section: electrical/design-skills -->
<!-- about: Short 2015 Q&A on general PCB layout: grounding, vias, decoupling, layer count, mixed analog/digital boards and crosstalk. -->

A general PCB layout Q&A dated 2015, shared in a post on board-drawing basics; no team or author is stated. Despite the title it holds only 36 questions, numbered 1-35 with 31 used twice, and Q1-7 are printed twice. It is not RoboMaster-specific, and most answers are one or two lines.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/03/093326z7f8cwt88qhfattq.attach/PCB%EF%BC%88%E5%8D%B0%E5%88%B6%E7%94%B5%E8%B7%AF%E6%9D%BF%EF%BC%89%E5%B8%83%E5%B1%80%E5%B8%83%E7%BA%BF%E6%8A%80%E5%B7%A7%20100%20%E9%97%AE.pdf) · [Forum post](https://bbs.robomaster.com/article/1239) · 6 pages · not stated

## Key points

- Mixed analog/digital boards: place the two circuit types in separate areas so digital return current never flows through analog ground. They do not need separate layers.
- With several ADCs, group them together and join analog and digital ground at a single point beneath them. A spare ferrite bead footprint under the multiplexer lets you move that joining point during debugging.
- For many long signals above 20 MHz, use at least two layers: one for signals and one solid ground, with plenty of vias to ground. This gives controlled impedance, isolation and short return loops.
- Vias are harmless on low-frequency lines but should be kept few on fast ones: at most two for digital signals below 120 MHz. If routing is dense, add layers.
- Decoupling capacitors: more is not automatically better. Put suitable values right at the supply pins, mixing values to filter different noise frequencies.
- Power: size trace width by current and copper thickness, and use a full plane for ground. Separate analog and digital supplies in precision circuits. The document's width formula is garbled, so use a proper trace-width calculator.
- Choose 2, 4 or 6 layers by how fast the CPU exchanges data with external parts, not by CPU clock. Fast buses need an unbroken ground plane and length-matched traces.
- Multilayer checks: no floating ground or power planes, confirm ground vias really reach the ground plane, and add test points on important signals.
- To cut crosstalk, space fast traces apart, avoid long parallel runs and shield with ground copper. For very sensitive analog sections, consider a shielding can.
- Weak spots: the heat question only lists heat sources and gives no layout method, and several answers just say it depends on the application.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Q1-7: high-speed routing, vias, decoupling, ground planes, regulator placement |
| 2-3 | Q1-7 repeated; skip |
| 3 | Q8-12: RF lines, shared supplies, package sizes, layer planning |
| 4 | Q13-19: layer count, trace width, heat, via matching, ADC grounding |
| 5 | Q20-28: analog and digital grounds, power trace width, via limits |
| 6 | Q29-35: interference, multilayer checks, crosstalk, board thickness |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
