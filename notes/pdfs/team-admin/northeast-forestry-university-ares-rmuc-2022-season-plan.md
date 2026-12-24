# Northeast Forestry University Ares: RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8683 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2022 season plan from Northeast Forestry University's Ares team, with robot design targets, schedules, training plans, budget and team rules. -->

Season plan by team Ares of Northeast Forestry University for RMUC 2022, dated December 2021. It covers every robot, training, budget, sponsorship and team rules, with a goal of reaching the national top 16. It is a plan, not a test report, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/01/184029sd8o7f3so674sedl.attach/东北林业大学%2BAres%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/8683) · 82 pages · Ares, Northeast Forestry University · 2022

## Key points

- Infantry targets: 15-20 Hz fire without jams, stable muzzle speed at 15, 18 and 30 m/s, 100% hits on a small armor plate at 5 m in bursts, and 80% on a large plate at 8 m with single shots. The design uses a top ammo feed, 3508 friction wheel motors and a linked, non-independent adaptive suspension.
- Balancing infantry: the schedule starts with a small upright test vehicle for control tuning, then a wheel-legged chassis model to check whether the joint motors can carry the full robot. Spring-type and wheel-legged versions are both planned for the first design round.
- Sentry: goal of 20 rounds/s and at least 250 stored projectiles. The feed path uses plates with bearings at the corners and as few bends as possible. A single 3508 drives a carbon plate and aluminum tube chassis, with energy-storing rebound and brake devices for fast reversal.
- Hero: accuracy ranks above speed, partly because the 2022 sniper point pays 10 coins per large projectile fired and the outpost armor now rotates. Plans include a side ammo feed with a second feeding stage, ball plungers that hold each projectile in the same start position, and drop compensation for lob shots.
- Engineer: priorities are ore, then rescue, then obstacle blocks. The rescue claw moves from pneumatic to electric to avoid running out of compressed air. The team kept 15x15 mm lift tube over 10x20 mm after comparing section modulus (245.16 vs 179.73, 1 mm wall; the document gives no units).
- Engineer gripper: the team expects its claw to lose to suction cups when catching ore in the air, so it planned suction tests once a basic robot worked. Drawer slides move from flat to upright mounting for stiffness, and vision helps align with the ore.
- Dart: the launcher uses two friction wheel stages, with wheel speed setting the range, and stepper motors with ball screws for yaw and pitch. The dart carries an OpenMV camera, an STM32H7 and electromagnet-driven control surfaces, all in quick-swap modules.
- Supercapacitor weaknesses admitted: the module charges only when it is not supplying power, runs for a short time, and depends on a separate board that is not very reliable. Goals include charging while discharging, low-voltage cutoff and shutoff when the power management module cuts power.
- Training runs from late September as weekly topics, each with a practical test. Embedded control goes from soldering to timers, UART, CAN, PID, chassis and gimbal; vision goes from OpenCV shapes to light bars, serial with CRC, camera calibration and digit recognition.
- Resources: 40 members (18 mechanical, 12 embedded control, 6 vision, 4 operations) and 5 advisors. Funding is about 150,000 yuan from the school, 20,000 from sponsors and 4,000 in prize money. Sponsor tiers are 5,000-20,000, 20,000-60,000 and 60,000 yuan or more.
- Team rules: designs need an internal review of 1-2 days with written files before work goes on. Development members log at least 30 h a week in the lab; under 80% of required time leads to a talk and under 60% to being asked to leave.
- The team admits that departing core members did not leave complete technical records. Its answers include 20 TB of cloud storage for code, drawings and robot test sheets, a shared problem list, and annotated copies of open-source material.

## Where to look

| Pages | Topic |
|---|---|
| 9-12 | 2022 rule reading and infantry plan |
| 12-16 | Balancing infantry plan |
| 16-20 | Sentry plan |
| 20-23 | Hero plan |
| 23-27 | Engineer plan |
| 27-30 | Drone plan |
| 30-34 | Dart and dart launcher plan |
| 34-36 | Radar station plan |
| 36-38 | Operator UI and on-robot debug screen |
| 38-40 | Supercapacitor and gimbal control goals |
| 41-45 | Team structure and recruiting |
| 45-52 | Training schedules by group |
| 55-59 | Parts inventory, people and funding |
| 63-67 | Learning links by group |
| 67-75 | Purchasing, publicity and sponsorship tiers |
| 77-81 | Design review, meetings and attendance rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
