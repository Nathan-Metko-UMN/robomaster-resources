# Chang'an University VGD season plan for RMUC 2024 (open-source version)

<!-- source: https://bbs.robomaster.com/article/9580 -->
<!-- section: team-admin/season-plans -->
<!-- about: Full RMUC 2024 season plan from Chang'an University's VGD team, with robot targets, schedules, 2023 overspending, budget and sponsorship plan. -->

The 107-page season plan that Chang'an University's VGD team published in December 2023 for RMUC 2024. It covers goals, rule reading, a plan for each robot, staffing, budget and sponsorship. It states plans, not test results, and is built on the 2024 rules, so check any rule against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/13/095403coyv6jw2w7m07zm1.attach/长安大学%2BVGD战队%2B规划文档（开源版）.pdf) · [Forum post](https://bbs.robomaster.com/article/9580) · 107 pages · VGD, Chang'an University · 2024

## Key points

- Context: a team of 30+ members with 20+ core people. In 2023 it reached the regional top 16 and the top 12 at the RMUL northwest event. The 2024 goals were to get out of the regional group stage at minimum, aim for the repechage, and reach the RMUL 3v3 top four.
- Admitted 2023 mistakes: too many projects per person, members leaving with nobody to take over, poor handover from old to new members, and managers with overlapping duties. For 2024 the team wants clearly separated management duties, and it also plans to place vision members inside each robot group.
- 2023 spending was planned at 79,300 yuan but the table totals 107,205 yuan. Infantry cost 18,124 against 10,000 planned and vision 14,000 against 8,000. Causes named: weak iteration budgeting, an extra infantry, a broken drone power set and underestimated practice terrain.
- Parts lost in 2023 include 9 Type C boards, 2 Type A boards, five 3508 motors and four 6020 motors. The team traced the Type C failures to motor back-current burning a chip. For 2024 it plans to log each failure and its fix in a shared DingTalk knowledge base.
- Infantry plan: one swerve with bottom feed, one omni wheel and two balancing robots, with the wheel-legged version built only after the simpler balancing one works. Targets at 8 m on small armor plates are 85% hits when fixed and 65% when spinning.
- Swerve infantry: side feed was chosen over gooseneck feed because its projectile path keeps a constant length as pitch moves. Miniature bearings at the corners should cut friction jams. Calculated maximum pitch torque is 0.75 N·m.
- Hero targets: under 20 kg, a 500 x 580 body, center feed, several friction wheels and a lead-screw pitch axis that holds its angle (45 degrees up, 25 down). A separate lob-shot hero study covers rubber-band launch, an 8x scope camera and a shooter test stand.
- Engineer: a small four-axis arm (roll, roll, yaw, pitch) with a suction cup on two-stage lift and sideways slides, 800 mm of side travel, and a separate gold-ore mechanism. Goals: three silver ores per trip and level 4 exchange first, then level 5, with level 4 done within 15 s.
- Sentry: a defensive role, with an omni wheel chassis on adaptive suspension and two gimbals stacked on a gantry. Mapping uses FAST-LIO with a Livox Mid-360, ROS2 and Navigation2. The team had no earlier SLAM experience and set aside 7 months and 10,000 yuan.
- Dart: friction wheels are dropped for a compound-bow launcher. A tension sensor controls the 3508 motor so each shot gets the same pull despite temperature changes. The launch frame does not touch the dart body, so fin shapes can change freely.
- Shared technology: a homemade slip ring that fits around the GM6020 motor and shares its bearings, so the motor drives yaw directly without an offset motor and timing belt. It uses brass rings and brush wires with fiberglass and 3D-printed structure.
- 2024 budget: 133,021 yuan against about 140,000 yuan confirmed. Infantry gets 34,764, hero 17,434, sentry 11,229, engineer 9,504 and travel 12,800. Reusing counted leftover parts cut the hero budget by about 25%, and spending is to be checked weekly.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | Team goals for results, research and management |
| 8-10 | Lessons from 2023 and reading of the 2024 rules |
| 11-23 | Infantry: balancing, swerve, omni wheel, control, power rune, schedule |
| 24-30 | Hero: targets, vision, schedule, costs |
| 31-43 | Engineer: arm, lift, ore storage, custom controller, stages |
| 43-54 | Sentry: chassis, dual gimbals, mapping choice, schedule |
| 55-57 | Drone: hover, propeller guards, gimbal |
| 58-65 | Dart launcher and guided dart plan |
| 65-66 | Radar station, operator UI, custom controller |
| 66-71 | Homemade slip ring, six-axis arm, lob-shot hero |
| 72-83 | Team roles, duties and recruiting requirements |
| 84-91 | 2023 spending, broken parts and fixes |
| 92-97 | Funding sources and parts inventory |
| 98-100 | 2024 budget by robot group |
| 101-102 | Publicity numbers and plan |
| 102-106 | Sponsorship targets, benefits and calendar |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
