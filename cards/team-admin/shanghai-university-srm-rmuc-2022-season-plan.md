# Shanghai University SRM: RMUC 2022 Season Plan

<!-- source: https://bbs.robomaster.com/article/8764 -->
<!-- section: team-admin/season-plans -->
<!-- about: Shanghai University SRM's RMUC 2022 season plan, with technical targets, budgets and schedules per robot, plus recruiting, purchasing and lab rules. -->

The 91-page season plan of Team SRM, Shanghai University, for RMUC 2022, dated December 2021. It covers goals, a plan per robot, budget, training, sponsorship and team rules. It is a plan, not a results report, and its rule analysis applies to the 2022 season only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/27/215741k10f515lw5sk8gf5.attach/%E4%B8%8A%E6%B5%B7%E5%A4%A7%E5%AD%A6-SRM-%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8764) · 91 pages · SRM, Shanghai University · 2022

## Key points

- Priorities follow last season's failures. Engineer and supercapacitor come first; sentry, infantry and darts second; hero, radar station and drone last. The team admits its engineer and sentry did poorly in 2021 and its supercapacitor hardware was unstable.
- The sentry is redesigned from two side-by-side gimbals to an upper and a lower gimbal, because the old one was too large and hurt chassis motion and weight. Targets: over 1.5 m/s with one custom polyurethane drive wheel, 25-30 Hz fire rate, and 500 projectiles shared between the gimbals.
- Infantry targets: 25 Hz fire rate, 98% hits on a small armor plate within 5 m, and projectile contact position on the friction wheels held within 0.2 mm. The swerve version offsets each wheel from its steering axis so the engineer can still tow the robot after power loss.
- Hero targets: at least 80 large projectiles, gimbal under 3.4 kg, 7-8 Hz feeding, 100 rounds without a jam, and 90% accuracy at 5 m. The lob shot goal is given as 70% at 14 m in one place and 85% at 10 m in another.
- The engineer drops its robot arm for a lift with 350 mm travel, chain drive and draw-wire sensor feedback. The team also starts pneumatics work and wants to catch gold ore in mid-air, using photoelectric sensors to detect the falling ore.
- The first supercapacitor board used a buck-boost circuit without boosting the output, so output voltage was unstable. Version two matches output to input voltage, puts the battery and chassis on one DCDC side and the capacitors on the other, and uses higher-power MOSFETs.
- Vision goals: 100 frames/s int8 inference on a Jetson TX2 with TensorRT, 80% hits on a linearly moving sentry beyond 3 m, and 80% on the large power rune. The plan is to label 20,000 images with a four-corner armor model.
- Planned part budgets in yuan: infantry 13,100, hero 20,500, sentry 26,000, drone 5,500 (reusing old parts), darts 7,000. The whole season is estimated at about 150,000 yuan for three infantry, two heroes and one each of engineer, sentry, dart launcher and drone.
- The team has 69 undergraduates. Recruits pass a written test that cuts about 40%, an interview, then an on-campus competition. New members start as reserves and move up after winter training; full members must be able to debug one technical area of a robot alone.
- Purchases need three approvals: project lead, technical group lead, then finance, who check need, existing stock and invoices. Members pay 50% of the price for items over 30 yuan broken by misuse and 100% for lost ones.
- Each project needs a written plan and budget before approval, then weekly progress reports until acceptance. Test logs, drawings and project tables are kept in Feishu (an online office suite), and embedded code is on GitHub.

## Where to look

| Pages | Topic |
|---|---|
| 10-11 | Season goals and targets by group |
| 12-13 | 2022 rule analysis and robot priorities |
| 14-17 | Infantry and swerve infantry plan |
| 18-23 | Sentry plan |
| 23-27 | Hero plan |
| 27-29 | Engineer plan |
| 30-33 | Dart plan |
| 33-37 | Drone plan |
| 37-40 | Radar station and operator interface |
| 40-44 | Shared modules and group schedules |
| 45-56 | Roles, recruiting and training |
| 56-59 | Team culture and knowledge handover |
| 60-64 | Funds, equipment, parts inventory and workspace |
| 64-70 | Design software, file storage and progress tracking |
| 70-73 | List of open-source references from other teams |
| 73-76 | Budget, purchasing and cost control |
| 77-81 | Publicity and sponsor benefits |
| 82-90 | Approval, meeting, promotion and lab rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
