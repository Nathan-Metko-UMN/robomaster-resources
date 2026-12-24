# Evolution (Guilin Univ. of Electronic Technology) RMUC 2020 Season Plan

<!-- source: https://bbs.robomaster.com/article/6665 -->
<!-- section: team-admin/season-plans -->
<!-- about: A 2020 RMUC season plan with goals per robot, itemized parts budgets, training stages, review steps and a sponsorship plan. -->

105-page season plan the Evolution team shared in November 2019 for RMUC 2020: rule reading, goals per robot, staffing, training, schedules, budget and sponsorship. It holds targets, not results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201911/28/122336dlg0djs0w8z0a6mt.attach/%E6%A1%82%E6%9E%97%E7%94%B5%E5%AD%90%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6Evolution%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/6665) · 105 pages · Evolution, Guilin University of Electronic Technology · 2020

## Key points

- Itemized parts budget in RMB: infantry 31,120; hero 37,460; engineer 39,810; sentry 42,800; drone 43,410; dart system 15,350; radar station 17,910. That adds up to about 228,000 for one of each. The planned R&D ceiling is 500,000, with at least 100,000 of it from sponsors.
- Infantry frame lesson: the 2019 welded aluminum frame broke because uneven welds loaded it unevenly, and its wheels splayed outward. The 2020 frame uses two layers of one-piece aluminum square tube joined by machined parts, with the suspension acting above the chassis.
- The supercapacitor energy limit fell from 10,000 J to 2,000 J, so the team moved from 2.7 V 120 F cells in 11S2P to 3 V 50 F in 9S or 2.7 V 50 F in 11S. They treat the bank as a buffer for power peaks and ramp jumps, not as a battery.
- Electrical plan: drop the robot-wide 5 V supply and give every board its own switching regulator rated to 40 V input. Motors sit on CAN1, other devices on CAN2. RMD-L gimbal motors draw more than the power management module's gimbal output allows, so the power distribution board needs an extra current circuit.
- Low early chassis power limits led them to favor torque and acceleration over top speed. They also planned a full 3-axis gyro solution on the chassis to detect mecanum wheel slip.
- Sentry targets: two independent 360-degree gimbals driven by timing belts, the lower for ground targets and the upper for shooting down darts and adding damage. Goals were 20 rounds/s without jams, hits within a 10 cm circle at 8 m, and about 13.5 kg total mass.
- The engineer's ammo box grabber changes from a rotary air cylinder to an M3508 motor for more torque and position control, at the cost of harder tuning. The team admits that failed 2019 handoffs to the hero spilled many projectiles and delayed its ammo supply.
- Auto-aim targets for infantry and hero: stable armor plate detection within 3 m and over 90% recognition accuracy from 3 to 7 m, using a Dahua A5201CU150 camera and a Jetson TX2. The drone goal is over 80% hits on armor plates 5 m away.
- Operator training starts without robots: aim trainer and CS:GO sessions at least four times a week, plus rules exams. Later tests are timed driving courses with a 5 s penalty per obstacle touch, then set duels such as one hero with 15 rounds against two infantry with 250 rounds each.
- Management rules: work items are tracked in ONES and updated daily or every two days, and a project can be stopped after three failed reviews. Two members are voted best each week until mid-season, and anyone never chosen loses their place in the competition.

## Where to look

| Pages | Topic |
|---|---|
| 8-11 | 2020 rule changes as read by managers, operators, mechanical, embedded and vision |
| 12-19 | Drone and sentry: analysis, targets, resources, dates |
| 19-25 | Engineer and radar station: analysis, targets, resources, dates |
| 25-31 | Hero and dart system: analysis, targets, resources, dates |
| 31-37 | Infantry: frame redesign, gimbal layout, parts and skills needed |
| 38-40 | Workspaces, practice field props and power rune prop budget |
| 41-51 | Team structure, job descriptions, group sizes and culture |
| 52-62 | File sharing, software used by each group, project tracking |
| 63-71 | Training stages and tests for each group, including operator drills |
| 72-78 | Mechanical and embedded milestone dates per robot |
| 79-83 | Review, progress tracking, testing and member evaluation |
| 84-89 | Tools, official parts stock, staffing and work periods |
| 90-96 | Itemized parts budget per robot and cost control |
| 97-104 | Publicity calendar, sponsor benefits and sponsorship timeline |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
