# Hangzhou Dianzi University PHOENIX: RMUC 2021 Season Plan

<!-- source: https://bbs.robomaster.com/article/7666 -->
<!-- section: team-admin/season-plans -->
<!-- about: Second-year team's 2021 season plan with targets, schedules and budgets for each robot, plus team structure, recruiting and funding. -->

Season plan by team PHOENIX of Hangzhou Dianzi University, written in November 2020 for its second season. It covers goals, schedules and budgets per robot, team structure and money. The 2021 rules it relies on (ore, field, robot types) have since changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202011/24/231455p6vm6y4wyo76oobo.attach/%E3%80%90RM2021%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92%E3%80%91%E6%9D%AD%E5%B7%9E%E7%94%B5%E5%AD%90%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6PHOENIX%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/7666) · 45 pages · PHOENIX, Hangzhou Dianzi University · 2021

## Key points

- Scope is cut to fit a young team: no balancing infantry, no darts, no shooter on the drone, and no projectile interception on the sentry. Automatic infantry is long-term research only. The target is a national second prize, with a third prize as the minimum.
- Infantry targets: 300-round capacity, stable 25 m/s muzzle speed and 100% hits on a small armor plate at 5 m. The simple trailing-arm suspension could not cope with the new terrain, so adaptive suspension is this year's research topic.
- Infantry gimbal lessons: circuit boards blocked the wiring path, and the gimbal shook during tuning. The team plans to move the boards and replace some 3D-printed parts with CNC parts for better precision.
- Last year's hero chassis was too large to move and defend well. The new one must fit within 650 x 650 mm, carry at least 40 large projectiles and spin. It drops the 17 mm shooter and uses a single barrel tuned for accuracy and lob shots.
- The engineer uses a lifting claw, because a multi-axis arm was judged too hard and a forklift type would give up the small ore. It holds one ore inside and one in the claw; the claw and a turntable in the body turn the ore to the needed face.
- The sentry has two side-by-side barrels on one gimbal, 500+ rounds and a 15 s quick mount. Targets are 100% hits at 5 m with both barrels and at least 80% at 8 m with one. Dodging matters because a living sentry also gives the base a defense buff.
- Radar station: YOLOv4 on Darknet, called through OpenCV, at over 30 FPS with position error under 50 cm per axis. A stereo camera (about 20 m range) was chosen over RGBD (about 10 m). The ROCO dataset is considered dated and shot from the wrong viewpoint.
- The old supercapacitor module discharged poorly and was too big. The new targets are 120 W for 5 s for early-match acceleration and 240 W for 3 s for ramp jumps, with motors powered first and only spare power used for charging.
- Budgets, apparently in yuan: engineer 24,000, hero 17,500, infantry 15,500, sentry 9,000, radar station 6,000, drone 5,000, supercapacitors 5,000, other 15,000. Yearly research funding is about 150,000 from the School of Automation.
- Slow university refunds left members paying for parts themselves. A fund of about 10,000 yuan now covers early refunds and large purchases. Parts used often or costing over 50 yuan get a QR code that is scanned at checkout.
- Grouping only by technical skill led to poor communication and blame over delays. The team added a lead for each robot type, with mechanical, hardware, embedded and vision members together; technical group leads still train newcomers and assign people.
- Recruiting is a funnel: about 200 first-year trainees with no entry requirement, narrowed to about 50 reserve members over a year. Second-year students get six weekly classes (two theory, four practical), and each senior member trains a successor.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Team culture, season goals, training idea |
| 7-8 | Reading of the 2021 rules by robot |
| 8-11 | Infantry: needs, schedule, budget |
| 12-14 | Hero: needs, schedule, budget |
| 15-17 | Engineer: concept choice, schedule, budget |
| 18-19 | Drone as a scout |
| 19-22 | Sentry: targets, schedule, budget |
| 22-24 | Radar station: detection and positioning |
| 25-26 | Supercapacitor module |
| 27-31 | Team structure, recruiting, roles, handover |
| 32-35 | Funds, parts inventory, machining resources |
| 35-37 | Software tools, budget, cost control |
| 38-41 | Publicity and sponsor benefits |
| 42-43 | Project approval process and meetings |
| 43-44 | Training by technical group |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
