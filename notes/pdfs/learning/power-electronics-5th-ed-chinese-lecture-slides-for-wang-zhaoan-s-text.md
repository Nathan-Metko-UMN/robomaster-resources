# Power Electronics (5th ed.): Chinese lecture slides for Wang Zhaoan's textbook

<!-- source: https://bbs.robomaster.com/article/4787 -->
<!-- section: learning/electrical-courses -->
<!-- about: Chinese lecture slides on power electronics: MOSFETs, IGBTs, diodes, rectifiers, inverters and DC-DC converters, with worked examples. -->

Chinese university slides (574 pages) for Wang Zhaoan's textbook, shared in a 2018 RoboMaster resource post. General theory with no robot content. This note is based on pages 1-307 only, some of them shortened; the rest was not reviewed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201808/17/083934vnekywnq9qlww8lx.attach/%E7%94%B5%E5%8A%9B%E7%94%B5%E5%AD%90%E6%8A%80%E6%9C%AF%E8%AF%BE%E4%BB%B6%28%E7%AC%AC5%E7%89%88%29%E3%80%90%E7%8E%8B%E5%85%86%E5%AE%89%E3%80%91.pdf) · [Forum post](https://bbs.robomaster.com/article/4787) · 574 pages

## Key points

- Most useful part for a robotics team: the MOSFET slides (p. 80-88) and the DC-DC converter chapter (from p. 293). These relate to motor drivers, power boards and supercapacitor converters.
- Power MOSFETs are described as the fastest main device type: 10-100 ns switching and over 100 kHz operation. They suit equipment up to about 10 kW; IGBTs take over at medium and high power.
- Gate drive: more than 20 V gate-to-source breaks down the thin oxide layer. Lower driver resistance charges the input capacitance faster and speeds up switching, and drive power rises with frequency.
- MOSFET on-resistance rises with temperature, which helps parallel devices share current. The structure also always includes a parasitic diode in reverse parallel with the switch.
- Diode choice: Schottky parts recover in 10-40 ns with a low forward drop, but mostly suit circuits under 200 V and leak more when hot. Ultrafast recovery diodes are under 100 ns; ordinary rectifier diodes are for below 1 kHz.
- Losses: conduction loss normally dominates in a power device, but switching loss can become the main part at high frequency. Heat sinks are usually needed.
- Buck converter example (p. 301): 200 V input, 20 us on-time in a 50 us period, 10 ohm load with 30 V back-EMF. The result is 80 V and 5 A. Page 302 works through a check for continuous current.
- Boost converter example (p. 306): 50 V input, 25 us on-time in a 40 us period, 20 ohm load. The result is about 133 V and 6.67 A.
- Much of the reviewed half covers thyristors and grid-fed rectifiers (p. 46-64 and 111-241). A RoboMaster team running on batteries can skip most of it.

## Where to look

| Pages | Topic |
|---|---|
| 1-21 | Introduction, history and applications |
| 25-31 | Power device basics, losses and classification |
| 33-45 | Power diodes: recovery, ratings, fast and Schottky types |
| 46-64 | Thyristors |
| 80-88 | Power MOSFETs: structure, switching, ratings |
| 89-98 | IGBTs: behavior, latch-up, safe operating area |
| 104-107 | Wide-bandgap devices (SiC, GaN) and power modules |
| 108-110 | Device comparison and summary |
| 111-241 | Rectifiers, harmonics, power factor, thyristor triggering |
| 242-292 | Inverters: commutation, single-phase, three-phase, multilevel |
| 257-262 | Three-phase voltage-source bridge with worked example |
| 293-303 | DC-DC introduction and buck converter with examples |
| 304-307 | Boost converter with example; reviewed text ends here |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
