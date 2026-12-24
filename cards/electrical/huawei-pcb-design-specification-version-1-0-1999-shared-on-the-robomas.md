# Huawei PCB Design Specification, Version 1.0 (1999), shared on the RoboMaster forum

<!-- source: https://bbs.robomaster.com/article/5303 -->
<!-- section: electrical/design-skills -->
<!-- about: Huawei's 1999 internal PCB design rules: placement, trace current, clearances, vias, grounding, crosstalk and a pre-release checklist. -->

Huawei's internal PCB design standard from 1999, covering layout, routing, vias, planes and self-checks. It was shared on the RoboMaster forum in 2019 and is not about any robot. The process limits are dated, and the simulation sections are empty placeholders.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201901/10/101438kx3q5kxyk0w0yvoo.attach/%E5%8D%8E%E4%B8%BApcb%E5%B8%83%E7%BA%BF.pdf) · [Forum post](https://bbs.robomaster.com/article/5303) · 25 pages

## Key points

- Trace current at a 10 °C rise: a 1 mm trace carries about 2.3 A on 35 um (1 oz) copper and 3.2 A on 70 um (2 oz). A 2.5 mm trace carries 4.5 A and 6.0 A. For high-current copper areas, use only half of the table value.
- Placement order: big and difficult parts first, following the main signal flow. Keep high-voltage, high-current circuits away from weak signals, analog away from digital, and heat-sensitive parts away from hot ones.
- Spacing: over 5 mm from a BGA to its neighbors, over 0.7 mm between other surface-mount parts, and over 2 mm from surface-mount pads to through-hole parts. Keep 5 mm clear around press-fit connectors.
- Put decoupling capacitors next to the IC power pins with the shortest possible loop. On two-layer boards, route current through the filter capacitor before it reaches the chip; capacitor position matters much more there than on multilayer boards.
- Series matching resistors belong at the driver end, normally within 500 mil. With several loads, put the termination at the farthest load. Treat a trace as a transmission line once its delay exceeds 1/4 of the signal rise or fall time.
- Keep each signal and its return path in a small loop, and do not let plane splits break the return path. Split width is 50 mil when the supplies differ by more than 12 V, otherwise 20-25 mil.
- Crosstalk: spacing trace centers at 3 times the trace width (3W) keeps about 70% of the field from interfering; 10W gives 98%. Route adjacent layers at right angles.
- Use a multilayer board once the clock reaches 5 MHz or rise time is under 5 ns. If cost forces two layers, keep one side as a full ground plane.
- Vias: keep board thickness to hole diameter below 5-8. For a 1.6 mm board the listed minimum hole is 12 mil, with a 25 mil pad. These are 1999 limits, so check your board house's current ones.
- Self-check before ordering: no signals under crystals, transformers, optocouplers or power modules; no floating trace ends or isolated copper; no silkscreen on pads; correct ground splits and single-point ground; review the Gerber files in CAM350.

## Where to look

| Pages | Topic |
|---|---|
| 6 | Inputs needed before starting, and planning |
| 7-8 | Board setup and component placement rules |
| 9 | Layer count by pin density, layer order |
| 9-10 | Trace width and current table |
| 10-11 | Clearance and creepage distances by voltage |
| 11-12 | Via, pad and test hole sizes; plane splits |
| 12-13 | Routing priority and autorouting |
| 13-20 | Twenty routing rules: loops, crosstalk, matching, decoupling, 3W, 20H |
| 20-21 | In-circuit test points and board markings |
| 21-22 | Self-check list before release |
| 23-24 | Impedance formulas and FR-4 rules of thumb |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
