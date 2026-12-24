# IMU attitude estimation: fusing accelerometer and gyroscope (Chinese tutorial, posted 2015)

<!-- source: https://bbs.robomaster.com/article/1558 -->
<!-- section: embedded/state-estimation -->
<!-- about: Beginner tutorial on fusing accelerometer and gyroscope data into a tilt estimate with a simple fixed-weight filter, with worked ADC conversions. -->

Beginner tutorial on getting tilt from an accelerometer plus gyroscope, dated December 2015 and shared in a post titled MPU6050 attitude estimation. It appears to be a Chinese version of an English guide from starlino.com, which it links for code. No RoboMaster team or robot is named.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/04/205209r7y72ynt8zgt3e6t.attach/IMU%EF%BC%88%E5%8A%A0%E9%80%9F%E5%BA%A6%E8%AE%A1%E5%92%8C%E9%99%80%E8%9E%BA%EF%BC%89%E7%BB%84%E5%90%88%E5%A7%BF%E6%80%81%E8%A7%A3%E7%AE%97%20%20.pdf) · [Forum post](https://bbs.robomaster.com/article/1558) · 24 pages · not stated

## Key points

- Despite the post title, the worked example is not an MPU6050. It uses an analog board with an LIS331AL 3-axis 2 g accelerometer, an LPR550AL 2-axis 500 deg/s gyro and an LY550ALH yaw gyro that the method leaves unused.
- An accelerometer senses force, not motion: at rest it still reads 1 g from gravity, and vibration or robot acceleration corrupts the tilt angle. The gyro is less sensitive to linear motion but drifts. That is the reason to combine them.
- Accelerometer conversion: (ADC x Vref / 1023 - zero-g voltage) / sensitivity. With a 10-bit ADC, 3.3 V reference, 1.65 V zero level and 478.5 mV/g, a reading of 586 gives about 0.5 g.
- Gyro conversion has the same form. With a 1.23 V zero-rate level and 2 mV per deg/s, a reading of 571 gives about 306 deg/s.
- Do not trust the datasheet zero-rate voltage, because soldering shifts it. Measure each channel, or run a calibration at startup while the device is held still.
- Before fusing, use the accelerometer axes as the reference frame. Rotate the board about one axis at a time to find which gyro channel responds, and flip its sign if it disagrees with the model.
- Each cycle: normalize the accelerometer vector, advance the previous estimate's XZ and YZ angles by gyro rate x time step, rebuild a unit vector from them, average it with the accelerometer vector, then normalize again.
- Fusion formula per axis: estimate = (acc + gyro x wGyro) / (1 + wGyro). The author found wGyro between 5 and 20 works well. Unlike a Kalman filter, the weight is fixed, which keeps the math light for small controllers.
- When the previous Z estimate is close to 0, the tangent and arctangent steps lose precision. The advice is to skip the gyro calculation for that cycle and use the previous estimate as the gyro vector in the weighted average.
- Limits: it tracks only the gravity direction, so it gives no yaw. The introduction itself calls the output not very accurate and a starting point for better algorithms.
- Errors to watch: page 12 has the 8-bit note backwards (8-bit full scale is 255, 10-bit is 1023), page 2 calls the LPR550AL an acceleration sensor, and page 23 defines the weight as w2=w1=wGyro where the math needs w2/w1.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Purpose, topics covered and example sensor board |
| 3-7 | How an accelerometer works, ball-in-a-box model |
| 7-9 | Converting accelerometer ADC readings to g |
| 9-10 | Tilt angles and direction cosines |
| 11-14 | Gyro model, rate conversion and zero-rate calibration |
| 14-16 | Aligning gyro channels and signs with the accelerometer |
| 16-18 | Why to fuse, and the algorithm's inputs and outputs |
| 19-22 | Gyro prediction step and its derivation |
| 22-23 | Near-zero Z case, weighted average and normalization |
| 23-24 | Links to code and further reading |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
