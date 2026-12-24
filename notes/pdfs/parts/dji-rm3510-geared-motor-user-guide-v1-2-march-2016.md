# DJI RM3510 Geared Motor User Guide V1.2 (March 2016)

<!-- source: https://bbs.robomaster.com/article/2198 -->
<!-- section: parts/motors -->
<!-- about: DJI's 2016 guide to the RM3510 geared chassis motor: 1:19 and 1:27 versions, performance figures, wiring pinout and mounting limits. -->

DJI's two-page user guide for the RM3510, a geared chassis drive motor sold for RoboMaster robots, posted with the 2016 rules. It is an old document: check the current season's rules and parts list before using this motor in a competition robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/23/111711cnttt2mz9p95utzu.attach/3510%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA.pdf) · [Forum post](https://bbs.robomaster.com/article/2198) · 2 pages · DJI · 2016

## Key points

- Two gearbox versions exist: 1:19 for robots of 5 to 50 kg and 1:27 for robots of 5 to 75 kg.
- The performance table on page 1 is for the bare motor without its gearbox, so apply the reduction ratio and gearbox losses yourself. No-load speed is 9600 RPM at 0.50 A; by our arithmetic that is about 505 RPM after 1:19 and 356 RPM after 1:27.
- Best efficiency is 88.43% at 0.14 N·m, 8371 RPM and 5.91 A, giving 125.5 W of output.
- Peak output of 404.69 W (1.06 N·m, 35.2 A) and stall torque of 2.48 N·m (122.62 A) are not reachable in practice: the guide says the speed controller's power limit keeps current below roughly 20 A.
- The torque constant is 0.0202 N·m/A. By our arithmetic, 20 A gives about 0.4 N·m at the bare motor, before the gearbox.
- The speed constant is listed as 340 RPM/V, which does not match the table: 9600 RPM works out to 400 RPM/V if the table was measured at the 24 V bus voltage, which the guide does not state. Measure the speed yourself if your design depends on it.
- Wiring: the three posts on the left are phases A, B and C, with a 24 V bus. The four middle pins, left to right, are 3.3 V, HALL1, GND and HALL2. Left and right refer to the bottom-view drawing.
- Mounting uses four M4×0.7 threaded holes, 10 mm deep. Longer screws can push into the gearbox gears and damage the motor.
- Avoid stalling the motor, because it can burn out. Check the wiring and that the mounting is secure before powering it.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Torque and speed constants; table of no-load, best-efficiency, peak-power and stall figures |
| 2 | Gearbox versions, wiring and Hall pinout, mounting drawing in mm, performance curves, warnings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
