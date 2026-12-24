# Tongji University SuperPower: RMUC 2021 Season Plan

<!-- source: https://bbs.robomaster.com/article/7650 -->
<!-- section: team-admin/season-plans -->
<!-- about: Tongji SuperPower's 2021 season plan: design changes for every robot, schedules, cost estimates, sponsorship, member scoring and lab rules. -->

Full season plan by Tongji University's SuperPower team for RMUC 2021, dated November 2020. It covers design goals for every robot, schedules, budgets, sponsorship and team rules. It is a plan, not a results report, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202011/23/123649w75xja7e725gee4j.attach/%E5%90%8C%E6%B5%8E%E5%A4%A7%E5%AD%A6%20SuperPower%E6%88%98%E9%98%9F%20%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3%EF%BC%88%E5%BC%80%E6%BA%90%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/7650) · 68 pages · SuperPower, Tongji University · 2021

## Key points

- Rule reading: automatic income totals only 900 coins, barely enough for the hero's shots, so the team treats mining as essential. It expects the opening fight for the central ore to shape the next 2 minutes and calls the engineer the key robot of the season.
- Infantry: moves from side feed to bottom feed to cut pitch inertia, with the ammo channel passing through the yaw axis. The 2020 direct GM6020 gimbal-to-chassis joint tended to break, so the motor is offset with a belt and a separate bearing carries the gimbal load.
- Infantry fixes: the one-piece motor mount added weight and width without the hoped-for benefit, so wheels move to expansion-sleeve couplings with thin-wall bearings. Micro switches will be tried in place of ball plungers that loosen. Gimbal goals are under 100 ms for the largest move and overshoot within 5%.
- Automatic infantry and drone: the gimbal operator would send target points to the automatic infantry through the radar station, with LiDAR mapping for navigation. The drone gets a full propeller guard, and moves to six rotors only if the guard costs too much thrust.
- Hero: a lighter bottom-feed 42 mm design without the second feeder wheel. It adds bearings in the ammo channel against jams, an offset pitch motor, a step-climbing device, and a friction wheel test rig to choose wheels.
- Engineer: a 4-degree-of-freedom arm with an underactuated claw, a depth camera and ROS MoveIt for autonomous ore pickup. The frame changes from all-welded aluminum tube to tube and composite plate joined by glue and rivets, because welding heat distorts it.
- Sentry: two gimbals. The lower one covers ground targets; the upper one intercepts darts and fires lob shots at robots on high ground. A spring buffer under the chassis speeds up reversals at the rail ends, and slack belts get tensioners or are replaced by metal gears.
- Dart: only a hand-loaded rubber band launcher and a printed shell existed, and darts rolled in flight. The plan is two friction wheel stages pushing a slider on a linear rail, a carbon fiber plate body, OpenMV guidance and a range of at least 25 m.
- Radar station: YOLO detection was still below the team's 24 fps minimum and tested only on match video. Free Google Colab sessions kept disconnecting during training, so they planned to train on their own laptops.
- Money: 150,000 yuan from the school plus 10,000 yuan from an advisor. Purchases above 500 yuan per item generally need advisor approval as well as the captain's. The sponsorship goal is over 100,000 yuan; ADI gave 50,000 yuan in the 2019 season.
- People: 112 members, with 60 competition places and 35 reserve places. The four technical groups are ranked on 50% project performance, 30% assigned work and 20% attendance and duty. Members owe at least 8 hours a week in the lab.
- Tools: the team is moving from Baidu Netdisk and QQ/WeChat to Feishu for files, chat and approvals, and from GitHub to Gitee for vision code. Vision members push code at least weekly and report every two weeks.

## Where to look

| Pages | Topic |
|---|---|
| 8-9 | Reading of the 2021 rules |
| 9-12 | Infantry: changes, costs, schedule |
| 12-14 | Automatic infantry |
| 14-16 | Hero |
| 16-21 | Engineer and ore arm |
| 21-23 | Sentry with two gimbals |
| 24-25 | Drone |
| 25-28 | Dart and dart launcher |
| 28-30 | Radar station |
| 31-34 | Team structure and knowledge handover |
| 35-42 | Equipment list, software tools, scheduling |
| 42-44 | Finance and purchasing |
| 45-50 | Publicity and sponsorship |
| 51-58 | Design reviews, progress tracking, testing |
| 58-62 | Recruiting and training goals |
| 62-67 | Scoring, expenses, archives, lab rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
