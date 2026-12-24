# Jilin University TARS_Go: 2024 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/9583 -->
<!-- section: team-admin/season-plans -->
<!-- about: Jilin University's 2024 RMUC season plan, with a frank 2023 review, design choices for every robot, team roles, budget and sponsor packages. -->

69-page season plan by the TARS_Go team of Jilin University, published December 2023 for RMUC 2024. It covers goals, rule analysis, a plan per robot, staffing, budget and sponsorship. These are plans, mostly without test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/14/130746oy93bydne1nbnao9.attach/%E5%90%89%E6%9E%97%E5%A4%A7%E5%AD%A6%20TARS_Go%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9583) · 69 pages · TARS_Go, Jilin University · 2024

## Key points

- The team is candid about 2023: no wins in its regional group (one draw, two losses). A balancing infantry, an engineer, a bottom-feed chassis and a dual-head sentry chassis were built but never became match-ready, wasting money and labor.
- Causes it names: members quitting mid-season, group leads not checking work, no defined milestones or deliverables, loose design review, strength and function tests that slipped, and very little operator practice over a real server and video link.
- Fixes for 2024: progress visible to the whole team in Feishu, drawing versions and reviews in a CAD management tool, and three meetings a week (whole team, group leads, inside each group). Group meetings sit midweek so work is not left to the weekend.
- Infantry: one shared chassis under 550 x 570 mm that accepts mecanum, omni or swerve wheel modules, also meant to serve the sentry. Pitch range moves from 22 deg down / 20 deg up to 16 deg down / 30 deg up.
- Hero: four friction wheels with 98.5 mm spacing chosen after spread tests, and a CNC 6061 barrel with a 120 deg V-groove to center the ball. The goal is spread within a small armor plate at 8 m.
- Hero control: muzzle speed rose about 0.5 m/s in continuous fire as the wheels heated, so wheel speed needs feedback. Lob shots take yaw from the base's dart guide light, range from a laser, and pitch from an RK45 trajectory model.
- Engineer: a SCARA arm was chosen over a gantry or six-axis arm because the ore channel is only 210 x 220 mm and bearings carry the vertical load. A bevel-gear wrist fits in 110 x 100 mm. Target: level 4 exchange within 15 s.
- Engineer suspension: electric push rods shift the linked wheel modules to level the robot when the arm reaches out. 10 mm of travel tilts the body 3.5 deg. A 2023 test of push-pull solenoids to switch suspension modes failed because they were not stiff enough.
- Sentry: Nav2 with two chassis-mounted 2D lidars works for flat RMUL fields but struggles on RMUC slopes and bumpy road, so the plan moves to a 3D lidar flattened to 2D. Decisions use a behavior tree, and the NUC reads referee data directly.
- Drone targets: under 12 kg, 500 rounds in 30 s, no more than 5 jams per 1,000 rounds. Placing the yaw axis inside the magazine cuts the ammo path from seven bends to three, after jams in 2022.
- Budget: the stated total is about 180,000 yuan, including travel and publicity, against 80,000 yuan available. Reused stock and 2023 robots cover much of the gap. The team had no commercial sponsor. Title sponsorship is offered at 50,000 to 100,000 yuan.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Goals, resources and 2023 results |
| 9-11 | Management tools and meeting system |
| 12-13 | Mistakes from the 2023 season |
| 13-17 | 2024 rule analysis |
| 17-21 | Infantry plan and shared chassis |
| 21-27 | Hero: shooter, lob shots, outpost prediction |
| 27-32 | Engineer: SCARA arm and suspension |
| 32-38 | Sentry: navigation, decisions, auto-aim |
| 39-41 | Drone plan |
| 41-43 | Dart and dart launcher plan |
| 43-44 | Radar station plan |
| 44-47 | Operator UI and custom controller options |
| 47-51 | Firmware framework, suspension, wheel-legged and offset-yaw hero ideas |
| 52-57 | Team structure, roles and headcount |
| 58-61 | Inventory, budget and resource analysis |
| 62-68 | Publicity plan and sponsorship packages |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
