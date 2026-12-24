# Group 7 (third place) defense slides, RoboMaster 2018 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5959 -->
<!-- section: events/rmyc -->
<!-- about: Short slide deck from the third-place group at the 2018 high school winter camp: build schedule, separate magazine, and a stepper control mistake. -->

23-page defense slide deck by Group 7, seven students from six high schools who placed third at the 2018 RoboMaster winter camp. It covers a shooting robot with a block gripper, built in about five days, and briefly a sliding-block puzzle robot. It is old and follows camp rules, not RMUC or RMUL rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/150617j1aq7y67w76qca07.attach/%E7%AD%94%E8%BE%A9PPT-7%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5959) · 23 pages · Group 7, RoboMaster 2018 High School Winter Camp · 2018

## Key points

- Schedule: parts check on Feb 4, chassis designed in SolidWorks and driving by the morning of Feb 5, test chassis and gimbal by midnight, magazine designed and plates cut Feb 7-8, shooting and referee system working by 22:00 on Feb 8, then overnight tuning on site until 06:00 on Feb 9.
- Each task had a pass test, for example: hole spacing fits the motor mounts and gimbal, the chassis drives forward and translates left and right, the gimbal self-centers and the chassis follows it, and single and continuous fire both work.
- The magazine is separate from the gimbal because the gimbal can carry only limited weight, which would otherwise keep the ammo load small. The team reports about 1,500 projectiles on board and no jams.
- The armor plates are recessed into the body so that collisions are less likely to cost health.
- One embedded member tuned muzzle speed and fire rate in the official program, and used DC motor drivers to run four DC motors that grip and lift blocks. The team says the robot could still climb a slope while holding a block.
- Admitted mistake: on the sliding-block puzzle robot, stepper travel was set by computing how long to output PWM. This amounts to open-loop delay control, so positions were inaccurate and the slide sometimes did not stop.
- The fix they identified was to count pulses with a timer interrupt, one interrupt per pulse. They could not finish it before the match, so they used fully manual control, which was slower but completed the task.
- At the end of shooting tests, every referee system module was online except the RFID module.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Team members and roles |
| 6 | Schedule with start and end times and pass criteria |
| 9 | Magazine top view |
| 10 | Recessed armor plates |
| 13-14 | Magazine separated from the gimbal, and why |
| 16 | Claimed strengths of the robot |
| 17 | Final robot state and list of embedded topics |
| 18 | Parameter tuning and DC motors for the block gripper |
| 20 | Challenge match introduction |
| 21 | Stepper motor control problem and lesson |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
