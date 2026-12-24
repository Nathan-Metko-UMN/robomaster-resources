# Sichuan University Huoguo (Hot Pot) Team: RMUC 2024 Season Plan

<!-- source: https://bbs.robomaster.com/article/9582 -->
<!-- section: team-admin/season-plans -->
<!-- about: Sichuan University's RMUC 2024 season plan with a candid 2023 review, robot plans, budget, team roles and sponsorship tiers. -->

Full 80-page season plan by Sichuan University's Huoguo (Hot Pot) team for RMUC 2024, dated December 2023. It covers a frank review of 2023, rule analysis, plans per robot, staffing, budget and sponsorship. It relies on 2024 rules, which later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/13/200626zcc44e98l1q54ozr.attach/%E5%9B%9B%E5%B7%9D%E5%A4%A7%E5%AD%A6-%E7%81%AB%E9%94%85%E6%88%98%E9%98%9F-%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9582) · 80 pages · Huoguo (Hot Pot) Team, Sichuan University · 2024

## Key points

- The team rebuilt from almost no handover in 2023 and has never reached national finals. It blames 2023 results on an unclear season plan: too much focus on infantry, while drone and radar station were dropped and the hero scope was only requested two weeks before the end.
- Testing gaps also cost them. Ramp jumps worked in the lab but not on the field because floor friction differed, the practice power rune was never finished, and the practice outpost was too bulky to carry to the test area.
- Fixes for 2024: Feishu forms for weekly reports, tasks, stock and expenses; three copies of all CAD; Gitflow branches with CI and Docker; small mechanism projects from September to November; and a first winter recruiting round aimed at skill gaps.
- Budget is 100,000 yuan: infantry 25,000, travel 20,000, hero 12,000, engineer 8,000, drone 7,500, sentry 5,000, radar 5,000, dart 2,500, operations 5,000, other 10,000. In 2023 they spent about 140,000 before RMUC travel against a plan of 120,000.
- Infantry: they judge burst-priority shooter mode better than cooling-priority at all stages. Goals are to fit the new 550 mm wide, 450 mm high tunnel, enlarge the magazine, fire above 20 Hz with 8 m spread inside one small armor plate, and hit over 80% with auto-aim at 1 to 5 m.
- Balancing infantry moves from a bench-style two-wheeler to a wheel-legged parallel five-bar design, with a chassis limit of 12 kg and wheel units under 1.4 kg. Control is LQR, with fused speed estimates because wheel slip on projectiles made the 2023 robot diverge.
- Hero: they chose lob shot accuracy over a small tunnel-sized body. Plans include center feed in the chassis, side feed at the gimbal, a flip-in scope, carbon plate with square tube frame, and at least 40% hits on the base. A week-by-week schedule runs from September to April.
- Sentry: Fast-LIO lost tracking under strong vibration with an inverted LiDAR, so they want odometry that survives IMU saturation at about 200 Hz, relocalization at 5 Hz or more, visibility-graph global planning, terrain analysis for slopes, and a behavior tree.
- Engineer: a six-axis arm (yaw-pitch-roll-pitch-pitch-roll) on a lift, with a mecanum chassis and a custom controller using a BMI088 IMU, aimed at level 5 ore exchange. Swerve was rejected on cost.
- Dart launcher: they replace friction wheels with a compound bow, since wheel friction and hardness drift changed each launch. A tension sensor and stepper motor set launch speed, and a ball screw turns yaw.
- Radar station: a 4K camera plus Livox Mid-70 LiDAR, YOLOv5 on TensorRT, then armor plate detection for robot ID and Deep-OC-SORT tracking so an ID survives short occlusions.
- Sponsorship tiers: naming rights above 80,000 yuan, general sponsor above 20,000, brand partner above 5,000. Already secured: six months of 3D printing, 5,000 yuan of CNC and PCB credit, and 8,000 yuan of motors.

## Where to look

| Pages | Topic |
|---|---|
| 6-9 | Team background, season timeline and goals |
| 10-11 | Attendance, progress, finance and lab rules |
| 12-15 | Review of 2023: what worked and what failed |
| 15-18 | Fixes: Feishu system, handover, small projects, practice field |
| 18-24 | 2024 rule analysis by robot |
| 24-30 | Infantry plan |
| 31-34 | Balancing infantry plan |
| 34-38 | Sentry plan and navigation needs |
| 38-43 | Hero plan with weekly schedule |
| 43-45 | Engineer and drone plans |
| 45-48 | Dart, radar station and custom controller |
| 48-56 | Technology inventory and future work |
| 57-62 | Team structure and role descriptions |
| 63-68 | Resources, budget and feasibility |
| 69-77 | Publicity plan and merchandise |
| 78-79 | Sponsorship plan and tiers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
