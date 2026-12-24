# Low-Cost MEMS IMU Dead Reckoning for Cars, Tsinghua University journal paper (Dec 2014)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: papers/navigation -->
<!-- about: Tsinghua paper on a Kalman filter that cuts MPU6050 dead-reckoning error on a car from 75.27% to 3.86% over 200 s without GPS. -->

A 5-page paper from Tsinghua University's Department of Automation, in the Journal of Chinese Inertial Technology, vol. 22 no. 6. It shows how to keep a car's position estimate usable without GPS, using an MPU6050 and a Kalman filter. It is not a RoboMaster document; it was shared in an algorithms forum post.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112927vkwr0tdkdk9rm7pe.attach/%E4%BD%8E%E6%88%90%E6%9C%AC%E8%BD%A6%E8%BD%BDMEMS%E6%83%AF%E5%AF%BC%E5%AF%BC%E8%88%AA%E5%AE%9A%E4%BD%8D%E6%96%B9%E6%B3%95_%E6%9D%8E%E5%8D%9A%E6%96%87.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 5 pages

## Key points

- Core idea: use the vehicle's own motion limits as free measurements. A car that does not side-slip or leave the ground has zero sideways and vertical speed in its body frame, so any computed value there is error the filter can correct.
- New measurement: in a turn, centripetal acceleration should equal forward speed times yaw rate. The gap between the two, computed only from IMU data, is fed to the filter as a third observation.
- The filter is a 15-state error model: 3 each for position, velocity, attitude, gyro error and accelerometer error. Sensor errors are modeled as first-order Markov processes. The paper gives the nonzero terms of the new observation row.
- Road test: 200 s and 1429.53 m on campus, MPU6050 (about $3) at 20 Hz, started from a BU353 GPS fix (about $30). An OxTS RT3100 GPS/IMU unit was the reference.
- Final horizontal error: 1076.04 m (75.27%) with raw integration, 135.36 m (9.47%) with the two zero-speed constraints, 55.23 m (3.86%) with the centripetal term added.
- Raw integration was fairly accurate for only about the first 10 s, then diverged quickly. Gyro and accelerometer zero offsets were measured beforehand with the car at rest.
- Check of the theory: over 500 s (10,000 samples) of RT3100 data, the centripetal gap averaged 0.0034, close to zero. Single samples scatter because of vibration and bumps.
- Limit for RoboMaster (our comment): the model assumes a front-steered car with no sideways motion. Mecanum, omni and swerve chassis move sideways, so the constraints do not carry over directly. Even the best result drifted 55 m in 200 s.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract and motivation |
| 2 | Inertial navigation equations, error propagation, zero-speed constraints |
| 3 | Centripetal acceleration observation and its error equation |
| 4 | 15-state Kalman model, observation matrix terms, test setup |
| 5 | Position results, error table, conclusions, references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
