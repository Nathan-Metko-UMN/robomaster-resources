# Group 5 Technical Report, RM2018 High School Winter Camp (Infantry for the Versus Match)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: High school winter camp report on a quickly built 2018 infantry robot, with chassis revisions, a servo claw arm, gimbal tuning problems and a feeder jam fix. -->

Report by a high school group on one infantry robot built in about 6 working days at the RoboMaster 2018 winter camp. It covers chassis, claw arm, gimbal, firmware and basic armor detection. It is old beginner work for a camp match, so do not rely on it for current rules or parts.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155720mf0h4h3m537hebux.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-5%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 19 pages · RM2018 High School Winter Camp, Group 5 · 2018

## Key points

- The planned front MacPherson suspension with a rigid rear was dropped. The chassis and suspension designers had not coordinated, mounting was unresolved, and time, plate stock and dampers were short. The robot ran a rigid double-deck chassis.
- The chassis took four versions. Faults included no weight-saving cutouts, wrong gimbal post hole spacing, armor plate slots too small to fit, wheel guards that made the robot too wide, and no holes reserved for the arm.
- Advice implied by the chassis story: place every module (gimbal, armor plates, referee system, arm) in a virtual assembly before cutting. The first plate was cut to fit only wheels and armor plates.
- Cutting the lower plate broke 3 cutting tools. The group had planned two backups: recut the earlier test plate, or build the lower deck from 512 mm aluminum beams. Material also changed from carbon fiber to fiberglass, checked by stress simulation.
- The two-degree-of-freedom claw for obstacle blocks (20 cm side) uses three servos rated about 16.5 and 17 kg-cm. Two drive the jaws directly; one lifts through a metal wire because direct lifting lacked torque and was hard to mount.
- Servo horns that did not fit let the servo spin freely. The fix was a custom-cut connector with a hole slightly smaller than the servo gear, plus hot glue, washers and a locking screw.
- Single-shot jams were handled in firmware: after every four 60-degree feeder wheel steps, the feeder wheel turns back two steps. No jam-rate test data is given.
- Gimbal shaking was blamed on too light a load for the PID output and went away once the magazine, video link and speed module were mounted. Slapping was traced to integral windup and angle overflow, and fixed by adjusting the hard stops.
- The second magazine was enlarged and feeds from the front. The first fed from both sides to keep weight centered, but its volume was never checked in CAD and it held too little.
- Vision filtered light shapes by aspect ratio, then paired them by similar area and near-parallel angle. The offset from the aim point fed a PID for aim assist. Debugging ran late, so both the arm and aim assist were cut before the match.
- The group admits the robot was workable but not reliable, and that some members took on more than they could do. With a restart they would use 5 mechanical, 1 embedded and 1 algorithm member to finish the structure and test the gimbal sooner.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Day-by-day task plan |
| 2-3 | Design highlights, final design and CAD model |
| 4-5 | Suspension reasoning |
| 5-7 | Chassis design, problems and backup plans |
| 7-9 | Gimbal notes and claw arm design |
| 10-12 | Version history: chassis, magazine, arm |
| 12-13 | Simulation and feasibility checks |
| 13-16 | Firmware structure, gimbal tuning, chassis modes |
| 16-17 | Shooter control, jam fix and image recognition |
| 17-19 | Lessons learned and what they would change |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
