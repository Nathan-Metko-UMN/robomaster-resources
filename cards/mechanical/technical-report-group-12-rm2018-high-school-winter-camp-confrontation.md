# Technical report, Group 12, RM2018 high school winter camp (confrontation match)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: Short RM2018 high school winter camp report on a small two-plate gimbal robot, with basic PID tuning notes and frank lessons on wiring, power and teamwork. -->

Short report by Group 12, a high school team at the RoboMaster 2018 winter camp, on a small gimbal robot built in a few days for the camp's confrontation match. It is old, beginner-level work for a camp event, so do not rely on it for current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/28/115410x8pgt8sx22x4xpfq.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-12%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 8 pages · Group 12, RM2018 high school winter camp · 2018

## Key points

- Chassis: two stacked plates, carbon fiber on top and fiberglass below, which the team says gives some shock absorption. A single-plate design was dropped because the gimbal needed a mounting position.
- The base narrows from the outside inward to lower the chance of getting stuck with the wheels off the ground. The robot was kept small for slopes and agility, with armor plates mounted low to make aiming at them slower.
- The referee system light bar was mounted upside down to distract opponents and lower the center of gravity against tipping. Check current rules before copying this.
- The gimbal base is partly sunk into the top plate for stability. A counterweight on the shooter's tail plate reduces the load on the gimbal motor.
- The magazine is an acrylic box with a flip-up lid, stated to hold 150-270 projectiles.
- The first arm concept, a motor-tilted slot holding two servos, was too large for the chassis. A four-servo gripper (one closing and one lifting servo per side) was then abandoned for lack of time.
- Gimbal tuning on RoboMaster's official example code: pitch reacted slowly to sudden turns, so kP was raised. Yaw kept swinging widely after calibration, and lowering kI stopped it. No gain values are given.
- Chassis code was left as supplied. Muzzle speed was tuned to avoid both jams and exceeding the referee system limit, but the chosen speed is not stated.
- Failure before a match: with the gripper servos connected, one friction wheel would not turn. The team blamed weak supply from a main controller that had been burned earlier, and fixed it just in time with help from camp assistants.
- Lessons admitted: wiring was messy, poor design review caused much rework, work was split unevenly between programmers and mechanical members, and the operator was picked for experience without checking reactions. They lost the first stage.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Schedule, design goals and rejected arm concept |
| 2 | Chassis, gimbal, shooter and magazine design |
| 3 | Gripper design and design changes |
| 4 | Test checklist and software framework |
| 5-6 | Gimbal PID tuning, chassis code and muzzle speed |
| 7-8 | Lessons learned, failures and team mistakes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
