# Simple Calibration of MEMS Gyroscopes (Analog Devices article, 2010, Chinese edition)

<!-- source: https://bbs.robomaster.com/article/1558 -->
<!-- section: electrical/sensors -->
<!-- about: Short Analog Devices guide to calibrating MEMS gyro bias and scale factor with a 90-degree pivot rig, including a worked example. -->

A 3-page Analog Devices article from 2010 on correcting gyro bias and scale factor with cheap hardware instead of a servo rate table. It is not a RoboMaster document; it was attached to a forum post on MPU6050 attitude estimation. The example data come from ADI parts, but the method is general.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/04/205253of8qadlafpql25dm.attach/MEMS%E9%99%80%E8%9E%BA%E4%BB%AA%E7%9A%84%E7%AE%80%E5%8D%95%E6%A0%A1%E5%87%86.pdf) · [Forum post](https://bbs.robomaster.com/article/1558) · 3 pages · Analog Devices (not a RoboMaster team)

## Key points

- Goal: a first-order linear correction of bias and scale factor, which the author says brings the combined error below 1%.
- Why bias matters: when rate is integrated into angle, a constant bias makes a still sensor appear to rotate, and the angle error grows as bias times time. Scale factor error only adds up while the sensor is moving.
- Averaging time is a trade-off read from the Allan variance curve. For the ADIS16130 example, about 6 s of integration gives a bias accuracy near 0.004 deg/s.
- Rig: mount the gyro board on a screw pivot that turns smoothly, with two mechanical stops about 90 degrees apart (M2 screws and spacers work). Measure the true angle with a separate sensor.
- An accelerometer inclinometer such as the ADIS16209 can measure the reference angle with the platform held vertical. An accuracy of 0.25 degrees over 90 degrees keeps that error under 0.3%.
- Recording: let the gyro warm up until stable, log 5 s at stop one, turn 90 degrees smoothly in 3 to 4 s, wait 5 s, turn back the same way, wait 5 s, then save.
- Bias correction is the negative of the average over the first 3 s. In the example it is -8.6 deg/s, with the estimate good to better than 0.1 deg/s.
- Scale correction is the true angle divided by the integrated angle, after removing bias. The example turns read 95.1 and -95.3 degrees, giving 0.946 and 0.944, averaged to 0.945.
- Error sources to avoid: exceeding the gyro's range, a rough surface that makes the board hop, and bouncing off the stops. Start integrating before the motion begins and end after it stops.
- Gravity, supply voltage and temperature also shift the output. Keep the rotation axis parallel to gravity, and either calibrate just before use or repeat at two voltages and two temperatures.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Gyro error model, and how bias, scale factor and noise turn into angle error |
| 2 | Allan variance plot, test rig setup, recording steps and start of the worked example |
| 3 | Final scale factor, practical cautions, gravity, supply and temperature effects |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
