# Foshan University Xingshi (Lion Dance) Team: 2024 Season Review

<!-- source: https://bbs.robomaster.com/article/9675 -->
<!-- section: team-admin/knowledge -->
<!-- about: Honest 2024 season review from Foshan University covering what worked and failed on every robot, plus budget, staffing and team rules. -->

Frank 83-page review of the 2024 RMUL and RMUC season by Foshan University's Xingshi team, June 2024. For every robot it compares planned and achieved features, with reasons, plus staffing, money and team rules. Rule analysis covers 2023 to 2024 only; later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202406/29/233601wvvthvf60y4mm8mg.attach/%E4%BD%9B%E5%B1%B1%E5%A4%A7%E5%AD%A6_%E9%86%92%E7%8B%AE%E6%88%98%E9%98%9F_%E6%80%BB%E7%BB%93%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9675) · 83 pages · Xingshi Team, Foshan University · 2024

## Key points

- Results missed the targets: top 32 at the RMUC regional (goal top 8, minimum top 16) and top 16 in RMUL 3V3 at the Guangdong stop (goal top 3, minimum top 16). The team blames little contact with other teams, lost know-how, few veterans and only a small basement test area.
- Main planning mistake: they built new infantry and sentry robots before the 2024 rules came out. No infantry could then fit the new tunnel, so they rebuilt late. A swerve infantry was also dropped halfway. Their advice: only maintain and fix old robots until the rules are published.
- Infantry and sentry moved to omni wheels and a magazine fixed on the yaw axis. Jams remained: TPU feeder fingers deformed permanently and locked up; PP sheet with Teflon tape was better but still jammed. The feeder reached 2000 rounds without a jam only with new fingers and careful assembly.
- Infantry control: a power loop based on a fitted motor power model replaced PID on capacitor voltage and stopped unwanted supercapacitor drain. IMU drift was cut with a 10 s startup calibration, a 30 Hz low-pass filter and exact time steps for the attitude solver.
- Sentry: the shooter hit a small armor plate about 85% of the time within 5 m, but autonomous auto-aim hit only about 30%. Twin barrels were dropped because the extra inertia made yaw hard to control. Mid-360 navigation worked but sometimes ran away, blamed on an unstable LiDAR-to-computer link.
- Hero: center feed was abandoned after two feeder wheel versions, because projectiles jammed on the climb through the slip ring once the gimbal was attached. The team returned to rear feed. Four friction wheels held muzzle speed within about ±0.3 m/s once warm.
- Engineer: a 5-axis arm on a gantry plus a 3-axis helper arm proved unreliable at storing ore and pulling gold ore out. The custom controller, a small copy of the arm with AS5600 encoders, had lag and packet loss through the referee system. A badly placed video link camera also slowed exchange.
- Drone: carbon plate, a compact frame and 6 batteries instead of 4 gave about 15 min of flight and hover drift under 30 cm without wind. It hit a fixed target at 5 m up to 80% of the time. Auto-aim was dropped: the kit weighs 600 g and under 0.3 kg of weight margin was left.
- Dart: unguided darts hit the outpost in 1/2 to 3/4 of test shots. One-piece TPU bodies outlasted PLA bodies with removable fins. An asymmetric yaw screw limited aiming on the red side, so members had to adjust the launcher by hand.
- Money: match robots, travel, operations and field cost about 62,600 yuan against a 75,000 yuan budget, itemized by robot and trip. Savings came from a CNC shop at half the old price, fiberglass plate at 60-70% of market price, hand-drilled aluminum tube and a homemade power rune for under 700 yuan.
- People: about 170 members at the start fell to about 40, a loss the team puts at 76.5%. Reasons given are the steep entry level, year-long pressure, repetitive work, weak school support and little sense of belonging. Rules worked only when a named person enforced them.

## Where to look

| Pages | Topic |
|---|---|
| 7-15 | Goals, results, reasons for failure, team building |
| 16-23 | Rule changes from 2023 to 2024 and their effects |
| 23-31 | Infantry: planned and achieved features, lessons |
| 31-38 | Sentry: feed, auto-aim, navigation, lessons |
| 38-44 | Engineer: arms, ore storage, custom controller |
| 44-48 | Hero: failed center feed, shooter, staffing |
| 48-52 | Drone: frame, batteries, center feed, gimbal |
| 52-56 | Dart and dart launcher: materials, tuning, tests |
| 56-58 | Radar station with stereo camera |
| 59-65 | Team structure, roles, reasons members leave |
| 66-71 | Funds, equipment list, software tools, links |
| 72-76 | Budget tables and ways to cut cost |
| 77-81 | Team rules: approvals, attendance, meetings, penalties |
| 82 | Patents and 2021 vision open-source link |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
