# Automatic Calibration of a MEMS IMU: Harbin Institute of Technology thesis with DJI (2010)

<!-- source: https://bbs.robomaster.com/article/1948 -->
<!-- section: electrical/sensors -->
<!-- about: 2010 thesis on automatically calibrating a MEMS IMU for temperature drift and axis misalignment, with rig design, formulas and before/after results. -->

A 2010 master's thesis from Harbin Institute of Technology's Shenzhen graduate school, done with DJI on an IMU for a small unmanned helicopter. It is not a RoboMaster document; it was shared on the forum in 2016. The sensor chips are dated, but the calibration method still applies.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/05/221116fbb6pbbqnbp3flnh.attach/MEMS%E6%83%AF%E6%80%A7%E6%B5%8B%E9%87%8F%E5%8D%95%E5%85%83%E8%87%AA%E5%8A%A8%E6%A0%A1%E5%87%86%E7%AE%97%E6%B3%95%E7%A0%94%E7%A9%B6%E4%B8%8E%E5%AE%9E%E7%8E%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/1948) · 58 pages · Harbin Institute of Technology, Shenzhen Graduate School (thesis with DJI, not a RoboMaster team)

## Key points

- Error model: each accelerometer and gyro axis gets a temperature-dependent bias and scale factor, plus one 3x3 matrix per sensor for axes that are not truly perpendicular. Random drift is left out; only repeatable errors are corrected.
- The IMU under test uses one MMA7331L three-axis accelerometer and three single-axis ADXRS610 gyros (±300 deg/s) soldered together as a three-axis set. Soldering cannot make them exactly perpendicular, which causes gyro misalignment.
- Temperature rig: the IMU sits on a turntable tilted 45 degrees inside a thermal chamber. The tilt lets accelerometer and gyro data be taken in one run, which the author says at least halves the usual calibration time.
- The chamber goes 30 to 80 to -20 and back to 30 °C to limit hysteresis error. Because temperature moves slowly, a short cycle repeats throughout: 2 s still, 2 turns about Z, 2 turns about X, then flip.
- Accelerometer scale and bias come from the maximum and minimum of the sine wave seen in each rotation. Centripetal acceleration shifts only the bias, not the scale. Gyro bias is the still reading; gyro scale compares output with the known turn rate.
- Misalignment needs only a level single-axis turntable and flipping the IMU by hand. Use six still faces for the accelerometer and a fixed number of turns per axis for the gyro, then multiply the ideal matrix by the inverse of the measured 3x3 matrix to get the correction.
- Drift curves are fitted with second-order least-squares polynomials, then cut into 50-point tables indexed by temperature and stored in the DSP's flash. This keeps the run-time correction to a cheap table lookup.
- Reported still error before and after temperature correction: accelerometer about ±0.35-0.40 g down to ±0.005-0.010 g; gyro about ±0.12-0.17 rad/s down to ±0.010-0.013 rad/s.
- After the matrix correction, false rotation on the other two axes over a 10-turn test fell from about 4-10 degrees to 1-2 degrees. In a later sweep from -12 to +40 °C, gyro error stayed under 0.01 rad/s.
- Several IMUs share one CAN bus to a PC running LabVIEW, which also drives the chamber over RS232. The thesis gives the packet layout and a formula for how many boards fit on a 1 Mbit/s bus at 200 Hz.
- Weak points: the fixture presses on the IMU and that pressure error gets only a simple linear fix. Some printed numbers are also wrong or clash: 10 turns about Z is listed as about 5398 degrees (should be 3600), and the accelerometer range as ±5000 g. Check values before reuse.

## Where to look

| Pages | Topic |
|---|---|
| 8-11 | Background, earlier calibration methods, thesis scope |
| 12-15 | Strapdown inertial navigation basics and attitude methods |
| 16-18 | How the accelerometer and gyro work, sensor specs |
| 18-22 | Error models for accelerometer and gyro |
| 23-25 | Calibration system layout, 45-degree rig, level turntable |
| 25-28 | Temperature bias and scale: test cycle and formulas |
| 28-30 | Misalignment matrices for accelerometer and gyro |
| 30-35 | Drift plots, polynomial fit, lookup tables |
| 35-40 | CAN basics, packet format, commands, serial link |
| 40-43 | LabVIEW software, flowchart, screenshots |
| 44-47 | Temperature correction results |
| 47-49 | Misalignment results and full-temperature check |
| 50-52 | Attitude test, conclusions, open problems |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
