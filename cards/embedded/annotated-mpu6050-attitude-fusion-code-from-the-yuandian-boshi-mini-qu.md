# Annotated MPU6050 attitude fusion code from the Yuandian Boshi mini quadcopter (2015)

<!-- source: https://bbs.robomaster.com/article/1558 -->
<!-- section: embedded/state-estimation -->
<!-- about: Two-page commented C function that fuses MPU6050 gyro and accelerometer data into a quaternion with a proportional cross-product correction. -->

A 2-page, line-by-line commentary on one C function that fuses MPU6050 gyro and accelerometer data into an attitude quaternion. It was shared in December 2015 and covers a hobby mini quadcopter, not a RoboMaster robot. The annotator warns that the notes may contain errors.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/04/205204fbdvcii4y20vzuv1.attach/%E5%A7%BF%E6%80%81%E8%A7%A3%E7%AE%97%E6%A0%B8%E5%BF%83%E7%A8%8B%E5%BA%8F%E7%9A%84%E8%AF%A6%E7%BB%86%E6%B3%A8%E9%87%8A%20%E5%9C%86%E7%82%B9%E5%8D%9A%E5%A3%AB%E5%B0%8F%E5%9B%9B%E8%BD%B4.pdf) · [Forum post](https://bbs.robomaster.com/article/1558) · 2 pages

## Key points

- The method is a cross-product complementary filter, close to a Mahony filter with only the proportional term. There is no integral term, so constant gyro bias is not estimated.
- Steps: normalize the accelerometer reading, compute the gravity direction expected from the current quaternion, cross the two to get an error vector, add it to the gyro half-angles, multiply quaternions, then normalize.
- The correction gain is 0.001. The comments describe it as a trust setting: 0 means gyro only, and larger values lean more on the accelerometer.
- The world reference vector is (0,0,1), not (0,0,-1), because an accelerometer at rest reads the upward support force rather than gravity itself.
- The three small axis rotations are merged into one quaternion (1, dx, dy, dz) by dropping products of small angles. This relies on a short update interval.
- Our check: the gain is not multiplied by the time step, so the correction strength changes with loop rate. Retune it if you change the update frequency.
- Our check: some comments have slips. The cosine of a small half-angle is given as about 0 but should be about 1, and the Euler matrix mixes up angle symbols in its first row. Verify the math before reusing it.
- It uses no magnetometer, and gravity gives no heading reference, so yaw will drift over time.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Gain, accelerometer normalization, expected gravity vector, error cross product, small rotation steps |
| 2 | Quaternion product formula, small-angle simplification, attitude update and normalization |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
