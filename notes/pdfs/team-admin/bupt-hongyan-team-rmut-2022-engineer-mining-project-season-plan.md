# BUPT Hongyan team: RMUT 2022 engineer mining project season plan

<!-- source: https://bbs.robomaster.com/article/8758 -->
<!-- section: team-admin/season-plans -->
<!-- about: First-year BUPT team's RMUT 2022 plan for an engineer robot that carries five ores in one trip, with parts, control, vision, schedule and budget. -->

Season plan from December 2021 by a first-year team of eight students, entering only the engineer mining event of RMUT 2022 (the single-event technical contest). It is a plan written before the robot was built, with almost no test results. Check the current ore and field rules before reusing its ideas.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202202/19/101757o3lmb97707u075y4.attach/%E5%8C%97%E4%BA%AC%E9%82%AE%E7%94%B5%E5%A4%A7%E5%AD%A6%E9%B8%BF%E9%9B%81%E6%88%98%E9%98%9F%E5%B7%A5%E7%A8%8B%E9%87%87%E7%9F%BF%E9%A1%B9%E7%9B%AE%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8758) · 25 pages · Hongyan, Beijing University of Posts and Telecommunications (BUPT) · 2022

## Key points

- Main idea: carry all five gold ores in one trip. The team says most robots carry 2-3 and need at least two trips to the exchange station. The frame goes to the size limit to leave about 460 x 460 mm on top for four ores, while the side arm holds the fifth.
- Rule changes that drove the design: maximum extended size grew from 1000 x 1000 x 1000 to 1200 x 1200 x 1000 mm, ore 3 moved to a ground pickup point, and ore 1 sits tilted about 37 degrees. The robot therefore needs a way to reorient ore.
- The main grabber uses vacuum suction cups to catch ore in the air, a method the team credits with a large advantage in RMUC 2021. Nobody on the team had used suction before, so a standard claw is the backup and the rest of the robot stays the same.
- A second, folding arm turns ore and picks it off the ground. It is planned with four axes, seven 35 kg servos, a sponge suction cup and an IMU at the end of each of its three segments. It must stow at the side without covering armor plates.
- Main actuators: four M3508 motors with C620 ESCs on the mecanum chassis, six M3508 and one M2006 on the main arm, one M2006 for ore storage, and one GM6020 on the video link gimbal.
- Control is split into three levels: an Nvidia TX2 for vision, a DJI Type A board running FreeRTOS in the middle, and two Type C boards for the chassis and second arm, linked by CAN. Remote control commands outrank automatic ones, in case of bugs in a match.
- PID tuning method: log motor input and output with STM32CubeMonitor, identify a transfer function in Matlab, tune with the Simulink PID Tuner, then adjust by hand. The plan includes a speed-loop plot at a 5000 rpm target.
- The automatic drive to the resource island uses Bezier curves through set points, slowing on tight bends because the floor has low grip. PD control corrects sideways error, using the Type C board's BMI088 IMU and cameras.
- Ore vision plan: YOLOv5 with one class finds the ore, PnP gives its position, and SIFT matching on the R mark gives the side face's orientation so the barcode can be placed face down. Short code samples are included, but no accuracy figures.
- Budget: about 30,500 RMB for the contest (15,000 official parts, 7,000 machined parts, 3,000 practice field, 2,000 depth camera) and 47,000 RMB for the new lab. Planned funding is two school grants of 50,000 RMB each.
- Schedule: drawings and first code in January 2022, purchasing and machining from 21 February, integration in March, function, field and stress tests from 21 March to 17 April, then two weeks of iteration before the regional.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Team background and goals |
| 5-6 | Engineer tasks and 2022 rule changes |
| 6-7 | Mechanical concept: chassis, suction, storage, second arm, cameras |
| 8-10 | Controller boards, motors and sensors by module |
| 10-11 | Three-level software structure |
| 11-12 | PID tuning with Matlab |
| 12-13 | Bezier path generation and tracking |
| 13-14 | Mecanum chassis equations |
| 15-17 | Ore detection, positioning and orientation, with code |
| 18-19 | Test plan and practice field |
| 20 | Schedule |
| 21-23 | Roles and work split |
| 24 | Budget and funding |
| 25 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
