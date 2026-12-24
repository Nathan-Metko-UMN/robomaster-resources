# Nanchang University Passion: 2019 mecanum infantry mechanical design notes

<!-- source: https://bbs.robomaster.com/article/6376 -->
<!-- section: mechanical/infantry -->
<!-- about: 2019 infantry design notes from Nanchang University: a fix for splayed mecanum wheels, a low-jam 17 mm feeder with analysis, and a 1.5:1 belt-driven pitch axis. -->

Mechanical design write-up for the 2019 infantry robot by team Passion of Nanchang University, posted August 2019. It covers the wheel modules, a top-fed 17 mm feeder, the belt-driven pitch axis and a jam analysis. It is old: check size, weight and shooting limits against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/21/155834aanwpz1xc323gpga.attach/%E5%8D%97%E6%98%8C%E5%A4%A7%E5%AD%A6Passion%E6%88%98%E9%98%9F%E6%AD%A5%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/6376) · 27 pages · Passion, Nanchang University · 2019

## Key points

- Design targets: 600 x 600 x 500 mm, 23.7 kg maximum, 10 Hz fire rate, 3 m/s on flat ground and a 17 degree slope. Spread target at 8 m is 120 x 120 mm for single shots and 150 x 150 mm for continuous fire.
- The V1.0 chassis failed because its mecanum wheels splayed outward, which wore the rollers and cost speed. The team blamed play in bought hinges and a fiberglass motor plate that was too flexible.
- V2.0 replaced the hinges with a self-made pivot: a pair of thrust bearings takes axial load and tipping moment, and deep groove ball bearings take radial load. The team says this ended a splay problem it had had for two years.
- They chose trailing-arm suspension because most impacts, such as hitting a ramp, come from the front. A welded full-surround frame of 20 x 20 mm aluminum square tube with 1.5 mm walls guards the sides, but they admit it made the robot bigger and much heavier.
- Ammo feed is from the top. Bottom feed would lighten the pitch axis, but they judged its ammo path too complex, hard to repair and costly in chassis space. They offset the weight by rebalancing the shooter and driving pitch through a timing belt.
- The pitch belt ratio is 1.5, picked from a MATLAB sweep of 0.5 to 3 with a 6623 motor. It responded fastest for moves of 15 to 45 degrees; higher ratios won below 5 degrees and lower ones on larger moves. The authors warn the calculation may contain errors.
- The feeder went from about 1 jam in 100 to about 1 in 500. The final version joins DJI's open-source feeder wheel shape to a spiral path, two bearings at the exit and a ground-down Shore 85 polyurethane pressing piece.
- Printed posts on the feeder wheel kept snapping, so they were replaced by holes for removable pins. Eight pins in the outer ring worked best on the infantry, and four in the inner ring on the sentry.
- The jam analysis finds a critical contact angle beyond which no motor torque can clear a ball. Its advice: low-friction materials, bearings at the exit, short curved teeth. It picks 6 teeth for a friction coefficient of 0.5.
- A slewing ring bearing (RU66) on yaw removed the wobble seen in 2018, but it is heavy and expensive. Replacing the yaw motor means taking off the whole gimbal, which the team lists as a fault to fix.
- Check the gimbal stress figures before reuse. The text gives 3 rev/s, but the force formula appears to use 3 pi rad/s instead of 6 pi, which would make the loads about 4 times too low. Reported results are 10.23 MPa and 0.0473 mm.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Module layout and performance targets |
| 5-6 | Suspension choice, frame, top feed versus bottom feed |
| 7-9 | Chassis V1.0 wheel splay and the V2.0 pivot |
| 9-11 | Feeder versions, jam rates and pressing piece |
| 11-14 | Pitch belt ratio calculation and response curves |
| 14-15 | Yaw slewing ring bearing |
| 16 | Gimbal support stress analysis |
| 17 | Team's own list of faults and next steps |
| 18-21 | Jam analysis at the feeder exit |
| 21-25 | Tooth count and tooth length analysis |
| 25-26 | Jams while balls drop into the feeder |
| 26-27 | Final feeder wheel and feeder structure |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
