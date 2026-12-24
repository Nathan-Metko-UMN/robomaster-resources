# Complete Guide to Sensorless BLDC ESC Design (2010 hobby guide, shared 2015)

<!-- source: https://bbs.robomaster.com/article/1691 -->
<!-- section: electrical/motor-drivers -->
<!-- about: 2010 guide to sensorless brushless ESC design: motor theory, MOSFET choice, zero-crossing detection, startup and MikroKopter BL-Ctrl firmware explained. -->

A 97-page guide to building a sensorless brushless ESC, written in July 2010 by a quadcopter hobbyist and shared on the RoboMaster forum in 2015. It dissects the German MikroKopter BL-Ctrl ESC (boards V1.1 and V1.2, firmware V0.41, ATmega8). Not robot-specific; it covers six-step drive only, not FOC.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/18/105223muez4qjxmezebiag.attach/%E6%97%A0%E6%84%9F%E6%97%A0%E5%88%B7%E7%9B%B4%E6%B5%81%E7%94%B5%E6%9C%BA%E4%B9%8B%E7%94%B5%E8%B0%83%E8%AE%BE%E8%AE%A1%E5%85%A8%E6%94%BB%E7%95%A5.pdf) · [Forum post](https://bbs.robomaster.com/article/1691) · 97 pages · Not stated

## Key points

- Commutation depends only on rotor position, never on speed. Without Hall sensors, position comes from the undriven phase: its back-EMF crosses the motor midpoint voltage 30 electrical degrees into each 60-degree step.
- The textbook method waits another 30 degrees after the zero crossing before switching. BL-Ctrl switches at once, which is simpler and costs a little efficiency; the author says the loss is small on motors with many pole pairs.
- The author cut open a 2212-size, 1000 KV, 12-slot 14-pole outrunner to trace its windings. With 7 pole pairs, one electrical cycle is 51.43 mechanical degrees and each commutation step is 8.57 degrees.
- The high side uses P-channel MOSFETs because an N-channel part there would need about 15 V on its gate from a 12 V supply. The alternative is six N-channel parts with a bootstrap circuit.
- MOSFETs changed from FDD6637/IRLR7843 (V1.1) to IRFR5305/IRFR1205 (V1.2). The new pair has higher voltage ratings and mostly lower capacitance but far higher on-resistance: 27 vs 2.6 milliohm on the N side. The author advises the V1.2 parts because forum users reported many fake FDD6637s.
- Gate parts are explained one by one. The 100 ohm series resistor damps ringing, limits a gate-charge peak estimated at 0.85 A, and slows turn-off to protect the MOSFET. Too large a high-side pull-up slows switching.
- The current shunt is just a snaking PCB trace: about 4.5 cm long, 2 mm wide, 35 um copper, or roughly 0.011 ohm. The firmware limit value of 200 stands for about 20 A; the V1.2 board uses 130.
- One comparator, switched between the three phases, detects every zero crossing. After each commutation, winding inductance creates a brief false crossing; the interrupt code rechecks the level to reject it and loops so a noisy real crossing is not missed.
- Startup is open loop: hold one phase pair for 30 ms, then step through the phases, each step 14/15 as long as the last, for about 32 steps. It aborts above 12 A in the pre-check or 6 A during the ramp. The author's derivation of this curve is unfinished.
- The power-on self-test checks each MOSFET for shorts and conduction, then blinks a fault code. The startup tones come from repeating the conduction test quickly: for the phase A high-side MOSFET, about 5 kHz for 25 ms.
- Speed commands arrive by PPM (1 to 2 ms pulse at 50 Hz), I2C or serial. PWM runs at 16 kHz. If I2C commands stop for 500 ms, the output ramps down to zero.
- The firmware has no closed-loop speed control. The author derives a first-order motor model and suggests correcting whole-vehicle attitude instead, while saying this conclusion may be wrong.

## Where to look

| Pages | Topic |
|---|---|
| 5-16 | Motor basics, inrunner and outrunner windings, KV |
| 17-22 | Torque analysis, trapezoidal vs sinusoidal motors |
| 22-32 | Zero crossing, commutation timing, PWM speed control |
| 33-38 | Battery sensing, bridge circuit, N and P MOSFETs |
| 39-46 | MOSFET selection with datasheet comparisons |
| 46-48 | Gate and pull-up resistor roles |
| 48-51 | Current shunt calculation and filtering |
| 52-54 | Zero-crossing circuit, prototype building, safety |
| 55-59 | Firmware: current sensing, timers, PWM |
| 59-65 | Firmware: commutation and false-crossing rejection |
| 66-71 | Sensorless startup code and theory |
| 71-74 | MOSFET self-test and motor tones |
| 75-79 | PPM, I2C and serial commands |
| 80-88 | Variable tables with German names explained, main loop |
| 89-90 | Motor transfer function and control discussion |
| 91-97 | Schematics (BL-Ctrl V1.1, V1.2, Phoenix 25A) and old links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
