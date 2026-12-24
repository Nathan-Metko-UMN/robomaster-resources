# PCB Design Tips: about 100 Questions and Answers (EE Times China editorial, general reference)

<!-- source: https://bbs.robomaster.com/article/131 -->
<!-- section: electrical/design-skills -->
<!-- about: General Chinese Q&A on PCB layout: grounding, differential pairs, filtering, EMC, crosstalk and board bring-up; its trace-current rule is unsafe. -->

A 19-page Q&A on PCB layout, mostly high-speed digital, by the editors of a Chinese electronics trade site (globalsources contact address). It is not a RoboMaster document; it was shared among PCB layout files dated 2015. The theory still helps, but the software advice is from the Protel 99SE and PADS era.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/02/100430bccnucf533vfznjn.attach/PCB%E8%AE%BE%E8%AE%A1%E6%8A%80%E5%B7%A7%E7%99%BE%E9%97%AE.pdf) · [Forum post](https://bbs.robomaster.com/article/131) · 19 pages

## Key points

- Check before use: the last answer says 1 oz copper (about 1.4 mil thick) carries 1 A per 1 mil of trace width. Our note: that is far too optimistic; common practice is nearer 10 mil per amp on outer layers. Size motor and battery traces with an IPC-2221 calculator.
- Differential pairs: match the lengths and keep the spacing constant, because spacing sets the impedance. A resistor equal to the differential impedance usually goes at the receiver. Do not run a ground trace between the lines. Our note: CAN needs 120 ohm at both bus ends; USB needs no added resistor.
- Board bring-up order: first check every supply voltage and any required power-up sequence, then clock frequency and clean edges, then the reset signal. Only after that debug the bus protocol.
- Board-to-board connectors: all current sent to another board returns through ground, so give ground enough pins. Steer large return currents away from sensitive signals by choosing where the low-impedance ground path is.
- Crosstalk: a common trace spacing is twice the trace width. Avoid running traces in the same direction on adjacent layers, which couples worse than neighbors on one layer. Faster edges cause more crosstalk.
- Analog and digital ground: splitting is meant to keep digital noise out of analog circuits, but signals should not cross the gap. One unsplit ground also works if the two areas are placed apart and their traces never cross.
- Supply filtering: LC can do worse than RC when the noise is low frequency and the inductor is too small. RC wastes power in the resistor. Too large an inductor slows the response to sudden load current and raises ripple.
- Low-cost EMC steps: choose parts with slower edges, keep clock sources away from external connectors, put enough decoupling capacitors at power pins, and pull the power plane in from the ground plane edge by 20 times their separation.
- Place the crystal as close to the chip as possible; guard traces alone may not isolate it. For one-way clock lines, use a series resistor at the source, and a clock driver chip when there are several loads.
- Copper pour: keep it whole and avoid unconnected islands, which act as antennas. If the surface layer is crowded with parts and traces, the authors suggest leaving out the pour there.
- Microstrip and stripline impedance formulas are given with their valid ranges, for example microstrip only for a width-to-height ratio of 0.1 to 2.0. A power plane counts as a reference plane, just like ground.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Material choice, differential pairs, crystal placement, test points |
| 3 | Board-to-board grounding, book list, impedance formulas |
| 4-5 | Debug order, high-density routing, LC and RC filters, EMC cost |
| 5-6 | Splitting analog and digital ground, impedance matching, EMI planning |
| 6-7 | EDA tool choice, layer names, RF boards, clock driving |
| 8-9 | Copper pour, return paths, termination types, simulation tools |
| 10-11 | Mixed RF boards, power planes, factory tests, ESD |
| 11-12 | Crosstalk theory, clock harmonics, bus topology |
| 14-15 | Ground types, single-layer boards, floating copper, Protel netlist errors |
| 16-17 | PADS 4-layer setup, layer meanings, two 16-layer stackups compared |
| 18-19 | Noise near an 89C51, pads, power routing, DDR clocks, trace current |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
