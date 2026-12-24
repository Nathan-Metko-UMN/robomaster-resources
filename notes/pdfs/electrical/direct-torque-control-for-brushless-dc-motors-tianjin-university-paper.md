# Direct Torque Control for Brushless DC Motors (Tianjin University paper, 2008)

<!-- source: https://bbs.robomaster.com/article/1028 -->
<!-- section: electrical/motor-drivers -->
<!-- about: 2008 Tianjin University paper on reducing brushless DC motor torque ripple with direct torque control, using Hall sensors instead of a flux observer. -->

A 6-page academic paper from Tianjin University, printed in Proceedings of the CSEE in February 2008 and shared on the RoboMaster forum in 2015. It cuts torque ripple in a Hall-sensor brushless DC motor with direct torque control (DTC). It is not about a RoboMaster robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201509/28/165022neu557buuyuv1eeb.attach/%E6%B0%B8%E7%A3%81%E6%97%A0%E5%88%B7%E7%9B%B4%E6%B5%81%E7%94%B5%E6%9C%BA%E7%9B%B4%E6%8E%A5%E8%BD%AC%E7%9F%A9%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1028) · 6 pages · Tianjin University (paper authors, not a RoboMaster team)

## Key points

- Main idea: the Hall sensors already pick voltage vectors that trace a hexagonal stator flux, so the flux observer of normal DTC can be dropped. Only a torque loop remains, which simplifies the controller.
- Drive scheme: two transistors conduct at a time, with a commutation every 60 electrical degrees. Six-bit codes name the six active vectors, and the only zero vector is all transistors off. Lookup tables map Hall states to vectors for both directions.
- Torque loop: a two-level hysteresis regulator applies the Hall-selected vector when torque falls below the band and the zero vector when it rises above. The band width sets the allowed ripple.
- Torque estimate: back-EMF is computed from terminal voltages, neutral voltage, phase currents, resistance and inductance, then combined with speed. If the motor has no neutral wire, a balanced Y load across the terminals imitates one.
- Speed loop: a PI controller outputs the torque command, limited to between 0 and a set maximum (0.8 N·m in the tests). The motor therefore starts at the maximum commanded torque.
- Test motor: 36 V, 3600 r/min, 0.4 N·m rated, 4 pole pairs, 0.66 ohm phase resistance, 0.14 mH effective inductance, 0.067 V/(rad/s) EMF constant. All control ran in software on a TI MSP430F149.
- Tests at 3600 r/min compared no control algorithm with DTC at 0.3 N·m load, using a 0.02 N·m tolerance. A load step from 0.1 to 0.4 N·m was also run. The authors report lower ripple and very fast response, but give plots and no ripple percentage.
- Limits for reuse: the paper gives no source code, schematic, switching frequency or loop timing, and it does not compare DTC with field-oriented control. Treat it as theory for a custom ESC, not a build guide.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract, background and earlier ripple-reduction methods |
| 2 | Flux plot, motor equations and voltage vector diagram |
| 3 | Hall-to-vector tables for both directions, torque estimation, hysteresis regulator |
| 4 | Control block diagram, simulation results, hardware diagram |
| 5 | Test motor parameters, measured torque plots, conclusion |
| 5-6 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
