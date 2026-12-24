# RM2018 High School Winter Camp, Group 8: infantry robot technical report (battle task)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: High school winter camp report on a six-day infantry robot build, with candid notes on mecanum mounting, gimbal balance, feeder jams and basic armor detection. -->

Short report by Group 8 of the RoboMaster 2018 high school winter camp on an infantry robot built in about six days, covering mechanics, control, vision and lessons learned. It is a beginner project from an old season, so do not rely on it for current rules or parts.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155746le85b7257qlwei6j.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%28%E5%AF%B9%E6%8A%97%E8%B5%9B%29-8%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 18 pages · RM2018 High School Winter Camp, Group 8 · 2018

## Key points

- Chassis: two-plate carbon fiber design, chosen because the hole pattern of the supplied motor brackets suited it (the report says 3580, probably a typo for 3508). Four replaceable guard plates protect the plates in collisions and keep the robot from catching in gaps at the field edge.
- Mecanum wheels were first mounted in a toe-in pattern, but the team judged that the robot would drift badly when rotating in place, so they switched to toe-out. The O-type layout did not match the official example code, so omnidirectional driving failed until they derived their own wheel speed equations.
- Gimbal: the center of gravity sat too far forward. Eight rubber bands at the rear hold it level without motor force. The team also loosened the threshold that ends the homing routine, because small errors gave too little force to finish homing.
- Pitch shake was handled by checking the IMU axis directions against the data used in the code and moving the IMU as close as possible to above the pitch axis.
- Auto-aim control: adding the vision correction to the remote control setpoint followed targets only occasionally. Their second method scales the correction and adds it to the measured gimbal angle before the PID loop.
- Jams were never solved. The team blames an overly tall column of projectiles pressing on the feeder wheel, but it jammed even with few loaded. Lowering the feeder speed loop's P gain gave projectiles more time to drop, but the motor could then stall under load.
- Armor detection: subtract red and blue channels, threshold, AND with a brightness mask, fit rectangles to light bars, pair them, choose the larger plate, then solve PnP. It ran on a DJI Manifold (TK1) with a 640x480, 120 fps camera and sent angles over serial.
- A block-lifting arm used friction wheels to pull the block in and a servo to raise it, since a claw seemed less stable. It worked in a test, but the log lists it as unfinished on day 5, and it was left off the final robot as not useful in the match.
- Lessons admitted: more mechanical members and fewer algorithm members, two people rotating on embedded work, and mechanical and embedded work done together. They first planned for 700 projectiles, then decided 400 was enough. Limited access to the engraving machine delayed the build.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Day-by-day plan, priorities and risks |
| 4-6 | Chassis structure and mecanum wheel mounting |
| 6-8 | Gimbal, shooter and magazine |
| 8-9 | Block-lifting arm |
| 9-11 | Design changes, jam analysis and tests |
| 11-12 | Software diagram and operating instructions |
| 12-14 | Gimbal, chassis and feeder control problems and fixes |
| 14-16 | Armor detection hardware and algorithm |
| 16-18 | Lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
