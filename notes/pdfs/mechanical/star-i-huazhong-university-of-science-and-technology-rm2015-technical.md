# STAR I (Huazhong University of Science and Technology) RM2015 technical report

<!-- source: https://bbs.robomaster.com/article/996 -->
<!-- section: mechanical/design-skills -->
<!-- about: 2015 report from HUST's STAR I team on friction wheels, a two-magazine golf-ball feed, a pole-climbing sentry, a supply station and early auto-aim. -->

Award-winning 2015 technical report by the STAR I team on its shooter robot, golf-ball gunner, pole-climbing sentry, supply station and vision. It is old: these robot types, projectiles and rules differ from later seasons, so use it for mechanism ideas and history.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201509/23/153758kjz5pnjsir2anpsp.attach/%E4%BC%98%E7%A7%80%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%E5%A5%96%20STAR%201%E6%88%98%E9%98%9F%20%E5%8D%8E%E4%B8%AD%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%20RM20153660.pdf) · [Forum post](https://bbs.robomaster.com/article/996) · 19 pages · STAR I, Huazhong University of Science and Technology · 2015

## Key points

- Friction wheels: both launchers use larger wheels than the official kit. The silicone ring is screwed to aluminum side plates through 8 holes (shooter) or 6 (gunner), because an unfixed ring bulges at speed and hurts trajectory consistency. The team reports more power and less deformation.
- Gunner ammo feed: the official single magazine with a flexible hose fired late, and the stiff hose loaded and overheated the pitch motor. The team split it into an upper magazine and a small lower one with no physical link between them.
- Both feeder levers turn on a fire command: a ball already in the lower magazine leaves at once while the upper one refills it. This cuts firing delay and keeps most of the ammo weight off the pitch axis.
- Gunner pitch axis: the lower magazine was moved down so the line of fire passes through the motor axis. Recoil then goes into the bearings instead of the motor. Pitch range is -10 to 40 degrees and maximum range was 35 m, reduced for matches to meet the rules.
- Chassis: mecanum wheels, each on its own spring suspension. The gunner was top-heavy and rocked on soft springs, so two of its four suspensions became rigid carbon fiber mounts, which the team says made it stable. Eight infrared distance sensors under the gunner, two per side, support obstacle avoidance.
- Gimbal: 6025 brushless motors on yaw and pitch, with a flat needle roller thrust bearing on yaw to carry the load. The yaw design is shared by the shooter and gunner.
- Sentry: a servo-driven lower claw with strong magnets presses a drive wheel against the pole to climb. At the height read by an ultrasonic sensor, a rubber-lined upper claw locks it in place. This was the third mechanical version. Three USB cameras are tiled into one view for the operator's screen.
- Supply station: a 90-degree corner in its base locates the robot mechanically, so the operator just drives in. It serves two robots at once, each magazine has two servo-gated compartments for two refills, and an infrared signal opens it only for the team's own robots.
- Semi-automatic aiming: a NUC with an i5-4250U on Ubuntu runs machine-learned classifiers for two robot types at about 40 ms per frame, with trajectory compensation. The operator turns it on with a right click and fires when an indicator light shows the barrel is on target.
- Electronics: an STM32F405 chassis controller talks over CAN to STM32F103 motor drivers and a gimbal controller. An MPU6050 gives angular rate feedback so the robot climbs ramps straight despite wheel slip.

## Where to look

| Pages | Topic |
|---|---|
| 3-6 | Shooter robot: suspension, gimbal, magazine, large friction wheels |
| 6-7 | Shooter electronics and software |
| 8-9 | Gunner chassis, distance sensors, problems with the official feed |
| 10-11 | Two-magazine feed, friction wheels, range, electronics |
| 12-14 | Sentry pole-climbing mechanism |
| 14-15 | Sentry climbing sequence and electronics |
| 16-17 | Supply station mechanism and infrared control |
| 18 | Target tracking and three-camera image stitching |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
