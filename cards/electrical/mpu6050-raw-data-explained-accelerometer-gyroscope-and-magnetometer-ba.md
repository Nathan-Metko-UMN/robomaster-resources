# MPU6050 raw data explained: accelerometer, gyroscope and magnetometer basics (Mini AHRS board)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: electrical/sensors -->
<!-- about: Beginner explainer on turning MPU6050 raw counts into g and deg/s, plus tilt angles, accelerometer calibration and magnetometer interference; no fusion code. -->

An 11-page beginner explainer of what an IMU's raw numbers mean, written by the maker of the Mini AHRS sensor board and shared in a RoboMaster forum post dated January 2016. It is general theory, not tied to a robot or season. It stops before sensor fusion: no filter, attitude algorithm or code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112922ervyqvrrvy45y5rr.attach/MPU6050%E5%8E%9F%E5%A7%8B%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 11 pages

## Key points

- The example board pairs an STM32F103 with an MPU6050 (3-axis accelerometer and gyro), an HMC5883 magnetometer and a BMP180 barometer. All sensors share I2C, so no external ADC is needed; attitude data leaves over UART.
- Accelerometer scaling: divide the raw count by the sensitivity. At the 2 g range that is 16384 LSB/g, so a level, still board should ideally read 16384 on Z and 0 on X and Y.
- An accelerometer is pictured as a ball pressing on the walls of a box, so a still box tilted 45 degrees shows about 0.71 g on two axes. Check signs on your own board: the box model gives -1 g on Z at rest (page 4), but the MPU6050 example gives +1 g (page 6).
- Tilt from gravity: the angle to each axis is arccos(axis reading / total magnitude). The three direction cosines form a unit vector, so normalizing the reading simplifies later math.
- Gyro scaling: 131 LSB per deg/s at the 250 deg/s range and 32.8 at 1000 deg/s. A raw 200 at the 1000 range is therefore about 6.1 deg/s; a negative value means rotation the other way.
- Real chips miss the datasheet values, so calibrate each accelerometer axis. Record counts at 0 g, +1 g and -1 g, then fit output = K x acceleration + offset and correct every reading.
- Accelerometer and gyro cannot give true heading, which is why an AHRS adds a magnetometer. Earth's field is only about 0.3 to 0.6 gauss, so the sensor uses magnetoresistive Wheatstone bridges and an amplifier.
- Nearby parts easily swamp that field: at 2 cm a phone speaker gives about 4 gauss and a phone vibration motor about 6. The same concern applies to a magnetometer mounted near robot motors.
- Hard-iron error from magnets or magnetized steel on the vehicle stays constant with heading; soft-iron error changes with orientation. For a flat calibration, spin the device in the XY plane and take the midpoint of max and min on each axis as the center.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Board hardware and block diagram |
| 3-5 | Accelerometer model and count-to-g conversion |
| 6 | Tilt angles and direction cosines |
| 7 | Gyro ranges; accelerometer calibration formula |
| 8-9 | Gyro geometry and count-to-deg/s conversion |
| 9-10 | Why a magnetometer is needed and how it works |
| 11 | Magnetic interference and XY-plane calibration |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
