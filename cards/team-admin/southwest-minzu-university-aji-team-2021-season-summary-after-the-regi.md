# Southwest Minzu University AJI team: 2021 season summary after the regional

<!-- source: https://bbs.robomaster.com/article/8515 -->
<!-- section: team-admin/knowledge -->
<!-- about: Post-regional review by Southwest Minzu University's AJI team: robot faults and fixes, real spending, team structure, training and sponsorship plans. -->

A 42-page review by the AJI team of Southwest Minzu University, dated August 2021, written after the RMUC 2021 regional. It covers faults on each robot, team structure, budget, publicity, sponsorship and training. Its rule comments apply to 2021 only; later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/30/214931diu2tklcs8ciursj.attach/西南民族大学%2BAJI战队%2B总结文档.pdf) · [Forum post](https://bbs.robomaster.com/article/8515) · 42 pages · AJI, Southwest Minzu University · 2021

## Key points

- Admitted management failures: mechanical deadlines were not enforced, so embedded control got robots too late to tune them and faults surfaced in matches. Selection of full members was loose, and first-years had no training system, so nobody could take over when a key member quit.
- Infantry: the gimbal was unstable because its single, weak joint to the chassis left the motor carrying the load. The planned fix is a large turntable-style bearing to take the force, plus earlier layout planning to shrink an oversized body.
- Infantry shooter and vision: muzzle speed sagged during firing, and the untested idea was to set friction wheel speed by battery charge. Armor detection was unreliable because light bars look different in the color channels at near and far range, which upset the exposure adjustment.
- Engineer: it could only drive during matches. The plan is to fix the chassis first, limit the lifting section to the gripper to lower the center of gravity, and rework the rescue card and rescue claw.
- Sentry plan: flat feeder housing, lighter gimbals with less play, metal standard parts in the frame, one chassis motor and a rewritten power limit. Each of the two gimbals gets its own C board and mini PC, with motors split over two CAN buses and only remote control data shared.
- Drone: it spun on its own in flight (N3 flight controller suspected), and a voltage problem caused loss of control. Fixes include separating gimbal and flight power, moving to four rotors, balancing the payload fore and aft, and modular assembly for transport and repair.
- Radar station and dart: the radar mount was too low, so the field blocked part of its view, and the camera could not reach full resolution and full frame rate together. The dart was never built because its owner left mid-season and people and money were short.
- Money: the budget was 220,000-290,000 yuan. Listed spending adds up to about 181,500 yuan: 83,083 lab purchasing, 45,760 travel, 42,898 robots, 9,348 team building and 418 field construction.
- Organization change: the mechanical lead of each robot now also leads that robot's project. Before this, embedded control waited for a complete robot instead of testing finished sections, which wasted much of the schedule.
- Training: embedded recruits follow a 6-week plan from C and CubeMX through CAN, PID, shooter code and gyro filtering to FreeRTOS. Recruits are graded 30% homework, 30% technical test, 20% rules test, 10% attendance and 10% logged hours.
- Sponsorship: targets are alumni firms, nearby businesses, material suppliers and companies that already recruit on campus. The 17 listed benefits include logos on robots and uniforms, internship priority and 5 days of robot use for exhibitions, subject to DJI's consent.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Team management problems and planned fixes |
| 6-7 | Team's reading of the 2021 rule changes |
| 7-8 | Hero and engineer review |
| 8-9 | Infantry faults and fixes: mechanical, embedded control, vision |
| 9-10 | Drone faults and fixes |
| 10-11 | Sentry redesign plan and dart status |
| 12 | Radar station faults and fixes |
| 13-17 | Team structure, recruiting requirements, job roles |
| 18-20 | Funding, materials and workshop machines |
| 21-25 | Collaboration tools: ONES, GitHub, file sharing |
| 25-26 | Budget, actual spending, cost control |
| 27-31 | Publicity: social media, campus events, hosting the Sichuan RMUL |
| 31-34 | Sponsorship plan and sponsor benefits |
| 35-38 | Team charter, goals, design review and progress tracking |
| 38-40 | Training plans by group and grading weights |
| 40-42 | Meeting, assessment and material-use rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
