# Shanghai University SRM 2020 season plan (RMUC)

<!-- source: https://bbs.robomaster.com/article/6693 -->
<!-- section: team-admin/season-plans -->
<!-- about: Shanghai University SRM's 2020 RMUC season plan, with goals, staffing and cost per robot, plus training, project review and sponsorship plans. -->

A 55-page season plan by Shanghai University's SRM team, updated 28 November 2019 for RMUC 2020. It covers goals per robot, staffing, training, project reviews, budget and sponsorship. It is old: later seasons changed the rules it relies on, and it holds plans, not test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201911/29/154129usowx932nsesj3n0.attach/2020%E8%B5%9B%E5%AD%A3%E4%B8%8A%E6%B5%B7%E5%A4%A7%E5%AD%A6SRM%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/6693) · 55 pages · SRM, Shanghai University · 2020

## Key points

- Robot priority was set by people, money, existing technology and rules: sentry and infantry first; engineer, hero and drone second; dart and radar station last. The team says its 2019 sentry performed badly, with both mechanical and control faults.
- Sentry plan: two 270-degree gimbals that together cover 360 degrees, which avoids slip rings and lets both fire on one target. Goals are over 1.5 m/s on the rail, 25-30 Hz fire rate, hits within 5 m, and a quick-release that cannot fall off the rail.
- Infantry plan: linked adaptive suspension to keep all four mecanum wheels in one plane so it can climb slopes on 40 W. The shooter moves to closed-loop friction wheels, comparing 3508 and 2305 motors, with error under 7% at a 20 Hz feed rate.
- Engineer plan: a rover-style chassis that climbs up or down a step within 5 s, a scissor lift driven by four 25 mm bore air cylinders, a two-axis ammo box gripper with sensors for automatic pickup, and a 17 mm shooter.
- Hero plan: focus on lob shots at buildings, with pitch travel near +45 degrees, bottom ammo feed, 3508 friction motors with gearboxes removed for closed-loop control, 7-8 Hz fire rate, and 2.5-3 m/s under different power limits.
- Dart plan: a stable launch speed of 25 m/s with under 1 m/s variation, and spread within a 100 mm radius. The team calculates only 26 m of ideal range at 16 m/s, so it wants added thrust in flight. Onboard vision must process a frame within 20 ms.
- Radar station plan: two high-resolution cameras at 100 fps or more, with short and long lenses, feeding an RTX 2080 and a NUC. A neural network finds robots, then PnP or a homography maps them to a 2D map. Algorithm work is estimated at 3 months.
- Budget per robot in yuan: infantry 12,700, hero 15,400, engineer 16,600, sentry 13,800, drone 17,500, radar station 15,000, dart 1,200 each for eight. Practice field parts add about 5,000. The infantry total does not match two units at the listed price.
- Staffing is 35 full members plus 20 reserves. Each robot has a lead from each technical group, except the radar station, which lists one lead. The work tables give people, skills, weeks and cost for most modules, which is a useful template for planning.
- Each project needs a written plan with numeric acceptance criteria. The project manager checks progress every 2-3 days, and a separate test group runs acceptance; the builders may only explain how to operate the part.
- New embedded members learn STM32 basics, then build a small Bluetooth-controlled mecanum car for a campus contest, then take on harder tasks using old robots. The plan expects many to drop out during the car stage.
- The college guarantees about 100,000 yuan, and the team seeks 30,000-50,000 from sponsors. It notes that school money is slow to reimburse, and lists sponsor benefits such as naming rights and logos on shirts and robots.

## Where to look

| Pages | Topic |
|---|---|
| 7 | 2020 rule reading and robot priority tiers |
| 7-10 | Sentry goals, parts, staffing and cost |
| 10-12 | Infantry goals, parts, staffing and cost |
| 12-15 | Engineer goals, parts, staffing and cost |
| 15-19 | Hero goals, parts, staffing and cost |
| 19-20 | Drone goals and resources |
| 21-23 | Dart and dart launcher goals and resources |
| 23-25 | Radar station goals and resources |
| 25-26 | Practice field build times and test tools |
| 27-32 | Team structure, roles and weekly meetings |
| 32-34 | Reference sources and collaboration tools |
| 35-39 | Training for embedded, hardware, mechanical and vision members |
| 39-45 | Project approval, tracking and acceptance testing |
| 45-50 | Funds, workspace, tools, parts stock and schedule |
| 50-51 | Budget and cost control |
| 51-55 | Publicity, sponsorship and sponsor benefits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
