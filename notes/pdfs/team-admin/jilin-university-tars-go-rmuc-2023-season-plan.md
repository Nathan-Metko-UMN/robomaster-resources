# Jilin University TARS_Go: RMUC 2023 Season Plan

<!-- source: https://bbs.robomaster.com/article/9236 -->
<!-- section: team-admin/season-plans -->
<!-- about: Jilin University TARS_Go's RMUC 2023 season plan: designs and schedules for each robot, plus training, budget and team rules. -->

82-page season plan by team TARS_Go of Jilin University for RMUC 2023, dated December 2022. It covers rule analysis, a plan for each robot, staffing, training, budget and team rules. It relies on 2023 rules, which later seasons changed, and describes plans rather than test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/22/011023o0kes33pfqekcpe8.attach/%E5%90%89%E6%9E%97%E5%A4%A7%E5%AD%A6%20TARS_Go%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9236) · 82 pages · TARS_Go, Jilin University · 2023

## Key points

- Goal: reach the national top 32. The team had 53 active members and admits that schedule control was its weak spot, so the plan adds clock-in machines, a member website and weekly reviews.
- Infantry: moves armor detection from classical vision to deep learning, aiming for 98% accuracy, and expects a new anti-spinning algorithm to raise hit rate by 20%. Last season's detection did poorly under strong field lighting.
- Infantry failures admitted from last season: loose wheel-module screws stopped a rear wheel on No. 3, and software bugs caused deaths from exceeding the power limit and barrel heat. Fixes are modular wheel units and reworked power control.
- Hero: switches from gooseneck to side ammo feed so the feed path keeps a constant length as pitch changes. A friction-wheel stop with a microswitch holds single rounds, and a zero-free-length spring offloads the pitch motor.
- Hero lob shots: the target is about 20 m away, too far for the team's usual vision ranging, so it plans a laser rangefinder plus a fitted trajectory model that includes air drag.
- Engineer: six-degree-of-freedom arm with a palletizer-style linkage, a two-axis wrist and suction cups. Together with the arm, the chain lift should catch ore at 900+ mm and the timing-belt extension should reach 1100+ mm. A new sideways axis avoids dead spots at the exchange station.
- Sentry: two gimbals, one behind the other, on a mecanum chassis. Navigation uses D* Lite for global and TEB for local planning, with fused LiDAR and visual SLAM, a behavior tree, ROS and Gazebo. This stack was being built from zero.
- Drone: target mass is under 12 kg, against 14.5 kg recommended for its power system. Moving the yaw axis inside the magazine cuts feed elbows from seven to three, after jams in 2022. Goal: at most 5 jams per 1,000 rounds.
- Dart: keeps friction-wheel launch although the 2022 version worked poorly. Lead screws set yaw and pitch (25-45 degrees), driven by M2006 motors. K210 guidance could see the guide light but not reliably; the team expected to need two years.
- Suspension idea: a linked (non-independent) design keeps the rods on each side in line, and an electromagnetic lock switches it to independent mode for bumpy road. Drawings are on pages 37-38.
- In-house tools released on the RoboMaster forum: LinkScope, a software oscilloscope built on OpenOCD, GDB and Qt, and MotorController, a PC program that lets members outside the embedded control group run motors over USB.
- Management: core members must log 20 hours a week and trainees 9. Listed funds are 60,000 yuan from the university and 10,000 yuan from sponsors. Purchases need approval first, and orders above 1,000 yuan need an invoice plus payment and order screenshots.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Season goals |
| 10-11 | 2023 rule analysis: technical and tactical |
| 12-15 | Infantry plan and schedule |
| 15-18 | Sentry plan and schedule |
| 19-22 | Hero: side feed, lob shots, schedule |
| 23-26 | Engineer: arm, lift, schedule |
| 26-29 | Dart launcher and dart body |
| 29-31 | Radar station |
| 32-34 | Drone |
| 35-36 | Operator interface and in-house tools |
| 37-42 | New mechanical designs and vision work (embedded part withheld) |
| 43-49 | Team structure, roles and headcount |
| 49-53 | Recruiting and training timetables |
| 54-63 | Resources, software tools, reference links, funding |
| 64-70 | Publicity calendar and sponsorship |
| 71-81 | Team rules: attendance, spending, inventory, safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
