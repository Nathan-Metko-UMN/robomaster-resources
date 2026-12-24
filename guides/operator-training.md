# Operator training

[Home](../README.md) › [Guides](README.md)

**In short:** Several teams pick operators (robot drivers) from their own members with a tactics test, simulator matches, then real-robot matches<sup>[1](https://bbs.robomaster.com/article/9569) [2](https://bbs.robomaster.com/article/9581) [3](https://bbs.robomaster.com/article/9572)</sup>. The common failure is too little real-robot practice, because robots were late or broken<sup>[4](https://bbs.robomaster.com/article/9550) [5](../translations/mechanical/engineer/ncst-horizon-engineer-modular-design-2025/ncst-horizon-engineer-modular-design-2025.pdf) [6](https://bbs.robomaster.com/article/9562)</sup>. Start simulator matches this week, and finish one standard robot (the basic shooter) first as a training machine<sup>[7](https://bbs.robomaster.com/wiki/21459839/1023178)</sup>. Reserve 4 to 6 weeks for systematic practice, as SuperPower (Tongji) plans to do<sup>[8](https://bbs.robomaster.com/wiki/24617704/868063)</sup>.

## Pick operators in five steps

1. **Rules test:** Evolution (GUET) sends the rules two weeks ahead and passes scores above 60 of 100<sup>[9](https://bbs.robomaster.com/article/8675)</sup>.
2. **Simulator matches:** judge driving and rule awareness<sup>[10](https://bbs.robomaster.com/article/813227)</sup>.
3. **Timed course:** include 90-degree corners, 180-degree turns and S-bends. Add 5 s for touching an obstacle or edge<sup>[11](https://bbs.robomaster.com/article/6665)</sup>.
4. **Real-robot duel:** start back to back, 10 m apart, with 250 rounds each<sup>[11](https://bbs.robomaster.com/article/6665)</sup>. Wear eye protection.
5. **Ranking:** name a main and a substitute for each robot type. Substitutes then act as sparring partners<sup>[12](https://bbs.robomaster.com/wiki/4557148/237669)</sup>.

Builders make good candidates because they know the robot<sup>[13](https://bbs.robomaster.com/article/8822)</sup>. Lighten their technical work, though: coding cut practice time for one 2021 team<sup>[14](https://bbs.robomaster.com/article/8461)</sup>.

RMUC (the large championship) needed six people in 2026: hero, engineer, two standards, drone pilot, and one gimbal operator for drone and darts<sup>[15](https://bbs.robomaster.com/article/809871)</sup>. Check the current manual for crew and equipment rules.

## Train in this order

1. **Before robots are ready:** use simulators, old robots and tabletop tactics<sup>[16](../translations/team-admin/project-management/guet-evolution-captain-xu-le-2026/guet-evolution-captain-xu-le-2026.pdf)</sup>.
2. **Single skills:** give each drill a measured goal, such as terrain crossing success or first-shot hit rate<sup>[17](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup>.
3. **Engineer (the robot that collects and assembles game pieces):** SuperPower's 2026 daily drill had both tunnels ten times each and 20 level-3 ore exchanges<sup>[17](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup>.
4. **Drone pilot:** practice hovering, rectangles, then figure-8s, on a small drone first<sup>[18](https://bbs.robomaster.com/article/20687)</sup>.
5. **Last four weeks:** T-DT (Northeastern University, China) suggests one week each for reliability runs, match timing, imitating opponents, and full rehearsal<sup>[19](https://bbs.robomaster.com/article/56174)</sup>.
6. **Pit crew:** rehearse the three-minute setup before a match<sup>[17](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup>.
7. **After each practice match:** review video together with operator-room audio<sup>[20](https://bbs.robomaster.com/article/1970691) [19](https://bbs.robomaster.com/article/56174)</sup>.

## Check progress against these numbers

| Measure | Number | Who |
|---|---|---|
| By mid-term review | 80 h, 70% moving-shot hits | SuperPower target<sup>[8](https://bbs.robomaster.com/wiki/24617704/868063)</sup> |
| By final robot review | 160 h, 85% moving-shot hits | SuperPower target<sup>[8](https://bbs.robomaster.com/wiki/24617704/868063)</sup> |
| Month before regional | At least 3 h daily | SmartRobot (SDUST), 2025<sup>[21](https://bbs.robomaster.com/article/813114)</sup> |
| Internal matches, robots ready | 2 a week | Evolution, 2026<sup>[16](../translations/team-admin/project-management/guet-evolution-captain-xu-le-2026/guet-evolution-captain-xu-le-2026.pdf)</sup> |
| Training time lost to faults | At most 15% | TUP (Shenyang Aerospace) target<sup>[7](https://bbs.robomaster.com/wiki/21459839/1023178)</sup> |
| Training robots | 1 per 2 operators | SuperPower plan<sup>[8](https://bbs.robomaster.com/wiki/24617704/868063)</sup> |
| Engineer run: three pickups, tunnel, three assemblies | 3 min 50 s to 4 min 22 s | SuperPower simulation, 2026<sup>[22](https://bbs.robomaster.com/wiki/36312070/1638377)</sup> |

## Choose a simulator for your league

RMUL is the smaller league. LAN means a local network.

| Simulator | Choose it for | Watch out for |
|---|---|---|
| rm-simulator (Trident) | RMUC or RMUL 2027, first-person | Allow UDP ports 7792 and 7700<sup>[23](https://github.com/trident-rm/rm-simulator)</sup> |
| PnX (HKUST Guangzhou) | RMUC 2027, solo or LAN, with replay | Unofficial; allow UDP port 17862<sup>[24](https://github.com/PnX-HKUSTGZ/rmuc-simulation-releases)</sup> |
| RM Sim 2027 (NYU Shanghai) | RMUL 2027 3v3 and 1v1, in a browser | Teammates join over a LAN<sup>[25](https://github.com/NYUSH-Robotics-Club/field_RL)</sup> |
| T-DT 2D simulator | Planning tactics | Uses RMUL 2026 rules<sup>[26](https://github.com/T-DT-Algorithm-2026/rm_simulator)</sup> |

Do not stop at the simulator. Xingchen (BISTU) blames its poor 2025 league result partly on having little other practice<sup>[27](https://bbs.robomaster.com/wiki/8563833/567283)</sup>.

## Keep keys simple and calls clear

- **Use shooter-game keys:** WASD drives, left mouse fires, right mouse auto-aims, Shift uses the supercapacitor (stored boost energy)<sup>[28](https://bbs.robomaster.com/article/9549) [29](https://bbs.robomaster.com/article/5599)</sup>.
- **Make auto-aim a hold.** It locks the gimbal (turret), so operators must be able to drop it instantly<sup>[29](https://bbs.robomaster.com/article/5599)</sup>.
- **Avoid key combinations.** Operators on two teams found them awkward<sup>[30](https://bbs.robomaster.com/article/769425) [31](https://bbs.robomaster.com/article/9564)</sup>. RMUL 2026 banned homemade keyboards, so remap keys through software macros<sup>[32](https://bbs.robomaster.com/article/809872) [28](https://bbs.robomaster.com/article/9549)</sup>.
- **Practice from the screen alone.** Engineer operators cannot hear the pump or chassis in a match<sup>[33](https://bbs.robomaster.com/article/9442)</sup>.
- **Agree on calls.** Name every map point<sup>[34](https://bbs.robomaster.com/article/9548)</sup>. Announce each return home at zero health; silence caused collisions in SuperPower's practice<sup>[17](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup>.
- **Settle who commands.** Unclear roles hurt RPS (China University of Petroleum) at its 2024 regional<sup>[35](https://bbs.robomaster.com/wiki/5660226/378333)</sup>.
- **Freeze settings before a match.** TUP raised engineer speed just before a 2023 match, hit the outpost and failed its level-four exchanges<sup>[36](https://bbs.robomaster.com/article/9402)</sup>.

## Read next

- **[Tactics Attachments: Match Plans and Operator Training, Tongji SuperPower (RM2026)](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)** `EN`: English drill lists with measured goals, a dated training plan and honest practice-match reviews from Tongji's 2026 season.
- **[rm-simulator: first-person RMUC and RMUL 2027 field simulator in Rust](https://github.com/trident-rm/rm-simulator)** `EN`: English code repository for a first-person RMUC and RMUL 2027 simulator you can start using over a local network.
- **[Outstanding Captain Experience: Xu Le, GUET Evolution (RM2026)](../translations/team-admin/project-management/guet-evolution-captain-xu-le-2026/guet-evolution-captain-xu-le-2026.pdf)** `EN`: English account of training on simulators and old robots first, then holding weekly internal matches.
- **[Tongji SuperPower 2025 season review: root causes and fixes](https://bbs.robomaster.com/wiki/24617704/868063)**: Training hours, hit-rate targets and training-robot plans from Tongji that a team can adapt (Chinese).
- **[Guilin University of Electronic Technology Evolution Season Plan, RMUC 2020](https://bbs.robomaster.com/article/6665)**: Detailed operator test plan with rules exams, a timed course, duel drills and ammunition counts (Chinese).
- **[China University of Petroleum (East China) RPS Team Season Plan (RMUC 2024)](https://bbs.robomaster.com/article/9549)**: Full key tables for standard and hero robots, plus remapping through macros and remote-control modes (Chinese).

<details><summary>Sources (36)</summary>

1. [SMBU and CUHK-Shenzhen Beiji (Arctic): RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9569), 2023
2. [Shenyang Aerospace University TUP: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9581), 2023
3. [Northwestern Polytechnical University WMJ RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9572), 2023
4. [Chongqing University Qianli: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9550), 2023
5. [Engineer Robot Modular Design: Two Years of Development, NCST Horizon (2025)](../translations/mechanical/engineer/ncst-horizon-engineer-modular-design-2025/ncst-horizon-engineer-modular-design-2025.pdf), Horizon, 2025
6. [Tianjin University Beiyang Jijia RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9562), 2023
7. [TUP failure review of the 2025 season: problems, root causes and fixes](https://bbs.robomaster.com/wiki/21459839/1023178), TUP (Shenyang Aerospace University), 2026
8. [Tongji SuperPower 2025 season review: root causes and fixes](https://bbs.robomaster.com/wiki/24617704/868063), SuperPower (Tongji University), 2026
9. [Guilin Univ. of Electronic Technology Evolution Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8675), 2021
10. [Wuhan Institute of Technology Nautilus: Captain's Work Summary and Lessons, 2025 Season](https://bbs.robomaster.com/article/813227), 2025
11. [Guilin University of Electronic Technology Evolution Season Plan, RMUC 2020](https://bbs.robomaster.com/article/6665), 2019
12. [Triple i team rules: decisions, meetings, money, members and operators](https://bbs.robomaster.com/wiki/4557148/237669), Triple i (Civil Aviation University of China and Tiangong University), 2025
13. [New-team preparation and management talk by Qilu University of Technology](https://bbs.robomaster.com/article/8822), Adam (Qilu University of Technology), 2022
14. [Capital Normal University PIE Team RM2021 Season Summary](https://bbs.robomaster.com/article/8461), 2021
15. [RMUC 2026 Competition Rules Manual V2.1.0 (16 Jul 2026, latest)](https://bbs.robomaster.com/article/809871), 2025
16. [Outstanding Captain Experience: Xu Le, GUET Evolution (RM2026)](../translations/team-admin/project-management/guet-evolution-captain-xu-le-2026/guet-evolution-captain-xu-le-2026.pdf), Evolution, 2026
17. [Tactics Attachments: Match Plans and Operator Training, Tongji SuperPower (RM2026)](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf), SuperPower, 2026
18. [Beginner drone pilot guide: training, pilot assessment and match flying tips](https://bbs.robomaster.com/article/20687), 2025
19. [TDT captain's review of the RM2024 season: structure, recruiting, planning, progress](https://bbs.robomaster.com/article/56174), TDT (Northeastern University, Shenyang), 2024
20. [China Univ. of Petroleum (East China) RPS: Tactics and Operators (RM2026 Best Tactics Award)](https://bbs.robomaster.com/article/1970691), RoboPioneers, 2026
21. [Shandong Univ. of Sci. & Tech. SmartRobot: Captain's Management Lessons, 2025 Season](https://bbs.robomaster.com/article/813114), 2025
22. [RM2026 engineer test plan and test log (Tongji SuperPower)](https://bbs.robomaster.com/wiki/36312070/1638377), SuperPower (Tongji University), 2026
23. [rm-simulator: first-person RMUC and RMUL 2027 field simulator in Rust](https://github.com/trident-rm/rm-simulator), Trident RoboMaster, 2027
24. [RMUC 2027 match simulator for Windows and Linux (PnX)](https://github.com/PnX-HKUSTGZ/rmuc-simulation-releases), PnX (HKUST Guangzhou), 2027
25. [RM Sim 2027: multiplayer RoboMaster match simulator (MuJoCo + browser)](https://github.com/NYUSH-Robotics-Club/field_RL), NYUSH Robotics Club (NYU Shanghai), 2027
26. [RMUL 2026 3v3 match simulator (2D, single-player or LAN)](https://github.com/T-DT-Algorithm-2026/rm_simulator), T-DT (Northeastern University, China), 2026
27. [RM2025 issue tracker and root-cause findings (BISTU Xingchen)](https://bbs.robomaster.com/wiki/8563833/567283), Xingchen (Beijing Information Science and Technology University), 2025
28. [China University of Petroleum (East China) RPS Team Season Plan (RMUC 2024)](https://bbs.robomaster.com/article/9549), 2023
29. [Tongji University Super Power: First Design Report (RM2019)](https://bbs.robomaster.com/article/5599), 2019
30. [Five-key macro keypad for robot operators](https://bbs.robomaster.com/article/769425), Duxing (Xi'an Jiaotong University), 2025
31. [HUST Langya (Wolf Fang): RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9564), 2023
32. [RMUL 2026 Competition Rules Manual V1.2.0 (9 Jan 2026, latest listed)](https://bbs.robomaster.com/article/809872), 2025
33. [Engineer Robot Technical Report, Harbin Institute of Technology Shenzhen (RM2023)](https://bbs.robomaster.com/article/9442), 2023
34. [Shandong University of Technology Qiqi: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9548), 2023
35. [RPS operator group lessons from the 2024 season](https://bbs.robomaster.com/wiki/5660226/378333), RPS / RoboPioneers (China University of Petroleum, East China), 2025
36. [Engineer Robot Technical Report, Shenyang Aerospace University TUP (RM2023)](https://bbs.robomaster.com/article/9402), 2023

</details>

<sub>Written from 231 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
