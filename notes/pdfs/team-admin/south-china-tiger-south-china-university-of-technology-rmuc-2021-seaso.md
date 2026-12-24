# South China Tiger (South China University of Technology) RMUC 2021 season plan

<!-- source: https://bbs.robomaster.com/article/7702 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2021 season plan from South China University of Technology with robot design goals, per-module cost and time, team roles and sponsorship targets. -->

58-page season plan by the South China Tiger team of South China University of Technology, dated November 2020, for RMUC 2021. It covers rule analysis, robot plans with labor and cost, team structure, inventory, publicity and sponsorship. Later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202011/28/012811e3qfz8gwbqu4qww3.attach/华南理工大学%2B华南虎%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/7702) · 58 pages · South China Tiger, South China University of Technology · 2021

## Key points

- Cost (presumably RMB) and time (in half-months) are listed per module. Regular infantry totals 26,000: gimbal 6,000, chassis 5,000, shooter 10,000, power rune 5,000. Hero is given as 25,000+ and engineer as 26,000+, but their rows add up to 27,000 and 31,000. Most modules get one mechanical and one embedded member.
- The shooter is the longest job on both infantry and hero: 8 half-months, against 3 to 4 for a chassis. The hero gimbal and feed line takes 6 half-months and 12,000, the largest single module cost in the plan.
- Hero shooter targets are 18 m/s and 5 rounds per second. The team planned to pick 3508 motors with low speed ripple above 15 m/s, tune friction wheel spacing to trade speed against stability, and test feed rates step by step at 3 m and 5 m.
- To cut hero gimbal shake, they thickened the key support plates, narrowed the chamber sleeve so each projectile meets the wheels the same way, and used finite element analysis to lighten low-load plates. Ammo is fed from below, with mass kept near the yaw axis.
- The sentry aims for 30 rounds/s using a double-layer feeder wheel and a feed path with few turns. Bearings (2-5-2.5) stand 0.5 mm proud of the plates at corners; the team reports no jams in repeated tests. The hopper holds at least 250 projectiles and sits on the chassis to lighten the gimbal.
- The automatic infantry has two yaw axes: a slow middle one carrying a stereo camera, LiDAR and the onboard computer (the slip ring could not pass USB 3.0), and an upper one for the gun, fed from a 500-round magazine. The radar station uses YOLOv4, an affine transform to a 2D minimap, and stereo depth to correct positions.
- The engineer plan answers a smaller size limit (600 mm start, 1000 mm extended) with air cylinder grippers, a two-axis ore rotator that uses vision to orient the barcode, and rods that expand inside the obstacle block's blind holes.
- The drone is a six-rotor with a full guard, a magazine raised to the propeller plane for steadier flight, and a 20 Hz fire rate. The dart launcher uses a cord-pull launch, gear-driven yaw, lead screw pitch, and magnets to hold the base to the station floor.
- The sponsorship goal is 600,000: one title sponsor at 200,000, one general sponsor at 100,000 and six partners at 50,000 each. Sponsors supplied over half of 2020 funds. The plan admits a recent competition loss may worry them and suggests giving an honest analysis of it.
- Recruiting starts with a study task pack sent out before interviews, then online booking and weighted scoring sheets. Trainees are reviewed on attendance, tasks and team fit; those not suited to competition work move to the project group.
- For knowledge handover, vision and embedded members clean up and comment the year's code, write a README with build steps, and log each hard problem as a blog post. Mechanical members keep test records and past CAD models on a shared drive and a PDM system.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Team culture, goals and meeting routine |
| 8-9 | Main 2021 rule changes |
| 9-14 | Infantry: regular, balancing and automatic |
| 15-18 | Hero design and budget |
| 18-21 | Engineer design and budget |
| 22-24 | Sentry design |
| 24-25 | Drone design |
| 25-27 | Dart and dart launcher |
| 27-28 | Radar station |
| 29-34 | Team roles and hiring criteria |
| 35-37 | Team building and knowledge handover |
| 38-40 | Funding sources and parts inventory |
| 41-44 | Software tools, reference list, finance |
| 45-48 | Publicity plan and calendar |
| 49-53 | Sponsorship targets, benefits and timeline |
| 54-57 | Team rules: recruiting, training, attendance, spending |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
