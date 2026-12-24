# Beijing Institute of Technology DreamChaser: RMUC 2023 Season Plan

<!-- source: https://bbs.robomaster.com/article/9234 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2023 season plan from Beijing Institute of Technology's DreamChaser, with robot targets, schedules, 2022 design faults, training, budget and team rules. -->

A 92-page season plan published in December 2022 by the DreamChaser team of Beijing Institute of Technology for RMUC 2023. It covers goals, rule analysis, targets and schedules per robot, staffing, training, budget and team rules. Later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/21/214753c42oe5776l8bvvoe.attach/北京理工大学%2B追梦%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9234) · 92 pages · DreamChaser, Beijing Institute of Technology · 2023

## Key points

- Goals: top eight at the regional and top 16 at the national finals. Resources: over 400,000 yuan a year from the school, a 90 square meter lab and a half-size RMUC practice field. Developers: 11 mechanical, 6 embedded control, 4 circuit, 5 vision, plus 5 advisers.
- Mecanum infantry targets: 3 m/s on flat ground, 2 m/s on bumpy road, 1.5 r/s spinning on flat ground, and a stable ramp jump from a 3 m run-up. Spread must stay within a large armor plate at 7 m, with over 70% hits on a strafing infantry at 5 m.
- Balancing infantry: the hub-motor version drives, but the whole body shakes hard at certain gimbal angles. Once that is mature, work moves to a wheel-legged version. The omni wheel chassis must spin at 2.0 r/s or more to justify itself over mecanum.
- Sentry, newly free to drive on the ground in 2023: one gimbal with two parallel barrels and a round omni wheel chassis. A 700-projectile magazine on the pitch axis would upset it, so placement is still open. LiDAR corrects inertial drift. Logic: hold the high ground, then the patrol zone once the outpost falls.
- Engineer: a multi-axis arm was rejected over the 1200 x 1200 x 1000 mm limit. Six degrees of freedom come from chassis yaw, lift, forward reach and a yaw-pitch-roll wrist with a vacuum suction cup. A motion-sensing custom controller is planned because joysticks suit wrist angles poorly.
- Engineer faults from 2022: wheel modules shifted sideways, the aluminum square tube frame bent, and a heavy suction module tipped the robot forward. The 6020 pitch motor (1.2 N·m) was too weak, so a 3508 (3 N·m) replaces it.
- Dart launcher faults from 2022: yaw jitter with a 6020 motor, a long rail holding four darts that made pitch shake, and a rigid frame with no way to absorb shock. Fixes: self-locking lead screw driven by a 3508, shorter rail with a loader, and near-critical spring damping that settles within 2 s.
- Hero: the 2023 rules cut the base shield to 250, so one lob shot can break it. Plans include a chassis with switchable suspension modes and ride height, a three-friction-wheel shooter that spins the 42 mm projectile, and a lead screw gimbal to resist recoil.
- Radar station targets: over 90% recognition accuracy, over 10 fps, under 3 s delay. Weak long-range detection leads to plans for Livox depth fusion, a small-target layer and two focal lengths. Drone targets: 500 projectiles in 25 s, spread within a small armor plate at 8 m, 80% hits on a moving infantry.
- Recruiting funnel: a free four-week public course, a campus robot contest, then a winter training camp with set tasks per group. Covid pushed the 2022 contest into 2023. The document lists each group's course topics, entry tests and camp tasks.
- Weekly rhythm: written reports on Wednesday, technical group meetings Wednesday to Thursday, leaders and project meetings on Saturday, full team on Sunday. Full members owe 20 hours a week and trainees 16. Three warnings mean removal.
- Cost control: test structures in fiberglass plate on the team's own engraving machine, and order carbon fiber only for proven designs. Purchases need a design document and parts list approved by captain and adviser. The sponsorship goal is 100,000 yuan, with title sponsorship from 50,000.

## Where to look

| Pages | Topic |
|---|---|
| 8-11 | Resources, technical status and season goals |
| 19-24 | 2023 rule changes and analysis by robot |
| 25-31 | Infantry: mecanum, balancing and omni wheel targets and schedules |
| 31-34 | Sentry design choices and schedule |
| 34-36 | Hero targets and improvements |
| 36-38 | Engineer mechanism, 2022 faults and schedule |
| 38-40 | Dart launcher faults, fixes and schedule |
| 41-42 | Radar station targets and task list |
| 42-44 | Drone targets and schedule |
| 44-47 | Operator UI, custom controller and technology reserve table |
| 48-52 | Team roles, requirements and headcount |
| 52-57 | Recruiting tests, course topics and training camp tasks |
| 58-65 | Equipment inventory, collaboration tools and progress tracking |
| 65-68 | Links to the team's own and other teams' open-source work |
| 68-71 | Budget, purchasing and cost control |
| 72-91 | Publicity, sponsorship tiers, team rules and lab safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
