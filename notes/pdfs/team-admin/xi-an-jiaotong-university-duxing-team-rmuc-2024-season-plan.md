# Xi'an Jiaotong University Duxing team: RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9576 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2024 season plan from Xi'an Jiaotong University with 2023 faults, plans for each robot, team roles, budget and supply rules. -->

62-page season plan by the Duxing team of Xi'an Jiaotong University for RMUC 2024, issued November 2023. It covers last season's faults, rule analysis, plans for every robot, team structure, budget and publicity. It relies on 2024 rules, which later seasons changed; the robot plans are goals, not results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/11/210955hz3322iw2g22i2a5.attach/%E8%A5%BF%E5%AE%89%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6%E7%AC%83%E8%A1%8C%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9576) · 62 pages · Duxing, Xi'an Jiaotong University · 2024

## Key points

- The team finished in the national top 16 in 2023 and aims for the top 8 in 2024. Its three main technical bets are a guided dart, a wheel-legged balancing infantry and a fully automatic sentry.
- Infantry faults admitted from 2023: long, rough ammo path that jammed, hard-to-service single feeder wheel with two outlets, excess weight, swerve chassis that rolled over easily on descents and hard braking, and low vision frame rate.
- Other 2023 faults: hero friction wheels ran hot and needed very precise assembly; the engineer's large roll axis had no hard stop or slip ring and nearly tore its wires; arm timing belts skipped teeth; supercapacitor parts often failed.
- Physical projectile resupply fell from 1500 to 400 rounds, so infantry move to waist ammo feed with the magazine near the z axis and the pitch motor driving through a linkage. A small infantry for the tunnel must fit within 500 x 500 x 430 mm.
- Infantry shooter goal: muzzle speed variation within 0.5 (unit not given, presumably m/s). The team suspects that rolling of the bearings in its four-bearing projectile stop makes speed uneven and widens spread.
- Hero goal: about 21 kg, near infantry size, 70 rounds, with three evenly spaced friction wheels and three rubber centering wheels. Target spread is one small armor plate high at 10 m, held over 3000 shots.
- Engineer plan: a multi-axis arm, suction-cup storage for several ores, vision that reads the exchange station beyond 90 degrees of yaw, and a custom controller for fine correction. The target is an ore exchange within 10 s.
- Dart plan has two tracks: a friction-wheel mechanical dart as the safe option for the outpost and base, and an airplane-shaped guided dart with elastic launch, servo-driven fins, a camera tracking the guide light and an FPGA.
- Sentry navigation uses FAST_LIO with FAST_LIO_LOCALIZATION for relocalization, then ROS1 move_base with Global_Planner and DWA or TEB. The team considers a later move to ROS2.
- Season budget is 200,000-260,000 yuan. The largest items are travel at 60,000 and machining at 50,000-70,000. Most cash comes from the university's youth league committee and engineering schools.
- Cost lessons: a broken campus machine and weak in-house habits cost tens of thousands of yuan in outside machining in 2023, and tools kept vanishing. Fixes are in-house test parts, less carbon fiber plate, and a named person tracking supplies.
- Management lesson: projects ran late and groups talked too little. Each project now needs a measurable acceptance standard and dates, a shared Feishu document, and a review at a full team meeting every 15 days.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Season goals and progress tracking |
| 9-11 | 2023 faults by robot and lessons |
| 11-16 | 2024 rule changes by robot |
| 16-21 | Infantry plan, schedule, difficulties |
| 21-24 | Hero plan |
| 24-26 | Engineer plan |
| 26-28 | Sentry plan |
| 28-30 | Drone plan |
| 30-33 | Dart plan: mechanical and guided |
| 33-35 | Radar station, custom UI and controller |
| 35-38 | Existing and planned technology by group |
| 39-42 | Development cycle, reviews and testing |
| 43-52 | Roles, recruiting and training |
| 53-55 | Resources, budget and cost control |
| 55-57 | Supply storage, purchase and use rules |
| 58-61 | Publicity and sponsorship |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
