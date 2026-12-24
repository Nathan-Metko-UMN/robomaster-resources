# Testing and match day

[Home](../README.md) › [Guides](README.md)

**In short:** Test whole robots in match conditions, because robots that pass separate module tests can still fail in matches<sup>[1](https://bbs.robomaster.com/wiki/79252748/1977037) [2](https://bbs.robomaster.com/article/1969879)</sup>. Freeze code and hardware about 72 hours before an important match; after that, fix only problems that affect matches, and retest<sup>[3](https://bbs.robomaster.com/wiki/50477308/1970105)</sup>. A new team should start with one checklist per robot type, five full mock matches in a row, and three practice repair drills<sup>[4](https://bbs.robomaster.com/wiki/46351571/1884953) [3](https://bbs.robomaster.com/wiki/50477308/1970105) [5](https://bbs.robomaster.com/wiki/50569081/1970188)</sup>.

## Test in this order

1. **Each module alone.** Cangxia (Fujian University of Technology) found faults much harder to trace when it tested only assembled robots<sup>[6](https://bbs.robomaster.com/wiki/46329876/1884606)</sup>.
2. **Whole robot, match setup.** Connect the referee system (official modules that track health and power), start its server, and drive through the operator client (the driver's match software)<sup>[7](https://bbs.robomaster.com/wiki/8563833/567283) [8](https://bbs.robomaster.com/article/83696)</sup>. IRobot (Xidian) skipped the server in 2024, and a wiring fault left its hero (large-ball robot) stuck on the field<sup>[8](https://bbs.robomaster.com/article/83696)</sup>.
3. **Abuse.** Drive ramps and steps, hit walls and shoot the robot, then check every mechanism<sup>[9](https://bbs.robomaster.com/wiki/91166/816172) [10](https://bbs.robomaster.com/wiki/36259839/1637747)</sup>.
4. **Realistic terrain.** Copy the field's dimensions and floor friction<sup>[11](https://bbs.robomaster.com/article/8353) [12](https://bbs.robomaster.com/article/9582)</sup>. DreamChaser (BIT) climbed every step at 2026 regionals, then failed on the national finals mat until retuned<sup>[13](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)</sup>.
5. **Retest after each fix.** Repeat the load, route or duration that caused the failure<sup>[3](https://bbs.robomaster.com/wiki/50477308/1970105)</sup>.

## Pass marks to aim for

Most are team targets or proposals, not measured results.

| Test | Pass mark | Whose number |
|---|---|---|
| Mock matches | 5 in a row, no major fault | Nebula EGA (Fudan), 2026 proposal<sup>[3](https://bbs.robomaster.com/wiki/50477308/1970105)</sup> |
| Nonstop running | 30 min hard driving; stricter: 1 hour | Nebula EGA; AIM (Nottingham Ningbo)<sup>[3](https://bbs.robomaster.com/wiki/50477308/1970105) [14](https://bbs.robomaster.com/wiki/24232688/862209)</sup> |
| Referee system link | No disconnects in 7 min | AIM, 2026<sup>[14](https://bbs.robomaster.com/wiki/24232688/862209)</sup> |
| Slopes, steps | 90% success over 20 straight tries | Fengxinzi (CUIT), 2027 target<sup>[15](https://bbs.robomaster.com/article/1980723)</sup> |
| Wall crash | 30 hits over four sides, up to 2 m/s | FYT (Central South), 2026 engineer robot passed<sup>[10](https://bbs.robomaster.com/wiki/36259839/1637747)</sup> |
| Shooting | Empty a full magazine, firing heat limit off, no jams | RCS (Xiamen), 2024<sup>[16](https://bbs.robomaster.com/article/9567)</sup> |

Shoot dirty balls from the field too. A Wild Wolf (GCU) launcher tested with only 200 shots jammed in a match<sup>[5](https://bbs.robomaster.com/wiki/50569081/1970188)</sup>.

## Countdown: what to stop, save and pack

**Before the match**

- **2 weeks:** Stop destructive tests<sup>[17](https://bbs.robomaster.com/article/8888)</sup>. Start rehearsing inspection and field entry<sup>[18](https://bbs.robomaster.com/wiki/91166/1884426)</sup>.
- **7 days:** Stop adding risky features<sup>[3](https://bbs.robomaster.com/wiki/50477308/1970105)</sup>.
- **72 hours:** Freeze. Save code, parameters, models and hardware state together<sup>[3](https://bbs.robomaster.com/wiki/50477308/1970105)</sup>.

**Before travel**

- **5 days:** List batteries, power strips, multimeter, soldering iron, cable ties and screws<sup>[19](../translations/team-admin/culture/nantong-z-wolf-team-culture-guide-2026/nantong-z-wolf-team-culture-guide-2026.pdf)</sup>.
- **48 hours:** Robot and technical leads sign off screws, plugs, firmware, calibration and spares<sup>[20](https://bbs.robomaster.com/wiki/50445425/1969731)</sup>.
- **Packing:** Lock moving joints and give each robot its own toolbox<sup>[21](https://bbs.robomaster.com/article/9144)</sup>. Count a spare only if it has been fitted once<sup>[22](https://bbs.robomaster.com/article/9236)</sup>.
- **On arrival:** Check for damage, missing parts, low batteries and loose bolts<sup>[19](../translations/team-admin/culture/nantong-z-wolf-team-culture-guide-2026/nantong-z-wolf-team-culture-guide-2026.pdf) [23](https://bbs.robomaster.com/article/9684)</sup>.

## Match clock: what to do by when

Rule times are for 3v3 at RMUL 2027 (the league event), manual V1.0.0. Check the current manual.

| When | Do this |
|---|---|
| Before inspection | Clean the ball-speed sensor; check covers, jams and screws<sup>[24](https://bbs.robomaster.com/wiki/8337157/1670344) [25](https://bbs.robomaster.com/article/803656)</sup> |
| After inspection | No power-on debugging or off-field repairs without referee permission<sup>[26](https://bbs.robomaster.com/article/1969150)</sup> |
| 10 min before | Be in the waiting area, at most 10 field members<sup>[26](https://bbs.robomaster.com/article/1969150)</sup> |
| 3:00 setup starts | Check control and vision first<sup>[26](https://bbs.robomaster.com/article/1969150) [27](https://bbs.robomaster.com/article/9192)</sup> |
| 1:30 left | Operators enter the control room<sup>[26](https://bbs.robomaster.com/article/1969150)</sup> |
| 0:30 left | Unpowered robots must leave<sup>[26](https://bbs.robomaster.com/article/1969150)</sup> |
| Before 0:15 left | Report faulty official equipment; captain requests any 2-minute technical pause<sup>[26](https://bbs.robomaster.com/article/1969150)</sup> |
| Within 5 min after | Captain signs the result, or appeals before signing<sup>[26](https://bbs.robomaster.com/article/1969150)</sup> |

**Between rounds:** Assess damage first, then check hot motors, screws and wires, and swap low batteries<sup>[27](https://bbs.robomaster.com/article/9192) [25](https://bbs.robomaster.com/article/803656)</sup>. Give each repair step an owner and a time limit<sup>[5](https://bbs.robomaster.com/wiki/50569081/1970188)</sup>. You may swap same-model motors, but not a chassis<sup>[26](https://bbs.robomaster.com/article/1969150)</sup>.

## Mistakes to avoid

- **Late handover:** RPS (China University of Petroleum) gave operators tuned robots two days before its 2025 regional; jams cost the quarterfinal<sup>[18](https://bbs.robomaster.com/wiki/91166/1884426)</sup>.
- **Late code:** SuperPower (Tongji) changed code the day before a 2026 match, and its infantry could not jump steps<sup>[28](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup>. Keep the last proven version ready<sup>[29](https://bbs.robomaster.com/article/1969511)</sup>.
- **Power left off:** Alliance (NJUST) lost a deciding 2025 round after a rushed repair<sup>[30](../translations/mechanical/engineer/njust-alliance-rocker-arm-engineer-2025/njust-alliance-rocker-arm-engineer-2025.pdf)</sup>. Drive every robot briefly during setup.
- **Wrong batteries:** Hello World (Zhejiang) learned days before its 2026 regional that its match batteries could not support big jumps<sup>[31](https://bbs.robomaster.com/article/1936347)</sup>. Test with match batteries.
- **Own wireless gear:** RMUL 2027 bans it, and walkie-talkies, in the pit and match areas; the maximum penalty is disqualification<sup>[26](https://bbs.robomaster.com/article/1969150)</sup>.

## Read next

- **[Team Culture and Operations Starter Guide, Nantong Institute of Technology Z Wolf (2026)](../translations/team-admin/culture/nantong-z-wolf-team-culture-guide-2026/nantong-z-wolf-team-culture-guide-2026.pdf)** `EN`: Start here: an English guide to packing, arrival and match-day routine for a small team.
- **[Robot quality management and test process at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970105)**: Test levels, fault grades, freeze dates and pre-match pass marks to copy.
- **[RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969150)**: Official RMUL 2027 rules for inspection, setup, technical pauses, penalties and appeals.
- **[Wild Wolf quality management: design for repair, modules and self-checks](https://bbs.robomaster.com/wiki/50569081/1970188)**: Pre-match checks, repair drills and test stages, with the mistakes behind them.
- **[South China University of Technology South China Tiger: RM2022 event support and operations](https://bbs.robomaster.com/article/9144)**: Detailed packing lists, crate preparation and repair plans for each time window.
- **[Tactics Attachments: Match Plans and Operator Training, Tongji SuperPower (RM2026)](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)** `EN`: English match plans and operator training, with real mistakes from Tongji's 2026 season.

<details><summary>Sources (31)</summary>

1. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027
2. [Taurus RM2026 handover report from a top-16 team](https://bbs.robomaster.com/article/1969879), Taurus (South China Agricultural University), 2026
3. [Robot quality management and test process at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970105), Nebula EGA (Fudan University), 2026
4. [TCN robot quality control and project management process](https://bbs.robomaster.com/wiki/46351571/1884953), TCN (Liaoning Petrochemical University), 2026
5. [Wild Wolf quality management: design for repair, modules and self-checks](https://bbs.robomaster.com/wiki/50569081/1970188), Wild Wolf (Guangzhou City University of Technology), 2026
6. [Robot quality control process, from incoming parts to match day](https://bbs.robomaster.com/wiki/46329876/1884606), Cangxia (Fujian University of Technology), 2026
7. [RM2025 issue tracker and root-cause findings (BISTU Xingchen)](https://bbs.robomaster.com/wiki/8563833/567283), Xingchen (Beijing Information Science and Technology University), 2025
8. [Outstanding Captain Work Summary, Guo Feixiang, Xidian University IRobot, RM2024](https://bbs.robomaster.com/article/83696), 2024
9. [Robot mechanical design process, from requirements to iteration (RM Award 2025)](https://bbs.robomaster.com/wiki/91166/816172), South China Tiger (South China University of Technology), 2025
10. [Engineer robot test records and problem log, RMUC 2026](https://bbs.robomaster.com/wiki/36259839/1637747), FYT (Central South University), 2026
11. [NUAA Changkong Yufeng: 2021 Regional Season Review and Lessons](https://bbs.robomaster.com/article/8353), 2021
12. [Sichuan University Hotpot: RMUC 2024 season plan](https://bbs.robomaster.com/article/9582), 2023
13. [BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf), DreamChaser, 2026
14. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026
15. [Fengxinzi 2027 plan: root causes and fixes for last season's failures](https://bbs.robomaster.com/article/1980723), Fengxinzi (Chengdu University of Information Technology), 2027
16. [RMUC 2024 Season Plan (Xiamen University RCS)](https://bbs.robomaster.com/article/9567), 2023
17. [From Zero to One: R&D and Competition Lessons for New Teams (Shanxi RMUL 2022)](https://bbs.robomaster.com/article/8888), 2022
18. [RPS captain's management case study: goals, planning, quality, people, cost (RM AWARD 2025)](https://bbs.robomaster.com/wiki/91166/1884426), RPS / RoboPioneers (China University of Petroleum, East China), 2025
19. [Team Culture and Operations Starter Guide, Nantong Institute of Technology Z Wolf (2026)](../translations/team-admin/culture/nantong-z-wolf-team-culture-guide-2026/nantong-z-wolf-team-culture-guide-2026.pdf), Z Wolf, 2026
20. [HERO 2026: robot quality control from design review to maintenance](https://bbs.robomaster.com/wiki/50445425/1969731), HERO (Harbin Institute of Technology, Weihai), 2026
21. [South China University of Technology South China Tiger: RM2022 event support and operations](https://bbs.robomaster.com/article/9144), 2022
22. [Jilin University TARS_Go: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9236), 2022
23. [Wuhan Institute of Technology Nautilus: 2024 Aerial Robot Mechanical Design](https://bbs.robomaster.com/article/9684), 2024
24. [RMUL 2026 pre-match self-check guide](https://bbs.robomaster.com/wiki/8337157/1670344), RoboMaster Organizing Committee, 2026
25. [SCUT South China Tiger Wheel-Legged Infantry Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803656), 2025
26. [RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969150), 2026
27. [Outstanding Captain's Season Report (Central South University FYT, 2022)](https://bbs.robomaster.com/article/9192), 2022
28. [Tactics Attachments: Match Plans and Operator Training, Tongji SuperPower (RM2026)](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf), SuperPower, 2026
29. [QiDian RM2026 season summary: leadership handover, roles and retention](https://bbs.robomaster.com/article/1969511), QiDian (Zhongkai University of Agriculture and Engineering), 2026
30. [Active Rocker-Arm Suspension Engineer Robot Technical Report, NJUST Alliance (2025)](../translations/mechanical/engineer/njust-alliance-rocker-arm-engineer-2025/njust-alliance-rocker-arm-engineer-2025.pdf), Alliance, 2025
31. [Zhejiang University Hello World Team RM2026 Buffer Capacitor Control Design](https://bbs.robomaster.com/article/1936347), Hello World, 2026

</details>

<sub>Written from 706 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
