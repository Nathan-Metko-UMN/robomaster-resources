# Tianjin University Beiyang Jijia RMUC 2024 season plan

<!-- source: https://bbs.robomaster.com/article/9562 -->
<!-- section: team-admin/season-plans -->
<!-- about: Tianjin University's 2024 RMUC season plan, with a candid review of its winless 2023 regional, dated plans for each robot, a budget and sponsor tiers. -->

Season plan by Tianjin University's Beiyang Jijia team for RMUC 2024, released December 2023. It covers a frank review of a failed 2023 season, plans for every robot, team structure, budget and sponsorship. It relies on 2024 rules, and later seasons changed them.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/07/173305ci775egoi4n60k7n.attach/%E5%A4%A9%E6%B4%A5%E5%A4%A7%E5%AD%A6%E5%8C%97%E6%B4%8B%E6%9C%BA%E7%94%B2%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9562) · 73 pages · Beiyang Jijia, Tianjin University · 2024

## Key points

- The team went eight regional matches without a win in 2023. It blames poor schedule control (the first engineer robot was only built in April), almost no testing, and decisions made by the project manager or a handful of people.
- Costly 2023 mistakes: large spending on bulky AGX computers for infantry without enough attention to auto-aim stability, a sentry computer that failed just before the event and cost it navigation, and a hero without auto-aim for the outpost.
- Fixes for 2024: a 4-person project management group covering mechanical, embedded control and vision, group decisions on major issues, rule-reading records, ONES for task tracking, and weekly lead meetings (twice weekly in holiday camps).
- Each robot has a dated schedule from October to June, split by technical group. Most schedules pair goals with a check such as an approved drawing, test report or video, which makes a reusable planning template. The hero and radar station schedules only list tasks.
- Sentry: swerve chassis, bottom ammo feed, 800-1000 round magazine, AGX Orin plus Xavier NX, Mid360 LiDAR on a yaw-following platform, and four cameras for all-round sensing. Software is FAST-LIO2, fastlio_localization and the CMU exploration framework.
- Engineer: a SCARA-type arm with an added lift axis, chosen because a serial 6-axis arm struggles to cover the needed workspace within the size limits. The goal for regionals is reliable level 4 ore exchange, with wear parts replaceable in 3 minutes.
- The custom controller is basically a handheld camera whose pose the arm tip follows. Pose can come from visual odometry, encoders or a gyro, and commands travel over the video link using the referee system protocol.
- Dart: switch from friction wheels to a tension-spring launcher because other teams' data suggested less spread. They would first rebuild the Nanjing University of Aeronautics and Astronautics design with a force sensor, ideally reaching 100% outpost and 50% fixed base target hits.
- Hero: compare two-stage and single-stage friction wheels, build a recoil damper, use trailing-arm suspension with mecanum wheels, and vary spin speed at random to confuse enemy auto-aim. Outpost shots are timed to when a plate reaches the rotation center.
- The budget table totals 184,865 yuan: travel 78,400, engineer 35,950, infantry 19,800, drone 13,866, hero 13,263, sentry 10,366, dart 6,350, radar station 4,370, operations 2,500. A Tianjin electric vehicle company sponsors the team with 150,000 yuan per year.
- Recruiting drew over 800 people into the interest group. After screening, 30+ mechanical, 20+ embedded control and 15+ vision newcomers remained. The team rates in-person talks with robot demonstrations as its most effective channel.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Season goals and main technical targets |
| 8-15 | Review of the 2023 failures and list of features to deliver |
| 15-18 | Team's reading of the 2024 rule changes |
| 18-24 | Infantry needs, schedule and staffing |
| 24-28 | Hero needs, schedule and staffing |
| 28-32 | Engineer needs, schedule and staffing |
| 32-39 | Sentry design, software and schedule |
| 39-42 | Drone needs and schedule |
| 42-46 | Dart and spring launcher plan |
| 46-48 | Radar station design and schedule |
| 48-49 | Custom controller and spring-driven projectile launcher idea |
| 50-56 | Team roles, meeting system and headcount per robot |
| 56-60 | Recruiting, training charts and promotion |
| 61-65 | Lab layout, funding, budget and resources |
| 66-68 | Publicity targets, calendar and merchandise |
| 68-72 | Sponsorship benefits and tiers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
