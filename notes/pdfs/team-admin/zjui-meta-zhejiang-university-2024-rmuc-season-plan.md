# ZJUI META (Zhejiang University) 2024 RMUC Season Plan

<!-- source: https://bbs.robomaster.com/article/9545 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2024 season plan from a small Zhejiang University team, with a 100,000 yuan budget, plans for every robot, and frank lessons from 2023. -->

Season plan for RMUC 2024, dated December 2023, by META, the team of Zhejiang University's joint institute with UIUC. It covers every robot, staffing, budget and sponsorship for a small, low-budget team. It holds plans, not test results, and its rule analysis applies to the 2024 season only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/06/170502iyi77oyprv5e4wjh.attach/%E6%B5%99%E6%B1%9F%E5%A4%A7%E5%AD%A6ZJUI%20META%E6%88%98%E9%98%9F%202024%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9545) · 43 pages · META, ZJU-UIUC Institute (Zhejiang University) · 2024

## Key points

- Small-team context: META missed the 2023 regionals but took a second prize in the 3v3 RMUL. Third-year students go abroad on exchange, so second- and fourth-year students carry the work, often in several roles. 2024 is framed as a transition year to complete a first full lineup.
- Admitted mistakes: nobody tracked rule news over the summer, so work on a rail sentry was wasted. Late mechanical work left the embedded and vision groups idle. The fixes are 2-3 people following official news and early wood or acrylic prototypes for code testing.
- Match and workshop lessons: poor maintenance documents led to a referee system disconnect and a knocked-off armor plate at the Shanghai RMUL. Plates and tubes cut on a homemade CNC to save money were poor and slowed the work, so outsourcing became the main route.
- Budget is 100,000 yuan: engineer 20,000, sentry 15,000, infantry 10,000, radar station 10,000, hero, drone and dart 5,000 each, operations 5,000, travel 25,000. Last season travel took 41,200 of 100,000, blamed on too many attendees and a long stay in Shenzhen.
- Infantry: supply dropped from 1,500 to 400 projectiles and the new tunnel limits size to 550 x 450 mm, so the plan is larger magazines and a lower gimbal mount. A test rig with adjustable friction wheel spacing will be used to steady muzzle speed, judged by the standard deviation over 15 shots.
- Balancing infantry: with no prior experience, the team first builds a small two-wheel-legged robot and studies LQR control, then adapts Shanghai Jiao Tong University's open-source design. Hero: a new feeder wheel to stop jams and a redesigned gimbal that can raise its barrel; an air-powered shooter only if time allows.
- Engineer arm: a SCARA layout (one 500 mm linear joint, two 215 mm links) plus a spherical wrist. Reasons given are a cylindrical workspace, less joint torque, arm weight carried by the frame and more ore storage. The suction target is 60% vacuum within 0.5 s, on a swerve chassis.
- Sentry: omni wheels with independent vertical suspension, two barrels fed by external carbon fiber ammo chains, and a mini PC on the yaw axis to cut inertia. A low-mounted Livox Mid-360 feeds mapping, with Nav2 on ROS 2 for navigation.
- Drone: six rotors on 12S power, DJI N3 flight controller with optical flow for indoor hover, and a 1,500-round magazine. Design targets: 15 kg takeoff weight with a full magazine, and 8 minutes of flight at 13 kg with it empty. Limited yaw travel replaces a slip ring to save weight.
- Dart: the priority is a repeatable unguided dart, with at least one outpost hit per launch window. Launcher work covers a better slide and buffer, adjustable pitch, a laser aiming aid and gravity-drop loading. Guided darts steered by servo fins are only at an early design stage.
- Sponsorship tiers: title sponsor from 30,000 yuan, general sponsor 10,000-20,000, partner 5,000-10,000, each with listed benefits such as logos and campus publicity. The team openly says it has little to attract companies yet.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Goals, team constraints, planned breakthroughs, progress tracking |
| 7-8 | Review of last season and lessons |
| 8-9 | 2024 rule changes and their effects |
| 9-12 | Infantry and balancing infantry |
| 13-15 | Hero |
| 15-19 | Engineer arm, suction, swerve chassis, custom controller |
| 19-22 | Sentry |
| 22-25 | Drone |
| 25-28 | Dart and dart launcher |
| 28-29 | Radar station |
| 29-30 | Operator UI, custom controller, semi-automatic mode |
| 30 | Shared technology: supercapacitor board, SLAM module, suspension |
| 31-34 | Team roles, requirements and headcount |
| 35-37 | Past spending, inventory, budget and risks |
| 38-39 | Publicity plan and merchandise |
| 40-42 | Sponsorship targets and tiers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
