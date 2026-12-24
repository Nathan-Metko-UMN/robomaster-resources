# North University of China 606 Team: RMUC 2022 Season Plan

<!-- source: https://bbs.robomaster.com/article/8712 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2022 season plan from a first-time Championship team, with robot design choices, dart electronics, budget, recruiting requirements and OKR/KPI management. -->

Season plan by the 606 team of North University of China, dated December 2021, for its first University Championship (RMUC 2022). Covers rule changes, plans for every robot, team structure, budget and management. Old: later seasons changed the rules, robot specs and review criteria it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/05/124948zcnr7ylbr7yuaua8.attach/%E4%B8%AD%E5%8C%97%E5%A4%A7%E5%AD%A6606%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A32.pdf) · [Forum post](https://bbs.robomaster.com/article/8712) · 68 pages · 606 Team, North University of China · 2022

## Key points

- Goals: at minimum, finish the season with a full robot lineup; at best, reach the regional top 8 and qualify for the national finals. As a new, low-budget team, they rank stable function and passing the reviews above peak performance.
- Hero: last season's robot was too heavy and clumsy, so weight and suspension come first. Swerve was judged too costly to develop, so they chose omni wheels, with a calculated 35% gain in spinning efficiency. Ramp jumps are also planned.
- Hero wiring: ammo feeds from below, so the slip ring needs a through hole. Camera data bypasses the slip ring to avoid interference, with the camera wired directly on the gimbal.
- Sentry: past faults were a slow gimbal from high rotational inertia, no energy recovery, and no projectile pre-staging, which made firing control imprecise. The new plan uses upper and lower gimbals and recovers energy as the robot reverses on its rail (30 W limit, 200 J buffer).
- Dart: the board combines an STM32H743VIT6, W25Q64 flash, WT931 IMU, TPS736 regulator and HC05 Bluetooth, on a 1S battery. The launcher uses four 3508 motors for launch, a stepper for pitch, a GM6020 for yaw, an RM Type A board and a TB47S battery.
- Embedded control: the team already runs the 3508, 6020 and 2006 motors and has spinning and power limit code. Still to learn: FreeRTOS, state machines, model-based PID tuning, version control, and precise power control through supercapacitor communication.
- Budget: about 70,000 yuan to build all robots, not counting wear and losses. Funding is 70,000 yuan from the university and 3,000 yuan from a sponsor, plus about 20,000 yuan of leftover parts.
- Cost control: each robot group gets a spending cap, while tools and machining stock are shared. The team admits caps may make members too cautious and slow progress, so it plans to adjust the rule as needed.
- Management: leads and main developers use OKRs with weekly updates, where 0.6-0.7 is a good score. Trainees and some regular members use KPIs, with tasks of one month at most, weekly scoring and a signed agreement.
- Tools: Gitee for embedded code and mechanical drawings, GitHub for vision, LCEDA team mode for PCBs, and Feishu for weekly reports, purchase approvals and attendance. Teamcenter was considered for drawings but rejected as expensive and suited to large companies.

## Where to look

| Pages | Topic |
|---|---|
| 7-11 | 2022 rule and field changes |
| 12-13 | Drone and pilot test |
| 14-15 | Infantry |
| 16-17 | Sentry |
| 18-21 | Hero |
| 21-22 | Engineer |
| 23-24 | Dart system |
| 24-25 | Radar station |
| 25-27 | Client UI and custom controller |
| 27-28 | Current skills and skill gaps |
| 29-35 | Team roles and recruiting requirements |
| 36-39 | Training plans |
| 42-51 | Version control, Feishu and task tools |
| 52-56 | OKR and KPI management |
| 56-57 | Links to code and drawings |
| 57-63 | Budget, machining, sponsorship, cost control |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
