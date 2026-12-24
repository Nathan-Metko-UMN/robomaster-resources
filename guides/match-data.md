# Using match data

[Home](../README.md) › [Guides](README.md)

**In short:** Scout to choose your line-up (which robots you bring) and your plan for the first minute. RoboPioneers (China University of Petroleum, East China) did this before each 2026 national match, using recordings and match data<sup>[1](https://bbs.robomaster.com/article/1970691)</sup>. Start with the free RM Schedule website and match replays, and record your own matches from your first event. For auto-aim (computer-aided aiming), aim for a 30% hit rate: established teams report roughly 20-40%<sup>[2](https://bbs.robomaster.com/article/1938357) [3](https://github.com/TongjiSuperPower/sp_vision_25)</sup>.

## Scout an opponent in five steps

Put the answers on one page per opponent.

1. **Open the team in RM Schedule** (schedule.scutbot.cn). Read its past results and robot data, then click a confirmed match to watch the replay<sup>[4](https://github.com/scutrobotlab/rm-schedule-ui)</sup>.
2. **Write down the opening move**, attack timing, targets and defensive positions. Openings repeat most, so they are the easiest to counter<sup>[5](https://bbs.robomaster.com/article/6321)</sup>.
3. **Add the robots:** types, dart accuracy, radar performance against drones, sentry (autonomous robot) behavior and engineer robot timing<sup>[1](https://bbs.robomaster.com/article/1970691)</sup>.
4. **Compare with your robots.** List what theirs do better or worse, and ask teams that have already played them<sup>[5](https://bbs.robomaster.com/article/6321)</sup>.
5. **Decide** your line-up and first-minute plan<sup>[1](https://bbs.robomaster.com/article/1970691)</sup>.

## Compare your robots with these numbers

Hit rate is hits divided by balls fired. These are the teams' own figures for 17 mm balls.

| Team | Hit rate per round | Season |
|---|---|---|
| Alliance (Nanjing University of Science and Technology) | 36.5% average<sup>[6](https://bbs.robomaster.com/article/1942651)</sup> | 2026 |
| SuperPower (Tongji), standard robots | 30% or more normally, 39.6% best<sup>[3](https://github.com/TongjiSuperPower/sp_vision_25)</sup> | 2025 nationals |
| QiDian (Zhongkai), standards and most sentries | 20-29% average, below its own expectation<sup>[2](https://bbs.robomaster.com/article/1938357)</sup> | 2026 |

- **Balls fired, standard robot:** 167 per match on average at the 2026 regionals<sup>[7](https://github.com/Harkerbest/RMUC-OfflineRL)</sup>.
- **Balls fired, sentry:** 186 on average, but the median (middle value) was only 118. Compare yourself with the median<sup>[7](https://github.com/Harkerbest/RMUC-OfflineRL)</sup>.
- **Fixed targets:** count them separately. The RPS sentry hit 82.2% in one 2026 attack on an outpost, a fixed structure<sup>[8](https://bbs.robomaster.com/article/1941762)</sup>.
- **What decides games:** at the 2026 regionals, the base health left at the end decided about 90% of knockout matches and 54% of group matches, and total team damage another 26% of group matches. These values are our reading of a chart<sup>[9](https://bbs.robomaster.com/wiki/39853612/1889487)</sup>. The base itself almost never fell ([RMUC match strategy](match-strategy.md)), and in 2027 control score decides first.

## Choose a data source

RMUC is the full-size championship and RMUL is the smaller league. These sources cover mainly RMUC, so ARC and RMUL teams depend more on their own footage.

| Source | Use it for | Coverage | Watch out for |
|---|---|---|---|
| RM Schedule | Results, robot data, replays<sup>[10](https://bbs.robomaster.com/article/1942690)</sup> | RMUC 2024-2026<sup>[10](https://bbs.robomaster.com/article/1942690)</sup> | Pairings are predictions until confirmed<sup>[4](https://github.com/scutrobotlab/rm-schedule-ui)</sup> |
| RM Ladder | Comparing teams by robot type<sup>[11](https://github.com/MicDZ/RM_LADDER)</sup> | RMUC 2024-2026<sup>[11](https://github.com/MicDZ/RM_LADDER)</sup> | Rankings only, no tactics |
| DJI referee logs (SQLite file) | Your own statistics | 613 matches, RMUC 2026 regionals<sup>[7](https://github.com/Harkerbest/RMUC-OfflineRL)</sup> | Rarely name the robot that was hit<sup>[7](https://github.com/Harkerbest/RMUC-OfflineRL)</sup> |
| RM BattleScope | Replaying and exporting those logs<sup>[12](https://github.com/ezthor/rm-battlescope)</sup> | Same logs<sup>[12](https://github.com/ezthor/rm-battlescope)</sup> | Who hit whom is a guess<sup>[12](https://github.com/ezthor/rm-battlescope)</sup> |
| Unofficial results database | Team history | 2015-2026<sup>[13](https://bbs.robomaster.com/article/1883355)</sup> | Gaps; 2015-2017 partly inaccurate<sup>[13](https://bbs.robomaster.com/article/1883355)</sup> |

## Record and review your own matches

- **Save the video.** The RMUL 2026 player client stores screen recordings in `D:\video`<sup>[14](https://bbs.robomaster.com/wiki/20204847/804785)</sup>.
- **Save the match data.** WOD Client, an RMUC 2026 tool, records it, replays it on a timeline and merges several robots into one team record<sup>[15](https://github.com/Zsdhak1/robomaster-custom-client)</sup>.
- **Compare your standard robots.** If balls fired or hit rates differ widely, ask whether that was planned or poor coordination<sup>[16](https://bbs.robomaster.com/wiki/697214/7191)</sup>.
- **Set targets early.** Climber (Changzhou University) studied the top 32 teams of the 2024 nationals before the next rules came out<sup>[17](https://bbs.robomaster.com/wiki/1215716/203726)</sup>.

## Avoid these mistakes

- **Crediting damage to one robot from the logs.** In 55.5% of cases, several enemies were close to the line of fire<sup>[7](https://github.com/Harkerbest/RMUC-OfflineRL)</sup>. Confirm with video.
- **Keeping bad log values.** Drop positions of x=y=0 (tracking lost) and headings of -140.0 (no turret data)<sup>[7](https://github.com/Harkerbest/RMUC-OfflineRL)</sup>.
- **Comparing seasons directly.** RM Schedule measures engineers and darts differently for 2026<sup>[4](https://github.com/scutrobotlab/rm-schedule-ui)</sup>. Check the current manual before you reuse any number.
- **Building a big system first.** The rm-monitor tool needs Helm, Argo Workflows, PostgreSQL and Redis, all server software<sup>[18](https://github.com/scutrobotlab/rm-monitor)</sup>. Saved replays and one shared spreadsheet are enough to start.

## Read next

- **[RM Schedule: live RoboMaster bracket and team analysis site](https://github.com/scutrobotlab/rm-schedule-ui)**: Start here: the main site for results, robot data and replays, with usage steps and limits.
- **[China Univ. of Petroleum (East China) RPS: Tactics and Operators (RM2026 Best Tactics Award)](https://bbs.robomaster.com/article/1970691)**: Worked example of opponent analysis turned into a line-up and match plan, from the RM2026 Best Tactics Award team.
- **[RM Ladder: RMUC team rankings and robot statistics site](https://github.com/MicDZ/RM_LADDER)**: Team rankings by robot type, plus JSON histories you can download.
- **[WOD Client: Flutter match monitor and custom client for RMUC 2026](https://github.com/Zsdhak1/robomaster-custom-client)**: Code to record, replay and merge your own match data.
- **[RM BattleScope: replay and study RMUC 2026 matches from the public dataset](https://github.com/ezthor/rm-battlescope)**: Setup steps for replaying and exporting the public RMUC 2026 match data.
- **[Offline reinforcement learning for match decisions from RMUC 2026 referee logs](https://github.com/Harkerbest/RMUC-OfflineRL)**: For your own statistics: explains the 2026 referee log fields, conventions and missing data, with analysis code.

<details><summary>Sources (18)</summary>

1. [China Univ. of Petroleum (East China) RPS: Tactics and Operators (RM2026 Best Tactics Award)](https://bbs.robomaster.com/article/1970691), RoboPioneers, 2026
2. [RM2026 QD_Vision auto-aim with a tuning guide and knowledge base](https://bbs.robomaster.com/article/1938357), QiDian (Zhongkai University of Agriculture and Engineering), 2026
3. [Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25), SuperPower (Tongji University), 2025
4. [RM Schedule: live RoboMaster bracket and team analysis site](https://github.com/scutrobotlab/rm-schedule-ui), SouthChinaTiger (South China University of Technology), 2026
5. [Strategy, tactics and scouting in RoboMaster matches (2019)](https://bbs.robomaster.com/article/6321), 2019
6. [RM2026 auto-aim for ground robots, outpost and power rune (rmcs_auto_aim_v2)](https://bbs.robomaster.com/article/1942651), Alliance (Nanjing University of Science and Technology), 2026
7. [Offline reinforcement learning for match decisions from RMUC 2026 referee logs](https://github.com/Harkerbest/RMUC-OfflineRL), Navigator (Beijing Normal-Hong Kong Baptist University), 2026
8. [RM2026 RPS auto-aim: outpost model, ballistics and target selection](https://bbs.robomaster.com/article/1941762), RoboPioneers (China University of Petroleum, East China), 2026
9. [RMUC 2026 Regionals Young Engineers Conference: Match Review and Statistics](https://bbs.robomaster.com/wiki/39853612/1889487), 2026
10. [RM Schedule: live RMUC brackets, pairing predictions and team analysis](https://bbs.robomaster.com/article/1942690), SouthChinaTiger (South China University of Technology), 2026
11. [RM Ladder: RMUC team rankings and robot statistics site](https://github.com/MicDZ/RM_LADDER), 2026
12. [RM BattleScope: replay and study RMUC 2026 matches from the public dataset](https://github.com/ezthor/rm-battlescope), 2026
13. [RoboMaster match results database, 2015 to 2026 (unofficial)](https://bbs.robomaster.com/article/1883355), TDT, 2026
14. [RMUL 2026 Player Client Interface Manual (2026-02-06)](https://bbs.robomaster.com/wiki/20204847/804785), 2025
15. [WOD Client: Flutter match monitor and custom client for RMUC 2026](https://github.com/Zsdhak1/robomaster-custom-client), 2026
16. [RM2020 Livestream Lecture 16: Using Match Data to Plan Tactics](https://bbs.robomaster.com/wiki/697214/7191), 2020
17. [Climber RM2025 progress management with Feishu Gantt charts](https://bbs.robomaster.com/wiki/1215716/203726), Climber (Changzhou University), 2025
18. [rm-monitor: automatic RoboMaster match recording and highlights](https://github.com/scutrobotlab/rm-monitor), SouthChinaTiger (South China University of Technology), 2026

</details>

<sub>Written from 75 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
