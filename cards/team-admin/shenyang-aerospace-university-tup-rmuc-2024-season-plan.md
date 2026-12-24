# Shenyang Aerospace University TUP: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9581 -->
<!-- section: team-admin/season-plans -->
<!-- about: TUP's RMUC 2024 season plan: 2023 mistakes, rule analysis, design targets for every robot, staffing, parts control, budget and sponsor tiers. -->

Season plan by team TUP of Shenyang Aerospace University for RMUC 2024, dated December 2023. It covers goals, rule analysis, plans for every robot, staffing, budget and publicity. It states plans, not test results, and its rule analysis applies to 2024 only; later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/13/133937z4f9113434wf8fox.attach/%E6%B2%88%E9%98%B3%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6TUP%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9581) · 101 pages · TUP, Shenyang Aerospace University · 2024

## Key points

- Context: about 50 members (20 core), roughly 80,000 RMB a year from the school and no steady cash sponsor. Best past result was the top 16 of the northern regional; the 2024 goal was the top 32 at national finals.
- Admitted 2023 mistakes: they treated ramp jump, auto-aim and power rune as solved and understaffed them; sentry mechanical delays squeezed joint tuning; operators first practiced together at venue adaptation, and tactics were set one day before the match.
- Infantry plan: omni wheel chassis, about 17 kg, bidirectional DC-DC supercapacitor board, semi-bottom ammo feed holding 500+ projectiles, and upper and lower U-groove bearings as the projectile hard stop. Spread target: 3/4 of a small armor plate at 7 m.
- Balancing infantry plan: wheel-legged five-bar legs with a self-made joint motor gearbox to save cost. Control combines LQR and VMC, checked in simulation (Webots, Simulink) before real tuning of slip, jumping and power limit.
- Hero plan: 70-round magazine, pitch -35 to 40 degrees, 1:2 geared yaw and pitch with spring-loaded double gears against backlash, and a 1:71 feeder motor. Hit rate targets: 90% on the spinning outpost from the highway or ring highland, 50% on the base.
- Engineer plan: separate ore pickup and exchange mechanisms. One suction cup takes gold ore, three take and store silver ore, and a four-axis arm with a double-yaw SCARA layout and one 63 mm cup aims at level 5 exchange.
- Custom controller: two versions developed in parallel. One is a scaled-down copy of the exchange station arm with potentiometers, a 16-channel ADC and an IMU; the other gets camera pose from a checkerboard. Testing was to decide between them.
- Sentry plan: two gimbals side by side with two magazines (1000+ rounds), four perception cameras on the main yaw, a Livox Mid-360, LIO-SAM based odometry and a decision tree. Known costs: little chassis space, extra weight and tight wheel packaging.
- Drone: four TB48S batteries give only about 5 min at full load, so at most two flights; the 15 kg limit matters more than size, so PTFE washers and tubes replace bearings. Dart: launcher with four friction wheels, rotary loader and lead-screw yaw. Unguided darts first, shaped by flow simulation and test shots.
- Radar station: two-stage neural networks find robots, then armor plates, and LiDAR depth gives position. Open problems: the LiDAR publishes at only 10 Hz, two models use a lot of GPU memory, output coordinates jitter, and 4K recording drops frames.
- Money and parts control: motors went missing or broke with nobody accountable, and reimbursements over QQ chat left bad debts. The fix was Feishu inventories per group, loan approvals, damage reports, and purchase approval before buying.
- Sponsorship: title sponsor from 40,000 RMB, partner from 10,000 RMB or equal value in goods. One motor company supplied 32 AM3508 motors, 32 MK20 ESCs and a 10,000 RMB machining credit. First prototypes use cheap epoxy board cut in-house.

## Where to look

| Pages | Topic |
|---|---|
| 6-10 | Team situation, goals, resources, progress tracking |
| 11-17 | 2023 lessons and 2024 rule change analysis, experience table |
| 17-24 | Infantry and balancing infantry plan |
| 24-28 | Hero plan |
| 28-33 | Engineer plan |
| 33-38 | Sentry plan |
| 38-41 | Drone plan |
| 41-44 | Dart and dart launcher plan |
| 44-48 | Radar station plan |
| 48-53 | Operator UI and custom controller design |
| 53-56 | Longer-term technology projects |
| 57-69 | Roles, headcount and recruiting |
| 70-77 | Parts management, equipment and inventory lists |
| 77-86 | Collaboration tools: Gitee, GitHub, Feishu |
| 87-91 | Links to open-source designs, code and papers |
| 91-100 | Funding, cost control, publicity, sponsor packages |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
