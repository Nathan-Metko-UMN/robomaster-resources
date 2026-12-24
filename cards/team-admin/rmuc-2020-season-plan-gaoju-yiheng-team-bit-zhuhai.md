# RMUC 2020 season plan, Gaoju Yiheng team (BIT Zhuhai)

<!-- source: https://bbs.robomaster.com/article/6683 -->
<!-- section: team-admin/season-plans -->
<!-- about: A 2020 RMUC season plan with weight, accuracy and fire rate targets, deadlines and budgets for six robot types, plus training and team management. -->

A 46-page season plan written in November 2019 for RMUC 2020. It sets goals, deadlines and budgets for six robot types, then covers team structure, training and sponsorship. It is a plan, not a build report, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201911/28/195640rwqxs8ntbw8suzme.attach/%E5%8C%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E7%8F%A0%E6%B5%B7%E5%AD%A6%E9%99%A2%E9%AB%98%E5%B7%A8%E6%AF%85%E6%81%92%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/6683) · 46 pages · Gaoju Yiheng, Beijing Institute of Technology, Zhuhai · 2020

## Key points

- Planned budgets in the document's figures (currency not stated, presumably RMB): hero 27,000; infantry 22,000; engineer 15,700; sentry 15,500; drone 11,200; dart system 8,000. That adds up to about 99,400.
- Infantry targets: at most 17.5 kg in total with a chassis of 8 kg or less, 60-80 mm ground clearance, an approach angle of at least 17 degrees, and a 2000 J supercapacitor. It must survive ramp jumps with the referee system fitted.
- Infantry accuracy goal is a mean spread radius of 10 mm or less, against a 2019 best of about 12 mm. The friction wheels use DJI Snail 2305 motors: muzzle speed was steady but spread was not, so the fix is a redesigned projectile hard stop.
- The team admits its 2019 infantry could only twist its chassis, not spin fully. The 2020 plan is a slip ring with a bottom ammo feed through linked joints, which also cuts gimbal weight and inertia.
- Hero target is 20 kg or less including the referee system, with a bottom feed and a carbon fiber gimbal checked by finite element analysis. At 10 m, shots should fit a small armor plate when still and a large one while spinning.
- Dampers wore out too quickly on the 2019 hero, so the team planned to develop its own active air dampers.
- Engineer goals: climb a 200 mm step, collect four ammo boxes within 10 s using automatic alignment, and keep the gripper under 6 kg. It should also carry both projectile sizes and resupply infantry and hero robots.
- The 2019 sentry was slow and wasted energy. The 2020 plan uses a lighter chassis, the 200 J energy buffer, and two gimbals: a 360-degree lower one for ground targets and an upper one for shooting down darts.
- Drone goals are 30 rounds per second without jams or friction wheel speed drop, and over 75% hits on an armor plate at 5 m while flying. The 250-round load is meant mainly for the outpost and ground targets.
- Dart concept: an unpowered glider of 0.15 kg or less, up to 200 mm long with a 120 mm wingspan, steered by servo-driven fins. A friction wheel launcher holds four darts, with motorized pitch and yaw and an 18 m/s launch limit.
- Most mechanical work was due between November 2019 and mid-February 2020. Embedded control then gets a fixed window after each mechanism is finished, usually 5 to 20 days.
- Embedded newcomers go from C to an 8051 board (build a clock), then STM32, then FreeRTOS. The team estimates two months at two hours a day before a member can start tuning robots.
- Management routine: DingTalk clock-in with a 30-hour attendance requirement, daily work reports, and weekly progress meetings. Costly unofficial purchases need approval from the captain and finance, or they are not reimbursed.
- The team reports starting in 2017 on 40,000 yuan and winning a national third prize, then a second prize in 2018 and a first prize in 2019. It still seeks sponsors because school approval and reimbursement are slow.

## Where to look

| Pages | Topic |
|---|---|
| 8 | Team history and past results |
| 9-11 | Infantry: targets, changes from 2019, schedule, budget |
| 12-14 | Hero: targets, bottom feed, schedule, budget |
| 14-17 | Engineer: ammo box pickup, resupply, rescue, budget |
| 17-20 | Sentry: two-gimbal layout, schedule, budget |
| 20-22 | Drone: fire rate and accuracy goals, budget |
| 22-24 | Dart and dart launcher: concept, schedule, budget |
| 26-32 | Team structure, recruiting requirements, role duties |
| 32-35 | Team building, knowledge handover, collaboration tools |
| 35-40 | Training calendar and self-study paths by group |
| 41-42 | Design review flow and weekly progress meetings |
| 42-44 | Machining resources, cost control, equipment lending rules |
| 44-46 | Funding sources, publicity and sponsorship plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
