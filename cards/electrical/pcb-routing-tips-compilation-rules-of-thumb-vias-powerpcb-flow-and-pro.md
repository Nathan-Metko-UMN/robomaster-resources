# PCB Routing Tips Compilation: rules of thumb, vias, PowerPCB flow and Protel 99SE Q&A (2015)

<!-- source: https://bbs.robomaster.com/article/131 -->
<!-- section: electrical/design-skills -->
<!-- about: General PCB layout primer with trace width, grounding, via and autorouting advice, plus dated Protel and PowerPCB software tips. -->

An 18-page anonymous compilation of general PCB layout articles, shared on a forum in March 2015. It is not about any RoboMaster robot. The software parts cover Protel 99SE, Protel DXP and PowerPCB, which are long outdated; the layout and via advice is still usable as basic guidance.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/02/100512h5kjdvj5kijtkzl9.attach/%E8%B6%85%E5%BC%BA%E8%B6%85%E5%85%A8%E5%B8%83%E7%BA%BF%E7%BB%8F%E9%AA%8C%E6%95%99%E7%A8%8B%E5%A4%A7%E5%85%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/131) · 18 pages · not stated

## Key points

- Trace width order is ground > power > signal. Typical values given: signal 0.2-0.3 mm (0.05-0.07 mm at the finest), power 1.2-2.5 mm. These are generic figures, not sized for motor currents, so calculate high-current traces separately.
- On mixed boards, keep digital and analog ground separate inside the board and join them at a single point near the connector. Keep high-frequency signals away from sensitive analog parts. This is the author's approach, not the only one.
- On multilayer boards, if signals do not fit on the signal layers, route the leftovers on the power layer first and touch the ground layer last, so the ground plane stays whole.
- Use thermal-relief (cross-shaped) pads where component legs meet large copper areas. A solid connection is better electrically but needs a stronger iron and tends to cause cold solder joints.
- Via limits: plating becomes unreliable when hole depth exceeds about 6 times the drill diameter, so a 50 mil board allows roughly an 8 mil drill at minimum. Drilling is said to be 30-40% of board fabrication cost.
- Worked via example (50 mil board, 10 mil drill, 20 mil pad): about 0.517 pF and 1.015 nH, or about 3.19 ohm at a 1 ns rise time. Inductance usually hurts more, because it weakens bypass capacitors.
- Via advice: 10/20 mil drill/pad is suggested for 6-10 layer memory module boards, with 8/18 mil for small dense ones. Use larger vias for power and ground, place them right next to the pins, avoid needless layer changes, and add ground vias near signal layer changes.
- Suggested Protel rules for easy fabrication: clearance above 12 mil, trace width above 10 mil, via hole at least 8 mil wider than the trace, and via diameter at least 10 mil larger than the hole.
- Routing order: hand-route critical nets first (fast clocks, main power, BGA), lock them, autoroute the rest, then clean up by hand. If the autorouter stays below 100%, fix the placement or the manual routes.
- Placement: group connected parts, separate digital from analog, put decoupling capacitors close to VCC pins, and leave room for soldering. If possible, buy parts before fixing footprints, then print home-made footprints at 1:1 and compare them with the real part.
- To carry more current on a trace, open the solder mask over it by drawing the shape on the solder mask layer, then add solder on top.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Core routing rules: power and ground, mixed-signal ground, thermal pads, grid, design rule check list |
| 2-4 | Protel basics: rule settings, common footprints, netlist errors, polarity, logic levels, resistor and capacitor codes |
| 4-6 | Autorouting workflow: layer count, constraints, placement, fan-out, critical nets, cleanup |
| 6 | Common Protel schematic and PCB errors |
| 6-8 | Repeat of the routing rules from pages 1-2 (skip) |
| 8-9 | PowerPCB flow: netlist, rules, placement, routing, checks, Gerber output |
| 9-11 | Vias: types, size limits, parasitic capacitance and inductance formulas, high-speed advice |
| 11-16 | Protel 99SE and DXP user questions and answers |
| 16-18 | Basic board layout: grounding order, part orientation, pad spacing, connectors |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
