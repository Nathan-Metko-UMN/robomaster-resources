# Quadrotor Attitude Control with a Mahony Filter and PID (Southeast University paper, 2014)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: embedded/state-estimation -->
<!-- about: 2014 Southeast University paper on a DCM-based Mahony filter and nested PI-PID attitude control for a quadrotor, with gains and timing against an EKF. -->

A 7-page journal paper from Southeast University's automation school (Computer Knowledge and Technology, March 2014), later shared in a RoboMaster forum post. It covers IMU attitude estimation and nested-loop control on a lab-built quadrotor. It is not a RoboMaster robot, and nothing in it depends on season rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112929j99ktnntgn9nhznw.attach/%E5%9F%BA%E4%BA%8EMahony%E6%BB%A4%E6%B3%A2%E5%99%A8%E5%92%8CPID%E6%8E%A7%E5%88%B6%E5%99%A8%E7%9A%84%E5%9B%9B%E6%97%8B%E7%BF%BC%E9%A3%9E%E8%A1%8C%E5%99%A8%E5%A7%BF%E6%80%81%E6%8E%A7%E5%88%B6_%E9%BB%84%E5%9D%A1.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 7 pages · Southeast University, School of Automation (no RoboMaster team stated)

## Key points

- Reason for fusion: integrated gyro angles drift over time, while accelerometer angles suffer from noise and vibration. The filter uses accelerometer and magnetometer directions to correct the gyro rate through a PI term.
- The attitude is stored as a direction cosine matrix (DCM), chosen because it is intuitive. Numerical error makes it lose orthogonality, so the authors re-orthogonalize it every cycle in five short steps, using a Taylor expansion for normalization.
- Correction error: the accelerometer vector crossed with estimated gravity fixes roll and pitch. For yaw, the magnetometer vector and the estimated body x axis are projected on the horizontal plane and crossed, then the result is rotated to the body frame. The sum of both errors feeds the PI term.
- Filter gains used for the plotted result are KP = 0.3 and KI = 0.01.
- Speed: over 4,000 updates the Mahony filter took about 1.0 to 1.4 s and an extended Kalman filter about 1.9 to 2.5 s, so roughly half the time. The test computer is not named. The two angle estimates are reported as consistent.
- Control uses two loops: an outer PI loop turns angle error into a target rate, and an inner PID loop tracks the gyro rate and drives the motors. The authors rejected a single angle loop because airframe vibration makes the filtered angle imperfect.
- Gains, the same for pitch and roll: outer loop KP 4.5, KI 0.35; inner loop KP 0.14, KI 0.015, KD 0.0025. No yaw gains are given. Treat them as an example, since they belong to this airframe.
- Hardware: an STM32 flight controller running at 400 Hz with ADXL320 accelerometer, ADXRS300 gyro, MAG3110 magnetometer, BMP085 barometer and a u-blox LEA-6 GPS read at 5 Hz. An XBee-Pro radio links it to a PC ground station.
- Flight results: attitude stayed within about 5 degrees either way in hover, and angle tracking showed little delay. Position control, speed control and waypoint flight were left as future work.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Abstract (also in English) and motivation |
| 2 | Quadrotor motion basics and IMU sensor models |
| 3-4 | Mahony filter equations, DCM re-orthogonalization, step-by-step implementation |
| 4 | Filter gains, timing and accuracy comparison with an extended Kalman filter |
| 5 | Nested PI-PID controller, block diagram, gain tables, simulation |
| 6 | Hardware block diagram, ground station, hover and tracking tests |
| 7 | Conclusion and references; the lower part is the end of an unrelated smart-car article |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
