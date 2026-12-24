# 100 Classic Hardware Interview Questions with Reference Answers (shared 2015)

<!-- source: https://bbs.robomaster.com/article/1130 -->
<!-- section: electrical/design-skills -->
<!-- about: General electronics Q&A sheet of 100 interview questions covering decoupling, PCB routing, impedance, level shifting, power input protection and fault finding. -->

A general electronics question-and-answer sheet, author not stated, shared in a 2015 forum post of circuit design material. It is not about RoboMaster robots and uses no competition rules. The part and vendor lists date from 2015 or earlier, so check them before buying.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/20/210039e8wyh8nllv5oba0k.attach/%E7%A1%AC%E4%BB%B6%E7%BB%8F%E5%85%B8%E9%9D%A2%E8%AF%95100%E9%A2%98%EF%BC%88%E9%99%84%E5%8F%82%E8%80%83%E7%AD%94%E6%A1%88%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/1130) · 16 pages · not stated

## Key points

- Decoupling: a 0.1 uF chip capacitor with about 5 nH of series inductance resonates near 7.1 MHz, so it is used for noise below roughly 10 MHz. Above resonance it acts as an inductor. Supplies pair a large electrolytic (e.g. 220 uF) with 0.1 uF to cover both low and high frequencies.
- Differential pairs: if you cannot keep both equal length and equal spacing, put length first. Mismatch shifts the crossing point and adds common-mode noise and EMI, while small spacing changes usually move impedance by under 10%.
- Impedance targets given: 50-60 ohm for general high-frequency lines, 75 ohm for video, 90 ohm differential for USB, 100 ohm for Ethernet, 120 ohm for CAN, RS422 and RS485.
- Series termination: resistor = line impedance minus driver output impedance. A 50 ohm line with a 10-20 ohm driver needs 30-40 ohm, so 33 ohm is the standard pick.
- Power input example: series Schottky diode for reverse polarity, resettable PTC fuse, pi filter (two 0.1 uF capacitors and a 60 ohm at 100 MHz bead), 22 uF tantalum and an 18 V Zener. The Zener goes after the fuse because Zeners usually fail short.
- I2C level shifting between 3.3 V and 5 V: one NMOS plus pull-ups per line works in both directions. The answer walks through each direction, including how the body diode starts conduction when the 5 V side pulls low.
- Finding BGA solder faults: use a multimeter in diode mode, positive lead on ground and negative on the signal pad. An open pad reads as if nothing is connected; shorted signals read lower than normal because several protection diodes are in parallel.
- Grounding: do not route high-frequency signals across a gap in the reference plane, as this causes ringing and radiation. In one case an open copper ring on the top layer acted as an antenna at 22.894 MHz; remove it or add ground vias every 1-2 cm.
- ESD parts: check working voltage, clamping voltage and equivalent capacitance. If a clock line stops working once the part is fitted, its capacitance is probably too high for that signal frequency.
- Crystal load: load capacitance is the two capacitors in series plus stray. Two 30 pF capacitors with 5 pF stray give 20 pF, so the fitted capacitors must be larger than the rated load value.
- Buzzers: a magnetic buzzer has a coil and needs a flyback diode to protect the driving transistor; a piezo buzzer does not. Active buzzers have a fixed internal oscillator, so they cannot play audio.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Component brands, package sizes, tolerances, protection parts, common part numbers, LDO vs DC-DC |
| 3 | Amplifier types, filters, serial interfaces, crosstalk and ringing |
| 3-4 | Controlled impedance, differential routing, ground planes, vias, PCB software |
| 4-5 | Oscilloscope ratings, crystals, ESD part choice, audio amplifier classes |
| 5-6 | Capacitor resonance and supply filtering |
| 6-7 | Logic gate circuits, crystal load capacitance, transistor bias calculations |
| 7-8 | Two-way I2C level shifter |
| 8-9 | BGA fault finding, speakers and buzzer drivers |
| 9 | Setup and hold time, series termination |
| 10-12 | Drawing exercises: rectifier, EMI filter, flyback snubber, op-amp circuits |
| 12-13 | PCB layer stack, linear regulator, Buck and Boost circuits |
| 13-14 | Regulator feedback parts and constant-current LED backlight driver |
| 14-15 | Counter timing analysis |
| 15 | DC power input protection, part by part |
| 15-16 | Ground copper that radiates, and how to fix it |
| 16 | Datasheet translation exercises, source text in English |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
