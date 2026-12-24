# Motor sizing chapter from the Oriental Motor General Catalogue 2005/2006 (forum share)

<!-- source: https://bbs.robomaster.com/article/1662 -->
<!-- section: parts/motors -->
<!-- about: Oriental Motor 2005/2006 catalogue chapter on sizing motors: load torque, inertia and acceleration formulas with worked examples. -->

Selection chapter (pages G-1 to G-14) of Oriental Motor's 2005/2006 Chinese catalogue, dated 2015-12-16 in a motor selection share post. It is general industrial material, not a RoboMaster document: the formulas still hold, but the products are old and no RoboMaster motors appear.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/16/141714wq3up23u35ovdii3.attach/%E7%94%B5%E6%9C%BA%E9%80%89%E6%8B%A9%28%E7%B2%BE%E5%8D%8E%29.pdf) · [Forum post](https://bbs.robomaster.com/article/1662) · 14 pages

## Key points

- Sizing order: fix the mechanism, set travel, time and accuracy, compute load torque and inertia at the motor shaft, pick a motor type, then recheck strength, acceleration time and acceleration torque.
- Required torque = (load torque + acceleration torque) x safety factor. Suggested factor is 1.5 to 2 for steppers; the worked AC motor examples use 2, partly to cover a +/-10% supply voltage swing.
- Page 3 collects load torque formulas for ball screw, pulley, and belt or rack drives, plus inertia formulas for cylinders, hollow cylinders, blocks, off-axis bodies and linear loads.
- Typical inputs given: ball screw efficiency 0.85 to 0.95, preload nut friction 0.1 to 0.3, sliding friction 0.05, preload about one third of axial load. Load torque can also be measured with a spring scale on a pulley.
- First guess for a positioning move: spend 25% of the total time accelerating and the same decelerating, then adjust once the acceleration torque is known.
- Stepper limits: keep running time at or below about 50% of the cycle, and check load-to-rotor inertia ratio (reference limits of 5, 10 or 30 by product). Above the limit, use a geared type, since reflected inertia falls with the ratio squared.
- Ball screw example: 40 kg moved 180 mm in 0.8 s on a 15 mm pitch screw needs 1200 r/min and about 0.48 N·m with a factor of 2. Acceleration, not friction, takes most of the torque.
- Indexing table example: a 300 mm steel disc with 12 workpieces turning 30 degrees in 0.3 s needs about 7.5 N·m, met by a 7.2:1 geared stepper. Friction is taken as zero, so inertia sets the size.
- Cooling fan rule: choose a fan with maximum airflow 1.3 to 2 times the calculated need, because pressure loss inside an enclosure is hard to predict. Example: 1200 W with a 10 °C allowed rise needs about 10.8 m3/min.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Contents of the full catalogue section; only the selection part is included |
| 2 | Selection steps |
| 3 | Load torque and inertia formulas, material densities |
| 4 | Pulse count, speed, acceleration torque and required torque |
| 5 | Checks for AC motors and steppers: duty, inertia ratio, safety factor |
| 6 | Example: ball screw with stepper |
| 7 | Example: vertical ball screw with AC brake motor |
| 8 | Example: conveyor with AC induction motor |
| 9 | Example: conveyor with brushless DC motor |
| 10-11 | Example: indexing table with geared stepper |
| 12-13 | Electric slides and cylinders: thrust and positioning time |
| 14 | Cooling fan selection and example |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
