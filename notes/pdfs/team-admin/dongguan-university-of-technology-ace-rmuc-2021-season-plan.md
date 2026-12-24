# Dongguan University of Technology ACE: RMUC 2021 season plan

<!-- source: https://bbs.robomaster.com/article/7759 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2021 season plan from Dongguan University of Technology's ACE team, with goals and budgets per robot, staffing and an operator training table. -->

53-page season plan by team ACE of Dongguan University of Technology, written in late 2020 for RMUC 2021. It covers goals per robot, schedule, budget, team structure, operator training and sponsorship. It is old: later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202012/07/154606ojijvqzrqcydbkyj.attach/%E4%B8%9C%E8%8E%9E%E7%90%86%E5%B7%A5%E5%AD%A6%E9%99%A2_ACE_%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/7759) · 53 pages · ACE, Dongguan University of Technology · 2021

## Key points

- Strategy: ACE judged itself not technically strong enough for balancing or fully automatic infantry in 2021, treated both as reference only, and put the effort into operator practice instead.
- Schedule: infantry, hero and engineer get a first version from mid-November to mid-January, a second from mid-February to mid-March, and a complete regional-ready robot by the end of March. The sentry starts earlier, with a chassis due by the end of November. The drone runs from early November to early April.
- Infantry: four-wheel, manually driven, with two gimbals, a bottom ammo feed with a large magazine, and spinning. The first gimbal can fire automatically, so the operator can focus on driving in team fights or while retreating.
- Hero: built around lob shots, because the 2021 rules rewarded long-range fire. The first-version target is 100% hits on a small armor plate within 5 m while stationary; the second adds supercapacitor climbs of 10-15 degrees.
- Shared electronics: a common STM32F4 core board with expansion boards per robot type, so a failed core can be swapped quickly. A separate STM32F1 gyro board computes the angles to take load off the main controller.
- Engineer: first version aims at one-button ore pickup on the resource island, adjusting the ore to any of its 6 faces, and towing dead robots. The second adds pickup from the ground, obstacle block carrying, and two grabs per alignment.
- Sentry: a single direct-drive motor keeps the chassis light, and two parallel barrels sit on a short lower gimbal. Drone: six rotors, full guard, 500 projectiles, and a flight time goal above 7 minutes.
- Cost: adding up the chart labels for both versions gives roughly 23,100 yuan for the engineer, 22,900 drone, 19,600 infantry, 15,300 hero, 9,000 sentry, 8,000 radar station and 5,300 dart. These sums are ours, not the team's.
- Operator training: a table sets hours per day for each skill, such as 0.5 h each for infantry shooting on the move and power rune practice, and 0.5 h for hero lob shots. Until the first robots exist, the crew plays CSGO together 24 h a week.
- Staffing: full members plus trainees are 4+6 mechanical, 8+8 embedded control, 3+7 vision and 3+5 in a game group that builds a match simulator in Unreal Engine 4 and Unity. A 5-person operator group was new this season.
- Mistakes admitted: poor results in 2018 and 2019 are blamed on weak early planning, robot performance and operator problems. Design changes also went unrecorded, so the plan is for each group to write technical standards, such as one connector type.

## Where to look

| Pages | Topic |
|---|---|
| 7 | Season goals: trainee pipeline, tools, technical standards |
| 8 | Reading of the 2021 rules and strategy choices |
| 9-12 | Infantry: design, schedule, budget |
| 13-15 | Hero: design, schedule, budget |
| 15-18 | Engineer: design, schedule, budget |
| 19-21 | Sentry: design, schedule, budget |
| 21-24 | Drone: design, schedule, budget |
| 24-27 | Dart and dart launcher |
| 27-28 | Radar station |
| 29-30 | Practice power rune |
| 30-32 | Overall schedule, staffing, game group |
| 33-35 | Operator training hours and test approach |
| 36-39 | Team structure, recruiting criteria, group duties |
| 40-46 | Labs, parts list with prices, software tools, forum links |
| 47-51 | Publicity and sponsorship plan |
| 51-53 | Review rules and closing look back at past seasons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
