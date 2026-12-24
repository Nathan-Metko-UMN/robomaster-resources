# Nanchang University Passion team: RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8694 -->
<!-- section: team-admin/season-plans -->
<!-- about: Full RMUC 2022 season plan from Nanchang University's Passion team, with targets for each robot, known faults, training stages and a six-gate review process. -->

100-page season plan by the Passion team of Nanchang University for RMUC 2022, dated December 2021. It covers rule analysis, targets for every robot, training, budget sources, a gate review process and lab rules. The rule analysis is old: later seasons changed the field, economy and robot limits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/02/110038udwwzb7ap2b5pkbv.attach/南昌大学%2Bpassion战队%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/8694) · 100 pages · Passion, Nanchang University · 2022

## Key points

- Season goal: top 8 nationally at best, top 32 as the minimum. The team admits its schedule slipped in earlier seasons. For 2022 it moves from Project, whose files were hard to share, to the ONES platform, with one owner per robot.
- Infantry: three conventional robots; balancing and fully automatic types were judged too hard for the team. Targets are 18 kg, 3.5 m/s, 150+ rounds and a spread under 70 mm at 5 m, plus climbing a 200 mm step.
- Infantry shooter: Snail motors lost speed when firing and give no feedback for closed-loop control, so 3508 motors will drive the friction wheels. The pin-and-roller hard stop caused double shots and some jams; U-groove bearings above and below are being tried.
- Infantry chassis: omni wheels were chosen over mecanum mainly because they cross bumpy road better. Last season's step-climbing chassis worked but was too unreliable to compete, so it is being refined. Adaptive suspension is left to mid or late season.
- Hero: a new bottom-fed design with 60-70 rounds, under 26 kg, meant to hit a small armor plate every time at 8 m. If it is not stable in time, the improved top-fed hero competes instead. Lob shots at the base were still beyond the team's accuracy.
- Engineer: 35 kg, vertical lift, ore flipping built into the gripper, storage for 3 ores. Time targets: 12 s to take three ores at the small resource island, 15 s to exchange three, 5 s to line up a rescue. Catching ore in the air and storing five ores are in the lowest priority group.
- Dart: compares rubber band, electromagnetic (coil or rail) and friction wheel launchers. Rubber bands were used last season. A single-stage coil simulation gave about 13 m/s, with worries about dart electronics and short fins. Launcher targets: 28 m range and a 200 mm hit circle.
- Drone: the 2-parallel, 2-series battery setup sagged in voltage and gave at most 3 minutes of stable flight, against a target of 8. Other problems were feed jams from a long ammo path and a 1.3 x 1.3 m guard that was hard to transport.
- Supercapacitor: the old board used two DC/DC stages, wasted energy below about 10 V and could not fill a 24.3 V bank from a low battery. The plan is one bidirectional buck-boost converter, with BW6101 chips limiting each cell to 2.7 V.
- Gimbal control: the team measured frequency response with a 1-250 Hz sweep and identified the sentry gimbal's transfer function in Matlab. It then outlines a discretized compensator for more bandwidth, but gives no test results for it. Variable-rate integral and filtered derivative PID are also described.
- Gate process: six reviews, Gate 0 to Gate 5, from project start to match training. Each has required documents, check questions and named reviewer roles, and ends in pass, kill, hold or recycle. Easy to adapt for another team.
- Resources listed: 80,000 yuan from an innovation project, 30,000 yuan from the school, 500 yuan from alumni, five 3D printers, two engraving machines and a 180 square meter space. Purchases over 400 yuan need advisor approval.

## Where to look

| Pages | Topic |
|---|---|
| 7-10 | 2022 rule changes and their tactical effect |
| 11-16 | Infantry: routes, targets, shooter and chassis |
| 16-19 | Sentry: dual gimbal plan and targets |
| 19-24 | Hero: attack routes, targets, feed choice |
| 24-29 | Engineer: functions, targets, priority table |
| 29-34 | Dart and launcher: three launch methods |
| 34-38 | Radar station and drone |
| 38-40 | Operator UI and fault detection |
| 40-42 | Supercapacitor redesign |
| 42-47 | Gimbal control, system identification, vision |
| 48-62 | Team structure, recruiting criteria, training by group |
| 64-69 | Resources, file and code management, ONES |
| 70-76 | Purchasing, publicity and sponsorship |
| 80-82 | Gate review process with checklists |
| 83-90 | Recruiting, member development and assessment |
| 91-100 | Lab equipment, safety and attendance points |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
