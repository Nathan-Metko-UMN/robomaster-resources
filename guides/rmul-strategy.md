# RMUL 3v3 and 1v1 strategy

[Home](../README.md) › [Guides](README.md)

**In short:** This page is for RMUL, RoboMaster's smaller league. ARC 3v3 in 2027 is a different game, a race to 300 points with a hero, an engineer and a sentry ([ARC 2027 season](arc-2027-season.md)); only the 1v1 advice mostly fits both. In RMUL 3v3 2027, you win by holding control zones and keeping robots alive: one zone held for 10 s costs the enemy as much as one lost robot<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>. Start with a reliable standard (driver-controlled, fires 17 mm balls), which also plays 1v1. Next add a sentry (fully automatic robot) that can hold one zone, then a heavy robot (Heavy Engineer in the English rules; fires 42 mm balls, called hero in 2026). This advice comes from the rules and a few team plans, not win statistics, so check the current manual.

## Give each 3v3 robot one job

| Robot | Job | Numbers (2027) | Watch out for |
|---|---|---|---|
| Standard | Capture zones with the sentry<sup>[2](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup> | 20 damage per hit<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> | Starts with 0 rounds<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> |
| Sentry | Hold a zone from a spot that is hard to flank<sup>[2](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup> | 750 rounds, no refill<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> | No robot-to-robot communication<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018340)</sup> |
| Heavy | Shoot from cover, or attack later from another side<sup>[2](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup> | 200 damage per hit<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> | Must install its 42 mm module during the match<sup>[4](https://bbs.robomaster.com/wiki/78890980/2226768)</sup> |

Ten coins buy ten 17 mm rounds or one 42 mm round, so both give 200 damage if every shot hits<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>. Measure hit rates in practice, then spend coins on the robot that hits more often.

## Play the 3v3 match in this order

Each side starts with 600 control points, and reaching 0 loses the round<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.

1. **Buy rounds.** The standard and heavy must buy theirs in the supply zone. You get 200 coins at the start and 1,200 over the match<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
2. **Take two of the three zones.** A capture takes 5 s if only your side is in the zone<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
3. **Stay in them.** Two zones need 5 minutes, the whole match, to drain 600 points; three need 200 s<sup>[3](https://bbs.robomaster.com/wiki/103309542/2018340)</sup>.
4. **Block captures.** Progress freezes while both sides are present, so one robot in the zone can stall the enemy<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
5. **Use the terrain.** High ground gives 25% defense. Passing both of your own tunnel points within 3 s cools the barrel 1.5 times faster for 60 s<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
6. **Retreat together.** SuperPower (Tongji) told its 2026 operators that if one robot goes home, the other falls back to the edge, even when healthy<sup>[2](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup>.

## Win the 1v1

- **Hit more than you get hit.** A robot recovers half the projectile damage it deals, so a 20-damage hit also returns 10 health<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Protect a health lead.** When time runs out, the robot with more health wins<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Shoot early.** If both robots are undamaged, more shots fired wins, then the earlier first shot<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Rehearse.** The simulator RM Sim 2027 (NYU Shanghai) models 1v1 as two minutes and 3v3 as five<sup>[5](https://github.com/NYUSH-Robotics-Club/field_RL)</sup>.

## Avoid these mistakes

- **Fighting right after a revive.** The robot returns with 20% health and cannot fire or capture until it reaches its supply zone. Drive there first, while it is invincible for 30 s<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Losing the same robot repeatedly.** Its first revive takes 5 s, and each later one takes 5 s longer<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Chasing into the enemy supply zone.** Staying over 3 s brings a yellow card<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Ramming.** A collision does only 2 damage, and fast head-on ramming brings a yellow card<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Using one fixed sentry target order.** In 2026 SuperPower usually chose standard, sentry, hero, but put the sentry first against a team whose sentry aimed best<sup>[2](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup>.
- **Giving up when a robot breaks.** RoboGrinder (Virginia Tech) won its last two matches before the playoffs at ARC 2026 with only two robots, qualified by one point and finished second<sup>[6](https://eng.vt.edu/magazine/stories/fall-2026/robogrinder-virginia-tech-robotics-team.html)</sup>.

## Update any 2026 plan you copy

| Rule | 2026 | 2027 |
|---|---|---|
| Control zones | One, central<sup>[7](https://bbs.robomaster.com/wiki/20204847/809872)</sup> | Center and two high grounds<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> |
| Starting points | 200<sup>[7](https://bbs.robomaster.com/wiki/20204847/809872)</sup> | 600<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> |
| Cost of a lost robot | 20 points<sup>[7](https://bbs.robomaster.com/wiki/20204847/809872)</sup> | 10 points<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> |
| 200 extra coins for the trailing side | At gaps of 70 and 140<sup>[7](https://bbs.robomaster.com/wiki/20204847/809872)</sup> | At gaps of 200 and 400<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup> |

A 2026 plan that sends every robot to the center now leaves two zones open<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.

## Read next

- **[RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969150)**: Full 2027 rules: damage, coins, control zones, penalties and win conditions, in Chinese and [English (PDF, October 28, 2026)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02affc0688544a36809f1f92b965ee531793168284712/RoboMaster%202027%20University%20League%20Rule%20Manual%20V1.0.0%EF%BC%8820261028%EF%BC%89.pdf).
- **[Tactics Attachments: Match Plans and Operator Training, Tongji SuperPower (RM2026)](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)** `EN`: English match plans from Tongji: sentry placement, opponent scouting and operator rules for 2026.
- **[RM Sim 2027: multiplayer RoboMaster match simulator (MuJoCo + browser)](https://github.com/NYUSH-Robotics-Club/field_RL)**: Simulator code for rehearsing 2027 3v3 and 1v1 with match timing and scoring.
- **[RM2027 sentry plan with review of 2026 navigation failures](https://bbs.robomaster.com/wiki/103309542/2018340)**: Sentry plan with a section on 2027 RMUL 3v3, plus a review of 2026 navigation failures (Chinese).
- **[RMUL 2026 3v3 match simulator (2D, single-player or LAN)](https://github.com/T-DT-Algorithm-2026/rm_simulator)**: Simple 2D simulator for one player or a local network; it uses the 2026 3v3 rules.
- **[COD RMUL 2026 navigation stack (ROS 2 Humble, Nav2, MID-360)](https://github.com/WAN-37/cod_-rm2026_-navigation)**: Navigation code for an RMUL 2026 robot, built on ROS 2 Humble, Nav2 and a MID-360 lidar.

<details><summary>Sources (7)</summary>

1. [RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969150), 2026
2. [Tactics Attachments: Match Plans and Operator Training, Tongji SuperPower (RM2026)](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf), SuperPower, 2026
3. [RM2027 sentry plan with review of 2026 navigation failures](https://bbs.robomaster.com/wiki/103309542/2018340), IRobot (Xidian University), 2027
4. [RMUC 2027 rule changes analyzed against 2026](https://bbs.robomaster.com/wiki/78890980/2226768), Jingang (Hebei Normal University), 2027
5. [RM Sim 2027: multiplayer RoboMaster match simulator (MuJoCo + browser)](https://github.com/NYUSH-Robotics-Club/field_RL), NYUSH Robotics Club (NYU Shanghai), 2027
6. [RoboGrinder: Built for battle (Virginia Tech Engineering magazine, 2026)](https://eng.vt.edu/magazine/stories/fall-2026/robogrinder-virginia-tech-robotics-team.html), RoboGrinder (Virginia Tech), 2026
7. [RMUL 2026 Competition Rules Manual V1.2.0 (9 Jan 2026, latest listed)](https://bbs.robomaster.com/wiki/20204847/809872), 2025

</details>

<sub>Written from 50 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
