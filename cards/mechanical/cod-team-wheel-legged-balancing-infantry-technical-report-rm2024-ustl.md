# COD team wheel-legged balancing infantry technical report, RM2024 (USTL)

<!-- source: https://bbs.robomaster.com/article/9678 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: RM2024 wheel-legged balancing infantry report with a detailed supercapacitor design, test data and fault fixes, plus LQR control, auto-aim and UI code. -->

RM2024 technical report by team COD of University of Science and Technology Liaoning on a wheel-legged balancing infantry: mechanics, supercapacitor board, control, auto-aim and operator UI. This note rests on a partial text extraction, so some mechanical and review details are missing.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202407/04/123802oic43s4cwq5q4bce.attach/%E8%BE%BD%E5%AE%81%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%20COD%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9678) · 63 pages · COD, University of Science and Technology Liaoning · 2024

## Key points

- The supercapacitor board is a bidirectional buck-boost converter on an STM32F334C8T6, chosen around its high-resolution timer (HRTIM). SLM27211 gate drivers switch IRF3205 MOSFETs (55 V, 75 A).
- Current sensing uses an INA240A2 (gain 50) with a 5 milliohm shunt and a 1.65 V midpoint, giving about 6.6 A in each direction. An OPA2350 conditions the voltage signals for the ADC.
- Seven capacitor boards were each calibrated and tested. In 20 min runs at 45 to 125 W chassis limits, temperature rose about 15 to 34 C; the hottest reading was 67.6 C at 125 W.
- Ramp jump tests at a 55 W limit drained the capacitor from 99% to 21-26% per attempt. Only one of four jumps succeeded, although the capacitor worked normally each time.
- Both drive wheel motors tripped protection at power-on. The team blamed back-EMF energy with nowhere to go, and fixed it by removing the anti-backflow diode between chassis and supply so energy can return to the battery.
- Inspection problem: the capacitor kept feeding the chassis after the referee system cut its power, which fails inspection. The fix was in software: detect the chassis power cut and disable the capacitor.
- Other capacitor faults: it could shut down at low battery, so they lowered the undervoltage threshold. When capacitor and energy buffer were both empty, the buffer refilled very slowly, so they lowered the minimum power limit.
- Balance control uses LQR with MF9025 motors. Chassis power is modeled as torque x speed / 9.5 plus speed-squared, torque-squared and constant terms; commands are scaled by allowed power / predicted power.
- Auto-aim pipeline: light bar detection, MLP digit classifier, IPPE pose solving, SORT-type tracking. A 10-state model (center position and velocity, yaw, spin rate, two radii) predicts the armor plates.
- The operator UI draws the live five-bar leg linkage, chassis mode, gimbal direction and capacitor charge. Six groups refresh in turn, 30 ms apart, and holding B redraws everything. C code is printed in the report.

## Where to look

| Pages | Topic |
|---|---|
| 8-10 | Robot parameters: mechanical, actuators, sensors, performance, circuits |
| 11-13 | Weight reduction, anti-rollover guide wheels, quick-release chassis |
| 13-15 | Hardware block diagram, power tree, buck-boost topology |
| 16-20 | Supercapacitor controller, sensing, gate drive, part selection |
| 20-23 | PCB design and board test records |
| 24-29 | Firmware structure, LQR, motor constants, power limiting |
| 30-36 | Auto-aim: detection, pose solving, tracking, prediction |
| 36-43 | Operator UI design and C code |
| 44-51 | Supercapacitor calibration, heat, driving and ramp jump tests |
| 51 | Capacitor faults and fixes |
| 51-55 | Version history and problem log |
| 57 | References |
| 58-62 | Post-season review: results against plan, lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
