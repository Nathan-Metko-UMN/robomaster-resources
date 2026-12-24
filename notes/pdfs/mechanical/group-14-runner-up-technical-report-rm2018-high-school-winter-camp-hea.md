# Group 14 (runner-up) technical report, RM2018 high school winter camp, head-to-head stage

<!-- source: https://bbs.robomaster.com/article/5961 -->
<!-- section: mechanical/infantry -->
<!-- about: Short report on an infantry-style robot built in about a week at a 2018 high school camp, with a wide chassis, sliding gimbal, air gripper and a useful list of wiring and firmware bugs. -->

A 12-page build log and lessons-learned report by a student group that placed second at the RM2018 high school winter camp. It covers one infantry-style robot with a block gripper, built in about a week. The camp had its own game, so its rules do not match RMUC or RMUL.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/152140dwwnce7wizz6kko9.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-14%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5961) · 12 pages · Group 14, RM2018 high school winter camp · 2018

## Key points

- Chassis: the group chose a length-to-width ratio below 1. At the same yaw angle, a short, wide robot shows less of its side armor plates to an enemy in front. They report that mostly the front plate took damage in matches.
- Sliding gimbal: a chain drive with a 3508 motor moved the whole gimbal sideways on rails to reach enemy side armor. Static tests passed, but it was removed before the match because the motor power and CAN wires were too short and stability was doubtful.
- Rail lesson: a gimbal carried only by the smooth rods squeezed and bent them. Their fix was to add ball transfer units and support seats underneath to take part of the load.
- Gripper: large-bore double-acting air cylinders with 3D-printed barbs were chosen so blocks would not slip out on slopes. They kept it simple because any held block covers the front armor plate anyway, and they dropped the lift stage for lack of time.
- Relay fault: the main controller's 3.3 V GPIO could not trigger the solenoid valve relay. The control section says powering relay VCC from the 12 V rail through a step-down module to 3.3 V made it work.
- In the match the board still could not switch the air circuit. They used a throttle valve to slow the cylinder stroke and relied on pit crew help during the three-minute setup, managing only two grabs.
- Chassis would not move in early tests because its thread stays suspended until the gimbal self-check passes. With no gimbal fitted, they commented out the suspend step. Wheel track values must also be updated for a new chassis or it drifts while turning.
- Gimbal bugs: yaw and pitch use the same motor type, so DIP switches must set each CAN address. The gimbal also ran away during calibration because the main controller, which holds the gyro, was not mounted on the gimbal.
- Shooter bugs: both friction wheels spun the same way because of ESC soldering, and the default feeder wheel speed was too fast to fire. The friction wheels only started after a soft-start ramp of the PWM value from 1000 to 1100.
- Their own review: settle the design before building, since repeated changes left no time for good parts. They also advise outsourcing plate cutting, designing for assembly, and matching CAD versions (SolidWorks 2016 cannot open 2017 files).

## Where to look

| Pages | Topic |
|---|---|
| 1-4 | Day-by-day schedule and work split |
| 4-6 | Main design ideas: chassis ratio, sliding gimbal, air gripper |
| 6-8 | CAD views of the robot, gimbal, rail supports and gripper barbs |
| 8-9 | Design reasons, changes made and rejected ideas |
| 10-11 | Software structure, gimbal, chassis and shooter bugs with fixes |
| 11-12 | Results, regrets and advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
