# Analog Ground and Digital Ground: two forum posts on mixed-signal PCB grounding (2015 upload)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: Short text on joining analog and digital ground on a PCB: single-point grounding, 0.1 uF decoupling, 0 ohm resistors, and why not to use ferrite beads. -->

Two pages of text, no figures, copied from microcontroller forum posts and shared in a 2015 set of circuit design files. An unnamed author explains how to join digital and analog ground on a PCB, using an MSP430 system as the example. The author calls it personal opinion; it is not tied to a robot or season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210033kwz1v52s8ib8wlln.attach/%E6%A8%A1%E6%8B%9F%E5%9C%B0%E5%92%8C%E6%95%B0%E5%AD%97%E5%9C%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 2 pages

## Key points

- Why separate grounds: digital chips switch constantly and put high-frequency noise on their ground return. If analog circuits share that return path, the noise can enter an amplifier stage and be amplified or cause false operation.
- Recommended layout: place digital and analog circuits in separate areas, gather each type's ground at its own common point, then join both at the power supply ground (single-point grounding).
- Add 0.1 uF decoupling capacitors at the supply pins of digital circuits. Large electrolytic capacitors are too inductive for fast currents; the small capacitor gives a low-impedance path and shunts supply noise to ground.
- A 0 ohm resistor between grounds is electrically just a short. It is there because PCB software allows one name per net, so separately named grounds (AGND, DGND, PGND) need a part to bridge them. A solder joint or jumper does the same job.
- Do not join grounds with a ferrite bead. Its DC resistance creates a voltage difference between the two grounds and spoils the reference. The author keeps beads for filtering between a main supply and a sub-supply.
- Limits: the advice is aimed at more complex mixed-signal boards, and the author says simple test boards do not need this separation. There are no measurements, schematics or layout examples, and high-speed PCB rules are left out.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Digital and analog ground, single-point grounding, 0.1 uF decoupling |
| 1-2 | What a 0 ohm resistor between grounds really does |
| 2 | Why not to join grounds with a ferrite bead; when separation is unnecessary |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
