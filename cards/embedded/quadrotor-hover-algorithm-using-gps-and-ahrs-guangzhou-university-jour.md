# Quadrotor Hover Algorithm Using GPS and AHRS (Guangzhou University journal paper, 2013)

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: embedded/dart-drone-control -->
<!-- about: 2013 paper on holding a quadrotor at a GPS point with two PID stages, including gains, limits and hover test results. -->

A 7-page journal paper from Guangzhou University (April 2013) on an outer-loop PID that holds a quadrotor at a GPS point. It is not RoboMaster work; it was shared on the forum in 2016. It is old and relies on GPS, so treat it as background on cascaded PID, not a ready drone design.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112928zgzfiaefj5oop4x2.attach/%E5%9F%BA%E4%BA%8EGPS%E4%B8%8EAHRS%E7%9A%84%E5%9B%9B%E8%BD%B4%E9%A3%9E%E8%A1%8C%E5%99%A8%E6%82%AC%E5%81%9C%E7%AE%97%E6%B3%95%E7%A0%94%E7%A9%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 7 pages · Guangzhou University (academic paper, not a RoboMaster team)

## Key points

- Structure: two PID stages in series. The first turns GPS position error into a desired roll and pitch tilt. The second compares that tilt plus the operator's stick input with the measured AHRS angle and outputs the final command.
- Sensors: GPS for position, AHRS for attitude and heading, and an ultrasonic rangefinder for height. Small, light parts were chosen because the airframe has little payload. Only the hover part is worked out; height hold is just described.
- GPS stage gains: Kp 0.035, Ki 0.01, Kd 0.02, taken from the X-600D quadrotor manual. Output is limited to +/-20 and the integral term to +/-500.
- Attitude stage gains: Kp 1.6, Ki 0.4, Kd 0.36, found by testing and listed under roll (the pitch formula uses the same symbols). Yaw gains: Kp 3.5, Ki 1.0, Kd 0.15, with no source given. Pitch error is limited to +/-30, yaw to +/-60 and the pitch and yaw integral terms to +/-50.
- Yaw hold is a separate loop that uses only AHRS heading, so the drone keeps its direction without operator input. It does not depend on the GPS position loop.
- Test craft: MQ120, 120 x 120 x 30 cm, 1,500 g, 4208 KV750 motors, 1245 propellers, 3S 2200 mAh battery and an ATmega644 controller. Data was logged at 100 Hz for 50 s.
- Reported result: roll and pitch stayed within 5 degrees, yaw within 2 degrees, and latitude and longitude within 0.0001 degrees. Best hover accuracy is given as a 5 m diameter circle, which is coarse for a RoboMaster field.
- Our check: do not copy the equations directly. The roll split uses cosine for both position errors and the pitch split uses sine for both, all with plus signs. A real rotation mixes sine and cosine in each line, with one minus. The GPS roll error is also set equal to the pitch component.
- Our check: the yaw wrap-around rule gives the same formula for angles above and below 180 degrees, so it looks misprinted. Derive your own wrap to +/-180 degrees.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Quadrotor basics, hover and ground effect |
| 2-3 | Control system modules and flight-to-target sequence |
| 3-4 | Two-stage PID structure and discrete PID form |
| 4 | Splitting GPS error into roll and pitch |
| 5 | GPS stage and attitude stage formulas, gains and limits |
| 5-6 | Yaw hold algorithm |
| 6 | Test quadrotor specifications and test setup |
| 6-7 | Logged angle and position plots, accuracy and flight limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
