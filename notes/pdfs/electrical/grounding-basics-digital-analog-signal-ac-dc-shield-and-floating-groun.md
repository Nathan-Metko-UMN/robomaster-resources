# Grounding basics: digital, analog, signal, AC, DC, shield and floating grounds (2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Short 2015 primer on ground types, single-point versus multi-point grounding, analog/digital separation, return paths and cable shields. -->

A 4-page general electronics primer on ground types and PCB grounding, in question-and-answer form, dated October 2015. It was shared in a forum post of circuit design material; no author or team is named, and nothing in it is specific to RoboMaster robots.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210031za4o5onf52npggbv.attach/%E6%8E%A5%E5%9C%B0%EF%BC%9A%E6%95%B0%E5%AD%97%E5%9C%B0,%E6%A8%A1%E6%8B%9F%E5%9C%B0,%E4%BF%A1%E5%8F%B7%E5%9C%B0,%E4%BA%A4%E6%B5%81%E5%9C%B0,%E7%9B%B4%E6%B5%81%E5%9C%B0,%E5%B1%8F%E8%94%BD%E5%9C%B0,%E6%B5%AE%E5%9C%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 4 pages

## Key points

- Choosing a scheme by frequency: single-point grounding below 1 MHz, multi-point above 10 MHz, and either one in between. Ground loops are the main problem at low frequency, while ground-wire inductance dominates at high frequency.
- Keep AC supply ground apart from signal ground. Two points on one power ground wire can differ by millivolts to several volts, which swamps low-level sensor signals.
- Analog and digital grounds are normally separated, then joined at one point or through a thin trace, so fast digital switching noise stays out of the analog reference. If the digital ground near the analog part is quiet, they can be merged.
- Return paths: radiated noise grows with loop area, so keep power and signal loops small. Route fast signals next to a continuous ground plane, or beside ground traces, to hold impedance steady.
- Avoid routing high-speed traces across splits between power planes, because the return current must take a long detour. Slow signals can usually cross without trouble.
- For external connectors such as serial or RJ45, the text suggests a separate interface ground tied to signal ground by a thin trace, optionally with a 0 ohm or small resistor. Cable shields go to that interface ground, which must itself be quiet.
- When a low-frequency signal circuit is grounded at one point, ground its cable shield at one point too. Extra shield grounds let noise current flow.
- A fully floating system needs at least 50 megohms of insulation to earth and picks up interference if that insulation degrades. Grounding only the case is more robust but harder to build.
- Ground labels (page 2): the list gives PGND as protective or case ground, but PG as power ground, so check which one a schematic means. AGND is analog ground and DGND is digital ground.
- The last part covers supply pin names (VCC, VDD, VSS, VEE, VPP). Its explanations of the VCC and VDD letters contradict each other, so check pin meanings in the chip datasheet.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Ground types, single-point or multi-point choice, floating and shield grounds |
| 1-2 | Why grounding is needed, definitions, ground label abbreviations |
| 2-3 | Grounding methods, signal return paths, crossing power splits |
| 3 | Analog and digital ground separation, connector grounds, cable shields |
| 3-4 | Supply pin names: VCC, VDD, VSS, VEE, VPP |
| 4 | Ground schematic symbols and how the writer uses them |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
