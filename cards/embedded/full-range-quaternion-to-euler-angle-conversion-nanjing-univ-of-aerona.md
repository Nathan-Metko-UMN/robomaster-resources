# Full-range quaternion to Euler angle conversion (Nanjing Univ. of Aeronautics & Astronautics)

<!-- source: https://bbs.robomaster.com/article/1943 -->
<!-- section: embedded/state-estimation -->
<!-- about: Short paper on converting quaternions to Euler angles over 360 degrees by using the previous angle to pick the right solution. -->

A short academic paper from the automation college of Nanjing University of Aeronautics and Astronautics, written for satellite and aircraft attitude, not RoboMaster. It shows how to recover Euler angles over 360 degrees from a quaternion. The file is dated 2016-01-04; the rotation math does not depend on rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/04/192745jv4l4v6ofl5p707j.attach/%E5%85%A8%E8%A7%92%E5%BA%A6%E6%AC%A7%E6%8B%89%E8%A7%92%E4%B8%8E%E5%9B%9B%E5%85%83%E6%95%B0%E8%BD%AC%E6%8D%A2%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1943) · 6 pages

## Key points

- Problem: Euler to quaternion is one-to-one, but the way back is not. The usual formulas use arcsin for pitch, limited to +/-90 degrees, and arctangent for roll and yaw, limited to +/-180 degrees, so large maneuvers come out wrong.
- Core idea: use the corrected angle from the previous time step to choose which of the possible current angles is the right one.
- Roll and yaw: take the raw arctangent result, list the candidates offset by pi or 2 pi, and keep the one closest to the previous corrected angle.
- Pitch: split the range from -360 to +360 degrees into five zones with edges at +/-90 and +/-270 degrees. The zone of the previous pitch decides which correction formula applies to the raw arcsin value.
- Zone edges need an extra check. Near an edge, compute with the current zone's formula and compare with the last two pitch values; a large jump means the angle has crossed, so use the next zone's formula.
- Convention: rotation order is 3-2-1 (Z, then Y, then X) with the scalar part of the quaternion first. Check this against your IMU library before copying any formula.
- Evidence is simulation only: Euler angles were converted to quaternions and back, and the authors say the corrected curves overlap the originals. No error figures, hardware test or code are given.
- Our caution: the method relies on history, so it needs a correct starting angle and small changes between samples. The paper gives no jump threshold and does not test noise or lost samples.
- The second of two conclusion sections covers a different topic, UKF versus EKF attitude filtering on a small satellite. It favors UKF, but this paper contains no data to support that.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Euler angle and quaternion definitions, 3-2-1 attitude matrix |
| 2-3 | Euler angles to quaternion |
| 3 | Standard quaternion to Euler formulas and where they fail |
| 4 | Correction method for roll, yaw and pitch, with zone crossing |
| 5 | Simulation result, conclusions, references |
| 6 | English abstract |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
