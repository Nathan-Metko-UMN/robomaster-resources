# WMJ (Northwestern Polytechnical University) hero lob-shot season plan, RM2022

<!-- source: https://bbs.robomaster.com/article/8766 -->
<!-- section: team-admin/season-plans -->
<!-- about: RM2022 season plan for WMJ's lob-shot hero: accuracy targets, mechanical changes, eight-board electronics layout, schedule and budget. -->

A 13-page plan by team WMJ of Northwestern Polytechnical University for its RM2022 hero robot, aimed at the hero lob-shot single event that was new that season. It covers goals, electronics, schedule, staffing and budget. It dates from December 2021, so check its rule assumptions against current manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/28/195757syld1qyy2q9ldduk.attach/%E8%A5%BF%E5%8C%97%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6WMJ%E6%88%98%E9%98%9F%E8%8B%B1%E9%9B%84%E5%90%8A%E5%B0%84%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8766) · 13 pages · WMJ, Northwestern Polytechnical University · 2022

## Key points

- Targets: gimbal elevation of at least 60 degrees, accurate fire on small armor plates at 12 m or more, auto-aim hit rate above 70% and lob-shot hit rate above 33%. The lob range is taken as about 20 m. These are goals; no test results are given.
- Priority order: first get mechanical precision and embedded control accurate (yaw and pitch tuning, friction wheel speed loop), then add vision assistance to cut manual aiming error.
- To prevent double shots and steady the trajectory, the team plans to compare ways of holding the ball before firing: rubber wheels, bearings, or an active servo. The best position is also to be found by testing.
- Other mechanical changes: lighter 3D-printed feed tube walls, a redesigned pitch motor linkage for smoother motion, and a tensioner on the yaw timing belt for stability.
- Aiming concept: a monocular long-focus camera finds the guide light on the enemy outpost or base, the chassis locks, a target gimbal pose is sent, and the operator fine-tunes with keys. The mechanical section also mentions a stereo camera for lob shots.
- Electronics: in-house STM32F405RG boards on both gimbal and chassis, linked through a slip ring, with an external high-precision gyro. There are eight boards in total, including a converter that drives a 485-protocol yaw motor from CAN.
- Two relays on the chassis switch chassis and shooter power separately, so the feeder wheel loses power with the shooter even though it sits on the chassis.
- Supercapacitor chain: a purchased digitally controlled supply charges the capacitors, then a boost board and a current-sensing board feed the chassis for power limiting. Listed risks include unused capacitor energy and current measurement error.
- Board risks the team lists: slip ring burnout or loose contact, communication delay from heavy motor and remote traffic, current backflow and back-EMF on the charging supply, and a runaway yaw motor.
- Budget: one full hero is put at 31,200 yuan, or about 20,000 yuan for the season with reused parts. The text also cites about 50,000 yuan for four mechanical versions and 10,000 yuan for hardware, and does not reconcile the figures.
- Schedule by task: 6 weeks to learn the gimbal code, 5 weeks for a new gimbal, 3 weeks for ball-holding tests, 8 weeks for new power management, and 8 weeks for joint testing across groups.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis, performance targets and mechanical plan |
| 3-5 | Electronics layout, eight-board list with risks, gyro choice |
| 5-6 | Lob-shot aiming software, operator interface, test plan |
| 6-8 | Task schedule with durations (some rows repeat) |
| 9-10 | Staffing, roles and knowledge handover |
| 10-11 | Budget and funding sources |
| 11-12 | Other teams' designs used as references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
