# Chang'an University VGD 2023 Season Review: Robots, Team Management and Budget

<!-- source: https://bbs.robomaster.com/article/9378 -->
<!-- section: team-admin/project-management -->
<!-- about: Chang'an University VGD's 2023 season review: what worked and failed on each robot, plus staffing, attendance rules, purchasing and budget figures. -->

A 73-page self-review by the VGD team of Chang'an University, published July 2023. It compares planned and actual results for every robot, staffing, team rules and spending in the 2023 season. Rule-specific parts (ore exchange, sentry, power rune) reflect 2023 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202307/16/145957j6qzyelql92xdiie.attach/%E9%95%BF%E5%AE%89%E5%A4%A7%E5%AD%A6VGD%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E6%80%BB%E7%BB%93%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9378) · 73 pages · VGD, Chang'an University · 2023

## Key points

- Result: the team advanced from its RMUC regional group after three seasons without a win, reaching the top 16 of the northern region but missing nationals. It credits reliability: only one match had a robot lost to a remote-control dropout.
- Infantry: a two-sided adaptive chassis cost 4 months on its first version, with drawing difficulties and assembly errors from poor material choice. The team switched to a one-sided version, whose frame survived 13 matches. Ramp jumps stayed unreliable.
- Hero: three ball plungers center the projectile and a microswitch stops it for single shots, giving a small-armor-plate spread at 8 m. Outpost hits were about 40% from the sniper point and over 90% from a closer spot, so operators trained at 7 m.
- Hero mistake: at 28.5 kg it was 2.5 kg heavier than the year before and could not climb the ring highland in matches. Terrain tests began only about a week before competition and ignored collisions with other robots.
- Engineer: a gantry with a multi-axis suction cup was chosen over an arm. It caught falling gold ore about 90% of the time, took small-island ore in 3 s after alignment, and did level 3 exchange in roughly 15-30 s. Level 4 failed for lack of a yaw axis. Gyroscope anti-tip code prevented rollovers in hard stops.
- Supercapacitor: never used in a match. The in-house board had no output current sensing, its CAN link (TJA1050) never worked, and low capacitor voltage could restart the ESCs. Two parallel relays keep the chassis powered if the board fails.
- Sentry: omni wheel chassis based on an open-source design from Harbin Institute of Technology (Shenzhen), with a long-barrel shooter and stable auto-aim. Self-navigation failed: no SLAM experience, and a cheap 2D LiDAR too inaccurate for mapping.
- Dart: work on wing shapes and a test rig came before the launcher design. The team reports at least 3 of 4 hits on a 350 mm target beyond 16 m, and at least 1 of 4 beyond 25 m, but says accuracy in matches was not assured. Guided darts were dropped for lack of time and money.
- Drone and radar station: the drone never played a match. A crash broke two motors, the replacement power set came late, and indoor hover stayed unstable. The radar station, handed to one trainee in May, could only spot enemies at one fixed location.
- Management: 20 h per week for full members and 10 h for trainees, with clock-in and weekly reports, put progress almost two months ahead of the prior season. Near competition the system became a burden and was mostly dropped.
- Money: about 82,000 yuan available and 81,356 yuan spent. After order mistakes cost several thousand yuan the season before, purchases needed project manager and finance approval. Infantry cost rose from a planned 12k to 30k yuan after a move to carbon fiber and black fiberglass.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Season goals, technical targets and why they were missed |
| 9-12 | Lessons by group, including supercapacitor board faults and advice |
| 12-21 | Lab, attendance, recruiting, training and season timeline |
| 22-26 | Team culture activities by quarter |
| 27-33 | 2023 rule reading and infantry review |
| 33-36 | Sentry review |
| 37-42 | Engineer review |
| 42-45 | Hero review |
| 45-48 | Drone review |
| 48-50 | Dart review |
| 50-51 | Radar station review |
| 52-54 | Roles and requirements for each position |
| 55-61 | Resources, DingTalk, file storage and Gitee use |
| 62-65 | Budget against actual spending, cost control |
| 66-71 | Team rules: project approval, attendance, purchasing, materials |
| 72 | Patent applications and paper |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
