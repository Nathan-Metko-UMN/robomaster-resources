# Double-loop PID control for a quadcopter (Guangxi Univ. of Science and Technology, 2014)

<!-- source: https://bbs.robomaster.com/article/3175 -->
<!-- section: papers/control -->
<!-- about: Short 2014 paper on angle/rate and height/acceleration cascaded PID for a quadcopter, with attitude estimation, throttle correction and a roll test. -->

A 5-page 2014 journal paper from Guangxi University of Science and Technology on cascaded PID for attitude and altitude of a small quadcopter. It is not a RoboMaster document; it was shared on the forum as background on cascaded loops. The sensors are dated, but the control structure still applies.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201704/20/202445vmmotbtm295bw4xw.attach/%E5%9F%BA%E4%BA%8E%E5%9B%9B%E8%BD%B4%E9%A3%9E%E8%A1%8C%E5%99%A8%E7%9A%84%E5%8F%8C%E9%97%AD%E7%8E%AFPID%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/3175) · 5 pages

## Key points

- Attitude uses two nested loops: angle outside, angular rate inside. The angle loop's output is the setpoint of the rate loop, the same layout commonly used for gimbal axes.
- Reason for the inner loop: wind or magnetic disturbance corrupts accelerometer and magnetometer data, so the computed angle can be wrong. Gyro rate is largely immune and reacts fast, so the craft recovers sooner.
- Altitude hold nests z-axis acceleration (gravity subtracted) inside a barometric height loop, because the barometer is also easily disturbed.
- Sensors are an MPU6050 gyro/accelerometer, an HMC5883L magnetometer and an MS5611 barometer, all on I2C. Gyro offset is the mean of 500 samples at rest; the accelerometer is calibrated by least squares.
- Attitude estimation corrects gyro drift with a PI term on the cross-product error between measured and reference gravity and magnetic vectors, then updates a quaternion with a second-order Picard step.
- All loops use positional discrete PID. Outputs are clamped before motor mixing: -100 to 100 for attitude and -10 to 10 for altitude, to prevent overshoot from throttle spikes.
- Throttle versus motor speed was nonlinear, and opposite motors differed at the same throttle. The authors measured speed with an optical sensor and applied a piecewise linear correction to the throttle value.
- Bench test: one motor pair's axis fixed, roll released from -70 degrees, throttle command 1400. Roll settled near zero after one large and one small swing. Attitude updates ran at about 4 ms and PID at about 10 ms.
- Limits: no PID gains, no numeric overshoot or settling time, and no single-loop comparison plot. The outdoor flight result is only a photo and a statement that flight was stable.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Quadcopter layout and motor speed table for plus-mode flight |
| 2 | Sensor calibration, attitude estimation equations, barometric height formula |
| 3 | Cascaded PID reasoning, block diagrams and discrete equations |
| 4 | Output limits, motor mixing, throttle compensation, roll test plot |
| 5 | Outdoor flight photo, conclusion, references, English abstract |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
