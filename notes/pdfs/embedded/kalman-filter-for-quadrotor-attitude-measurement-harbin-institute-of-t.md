# Kalman Filter for Quadrotor Attitude Measurement (Harbin Institute of Technology, 2011)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: embedded/state-estimation -->
<!-- about: Short 2011 paper on a two-state Kalman filter that fuses gyro and accelerometer data for quadrotor pitch and roll, with adaptive measurement noise. -->

A short 2011 journal paper from Harbin Institute of Technology's electrical school on fusing gyro and accelerometer data for quadrotor pitch and roll. It is not a RoboMaster document; it was attached to a RoboMaster forum post. The sensors are dated, but the filter method still applies.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112931ii4i8d6z5i36qzi6.attach/%E5%8D%A1%E5%B0%94%E6%9B%BC%E6%BB%A4%E6%B3%A2%E5%9C%A8%E5%9B%9B%E6%97%8B%E7%BF%BC%E9%A3%9E%E8%A1%8C%E5%99%A8%E5%A7%BF%E6%80%81%E6%B5%8B%E9%87%8F%E4%B8%AD%E7%9A%84%E5%BA%94%E7%94%A8%20%281%29.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 5 pages · Harbin Institute of Technology, School of Electrical Engineering (paper authors, not a RoboMaster team)

## Key points

- Problem: tilt computed from an accelerometer is right at rest, but motion adds non-gravity acceleration and spoils it. The authors say plain averaging can hardly meet the accuracy and real-time needs.
- Model: a two-state linear filter per axis. The states are the angle (pitch or roll) and the gyro bias, which is assumed constant. Gyro rate is the input, and the accelerometer angle is the measurement.
- Loop: read gyro, predict state, read accelerometer angle, compute innovation, its covariance and the Kalman gain, correct the state, update the error covariance, then wait for the next sample.
- Main design choice: measurement noise covariance is not fixed. It is changed to match the accelerometer data from each time segment, because noise varies with flight state. The paper gives no segment length or exact rule.
- Test hardware: MMA7260 three-axis accelerometer, EWTS82 single-axis gyro and an AVR32 microcontroller, sampling every 0.01 s (100 Hz). Initial process noise and error covariance entries are all 0.005.
- Static test: with the unit tilted in roll and held still, the filtered and accelerometer angles roughly agree, and the filtered one is less noisy.
- Dynamic test: airframe suspended, motors running, roll held at 9 degrees and a low-frequency vibration applied at right angles. The accelerometer angle was badly disturbed, while the filter suppressed the noise effectively.
- Limits: results are plots only, with no error figures, no reference sensor and no comparison with other filters. Both tests tilt the unit in roll only, and yaw is not covered.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Problem statement, linear system model, start of the attitude model |
| 2 | State matrices, filter steps, test hardware, initial values, static test plots, dynamic test setup and findings |
| 3 | Lower part: dynamic test plots, conclusion, references (the top belongs to an unrelated article) |
| 4-5 | Database record: citation details and related papers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
