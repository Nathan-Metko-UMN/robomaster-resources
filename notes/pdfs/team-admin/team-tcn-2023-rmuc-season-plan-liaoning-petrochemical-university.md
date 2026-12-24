# Team TCN 2023 RMUC season plan (Liaoning Petrochemical University)

<!-- source: https://bbs.robomaster.com/article/9221 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2023 RMUC season plan from a budget-limited team, with frank robot faults, redesign choices, budget, training and attendance rules. -->

95-page season plan published December 2022 for RMUC 2023 by a budget-limited team that rates itself upper-middle among non-top-tier teams. It covers all robots except the drone, plus staffing, training, budget, sponsorship and team rules. It is based on the 2023 V1.0 rules and reports plans, not test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/18/122659ockbb480o1i87cqk.attach/%E8%BE%BD%E5%AE%81%E7%9F%B3%E6%B2%B9%E5%8C%96%E5%B7%A5%E5%A4%A7%E5%AD%A6-TCN%E6%88%98%E9%98%9F-%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9221) · 95 pages · TCN, Liaoning Petrochemical University · 2023

## Key points

- Team size is 22 full members (7 mechanical, 7 embedded control, 2 hardware, 2 vision, 3 operations, 1 finance) plus 32 trainees. The goals were a regional second prize and a points ranking inside the top 110.
- Accuracy targets at 5 m: infantry 85% of 50 shots on a small armor plate, hero 80% of 20 shots on a large one. Stretch goal for the hero: 80% of 15 lob shots on a 600 mm target from 20 m. Darts: 25% on a 350 mm target at 16 m.
- The team admits most of its previous robots were overweight, worst on the engineer and hero. Causes given include uncut fiberglass plate used for strength and little early weight planning.
- Infantry: single-arm suspension put the load on the inner side of the wheels and splayed them outward, so they moved to double-arm. A front-heavy gimbal wore out PLA parts and pitched the robot forward on ramp jumps.
- Hero: the 17 mm shooter is removed to cut gimbal weight. Yaw changes from gears, which wore and gained play, to two 65-tooth 5M timing pulleys; pitch uses two direct-drive GM6020 motors.
- Engineer: a six-axis arm was rejected on budget and skill. The plan is a 5-axis claw with a two-stage lift, aimed at level 3 ore exchange, with some motors replaced by air cylinders to reduce weight and battery drain.
- Sentry: bottom ammo feed with rounded chain bends to avoid jams, a YOLOv5-based model that outputs four armor plate corner points, and separate chassis and gimbal modes combined into search, chase and follow behaviors.
- Dart launcher: aluminum extrusion replaces square tube for faster assembly, and an electric linear actuator with gyro feedback replaces the worm gear for the 25 to 45 degree pitch range. The whole dart system is budgeted at 5,100 yuan.
- Budget: the itemized table totals 115,000 to 151,000 yuan, mostly official parts (70,000 to 80,000), although the text beside it says about 60,000 is needed. Listed sources are 50,000 yuan from advisors plus 20,000 yuan of leftover stock.
- The self-designed STM32H7 main controller is a four-layer board with CAN, UART and IIC. The team says it was never optimized for electromagnetic compatibility and copes poorly with field interference, so a smaller redesign is planned.
- Attendance is set at 2 hours each weekday evening and 4 hours per weekend day, logged by a DingTalk time clock. Three absences or two unexcused no-shows drop a member to trainee.

## Where to look

| Pages | Topic |
|---|---|
| 7-11 | Existing technical skills and open-source references used |
| 12-15 | Per-robot performance targets, season goals and last season's problems |
| 24-25 | Team's reading of 2023 rule changes |
| 25-30 | Infantry: faults, fixes, parts budget and schedule |
| 30-35 | Sentry: design, behavior modes, schedule and budget |
| 35-38 | Hero: last season's faults and redesign |
| 39-41 | Engineer: claw, lift and schedule |
| 41-45 | Dart and dart launcher |
| 45-48 | First radar station and operator interface plans |
| 48-51 | Embedded, mechanical and vision technology roadmap |
| 52-60 | Team structure, role requirements and recruiting |
| 60-67 | Training plans by group |
| 68-73 | Equipment inventory, file server, Git and docs site |
| 74-76 | Budget and purchasing rules |
| 77-86 | Publicity calendar and sponsorship plan |
| 87-91 | Team charter, attendance and penalties |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
