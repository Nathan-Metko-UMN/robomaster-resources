# RM2018 High School Winter Camp, Group 3 technical report: mecanum infantry robot (battle stage)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: High school winter camp report on a four-day infantry robot build, with feed, gripper and magazine choices and frank lessons on staffing and time. -->

Report by a seven-person high school group at the 2018 RoboMaster winter camp on the infantry robot they designed and built in about four days. It is beginner work under old camp rules, so use it for lessons on scope and planning, not as a current design reference.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155651r5nwmadcbvduwd9a.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-3%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 21 pages · Group 3, RM2018 High School Winter Camp · 2018

## Key points

- Staffing was one algorithm, one embedded and five mechanical members. Two members criticize this split: one says the single embedded programmer was overloaded and the robot nearly ended up completely disabled, and the programmer would add a second embedded person.
- The 10-day camp left about 7 days including training, and only 4 for building the battle robot. Design took about two days, then parts were machined in one batch and assembled. Joining gimbal to chassis ran late, which cut tuning and operator practice and led to repeated faults in matches.
- They chose direct side feed over gravity top feed. Their reasoning: in top feed the feeder wheel can push a ball sideways as it enters the bend and jam it, while side feed directs part of that force down the barrel. It also removes the 90-degree bend and lowers the gimbal.
- The two friction wheels are mounted horizontally rather than vertically. They saw no performance difference, but the horizontal layout frees space above the wheels, so the video link camera sits closer to the muzzle and gives the operator a better view.
- They dropped suspension on the mecanum chassis because of the short schedule and because the obstacle-block gripper took the space at the front armor plate. Afterwards one member wanted it back, noting that rollovers were common at the event, their own robot included.
- The block gripper took three versions. Version 1 (dual rails, motor-pulled cord, spring return) had functional gaps and too much rail friction; version 2 used servos and angled teeth; version 3 used a screw driven by an M2006 motor with carbon fiber plates and proved very stable.
- The magazine also took three versions and was never fully right. Acrylic versions broke in testing. The last one, designed the night before the match and mostly hot-glued, had a lid that did not close and a floor so long that it hit the referee system light bar.
- Two simple tests are worth copying: run the feeder wheel at high speed with a full magazine to look for jams, and swing a full magazine through large gimbal motions to check for bending or damage.
- In matches, obstacles in the pitch range limited gimbal elevation, which hurt both the operator's view and firing range. The suggested fix is a taller gimbal or a clear pitch envelope, plus a smaller yaw range for a steadier view.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Team split, schedule and design priorities |
| 3-4 | Overview of robot modules |
| 4-6 | Gimbal, ammo feed and magazine choices |
| 6-7 | Chassis and why suspension was dropped |
| 7-9 | Three gripper versions |
| 10-11 | Reasons for feed and friction wheel layout |
| 11-12 | Magazine rework and its faults |
| 12-13 | Feed and magazine tests |
| 13-14 | Firmware task structure and remote control mapping |
| 15-17 | Gimbal, chassis and shooter control sections (almost no extractable text) |
| 17-19 | What each member learned |
| 20-21 | What they would do differently |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
