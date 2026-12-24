# What changed in the rules each season

[Home](../README.md) › [Guides](README.md)

**In short:** Rules change every season, so a team report only fits the rules of its own season. For 2027 the hero (the 42 mm shooter) and the engineer merge into the Heavy Engineer (also called heavy robot), drones stop shooting, and swerve steering motors no longer count as chassis power<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149) [2](https://bbs.robomaster.com/wiki/78890980/2226768)</sup>. A new team in North America should start at ARC, which has its own rules ([ARC 2027 season](arc-2027-season.md)). For RMUC (the full championship) or RMUL (the smaller league), we suggest a reliable heavy robot and accurate 17 mm fire first. Check every number here against the current manual; RMUC 2027 V1.0.0 came out on 15 October 2026, in English on 28 October<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## RMUC 2027: numbers to design to

Three terms help here. **Heat** builds with each shot and limits how long a robot can fire. **Assembly**, new in 2026, means fitting dumbbell-shaped energy units together at a "tech core," and the **outpost** is a structure that protects the base while it stands<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf) [4](https://bbs.robomaster.com/article/6730)</sup>.

| Topic | 2026 | 2027 | What to do |
|---|---|---|---|
| Heavy robot | Separate hero and engineer; engineer had 120 W<sup>[3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup> | 400 HP at start, up to 600; always 50 W<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | Save weight and drive power |
| 42 mm launcher | On the hero | Waits on a workbench; unlocks after level 3 assembly or 5 minutes, earlier if behind<sup>[5](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | Practice mounting it |
| Chassis power | Steering motors counted since 2022<sup>[6](https://bbs.robomaster.com/article/8688)</sup> | Steering, leg joint and climb-only motors exempt<sup>[2](https://bbs.robomaster.com/wiki/78890980/2226768)</sup> | Consider swerve (each wheel steers) |
| Tunnel | 250 mm high; 2x cooling for 120 s<sup>[7](https://bbs.robomaster.com/wiki/28708500/1263726)</sup> | New one replaces the fly ramp; 1.5x cooling for 120 s<sup>[2](https://bbs.robomaster.com/wiki/78890980/2226768)</sup> | Get the inside size from the manual |
| Armor damage | 1.5x in a small center zone on base and outpost<sup>[8](https://bbs.robomaster.com/wiki/21498773/841253)</sup> | 0.5x inside a "reinforced circle," 1.5x outside<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | Raise hit rate, tighten spread |
| Base and outpost | 5000 and 1500 HP<sup>[9](https://bbs.robomaster.com/wiki/78984133/2119969)</sup> | 10,000 and 1000 HP<sup>[9](https://bbs.robomaster.com/wiki/78984133/2119969)</sup> | Plan for matches where both bases survive |
| Drones | Shoot; 750 rounds<sup>[8](https://bbs.robomaster.com/wiki/21498773/841253)</sup> | Up to 4 per round, 150 to 249 g each, no shooting<sup>[2](https://bbs.robomaster.com/wiki/78890980/2226768)</sup> | Do not reuse a shooting drone |

- **Winning on time:** if both bases survive, control score decides, then attack damage, then remaining health. Holding both outpost zones earns 1 point per second; both base zones earn 3<sup>[10](https://bbs.robomaster.com/wiki/103309542/2018340)</sup>.
- **Tunnel size:** the published 270 mm height and 350 mm width are outside sizes, not your clearance<sup>[2](https://bbs.robomaster.com/wiki/78890980/2226768)</sup>.
- **Tunnel bonus:** read three cards in order within 3 s to get the cooling. Reading only the two end cards gives 25% defense for 30 s<sup>[10](https://bbs.robomaster.com/wiki/103309542/2018340)</sup>.
- **Launcher limits:** 16.5 m/s, heat limit 300, cooling 100 per second<sup>[5](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. One team reads this as a 3-shot burst, then at most 1 shot per second<sup>[11](https://bbs.robomaster.com/wiki/79756928/2000136)</sup>.
- **Launcher build:** isolate it electrically from the robot<sup>[12](https://bbs.robomaster.com/article/2256871)</sup>. One team reads the weight limit as 6 kg<sup>[13](https://bbs.robomaster.com/wiki/79795306/1991696)</sup>.
- **Sentry (the robot that runs itself):** automatic mode gets 400 HP, heat limit 260 and 100 W. Semi-automatic gets only 200 HP, 100 and 60 W<sup>[10](https://bbs.robomaster.com/wiki/103309542/2018340)</sup>.

## RMUL 2027: skip the gripper

- The heavy robot replaces the hero in 3v3<sup>[14](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- The September 2026 preview gives it no assembly task. Its launcher is unlocked from the start, but the robot must install it during the match<sup>[5](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- The 3v3 field gains a tunnel and a workbench, and control-zone rules change<sup>[14](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- Our suggestion: build driving, aiming and launcher mounting first.

## Old advice that no longer holds

- **"Swerve is not worth the power."** The 2027 exemption moved RCS (Xiamen University) to swerve for its infantry (standard 17 mm robots), with omni wheels as fallback<sup>[15](https://bbs.robomaster.com/wiki/79252748/1977029)</sup>.
- **"Use suction cups."** Suction stopped working for Calibur (National University of Singapore) on 2026 energy units, so it switched to a finger gripper<sup>[16](https://github.com/yammmyu/RM2026_Engineer_Arm)</sup>.
- **"Fit two sentry barrels."** The sentry has had one 17 mm launcher since 2026<sup>[17](https://bbs.robomaster.com/wiki/21739808/834898) [10](https://bbs.robomaster.com/wiki/103309542/2018340)</sup>.
- **"Reuse old armor photos."** The armor plate pattern changes for 2027, so expect to retrain your detector<sup>[18](https://bbs.robomaster.com/article/1985797)</sup>.
- **"Read chassis power from the referee system."** In 2027 it reports only buffer energy (the reserve for short power peaks), so plan your own power sensor<sup>[19](https://github.com/CUBOT-robomaster/Referee)</sup>.
- **"Build around a bonus."** Balancing infantry gained 50% extra cooling in 2021, lost it in 2024, and lost their category in 2025<sup>[20](https://bbs.robomaster.com/article/8521) [21](https://bbs.robomaster.com/article/9577) [22](https://bbs.robomaster.com/wiki/2436481/113471)</sup>.

## RMUC season by season: is that old report still valid?

Find the report's season, then read every row above it to see what has changed since. The 2027 answers are early choices, not match results.

| Season | Main changes | How teams answered |
|---|---|---|
| 2027 | Heavy robot, small drones, new armor rule, control score<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149) [10](https://bbs.robomaster.com/wiki/103309542/2018340)</sup> | Swerve and step-climbing chassis<sup>[15](https://bbs.robomaster.com/wiki/79252748/1977029) [13](https://bbs.robomaster.com/wiki/79795306/1991696)</sup> |
| 2026 | 17 mm damage doubled to 20, heat limits cut; 250 mm tunnel, 70 mm bumps; energy units replace ore<sup>[23](../translations/rules/rule-analysis/tongji-superpower-rule-analysis-2026/tongji-superpower-rule-analysis-2026.pdf) [24](https://bbs.robomaster.com/wiki/49406239/1942868) [3](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)</sup> | Accuracy over volume, folding hero, finger gripper<sup>[25](https://bbs.robomaster.com/wiki/22675807/972654) [26](../translations/mechanical/hero/great-lakes-tunnel-hero-2026/great-lakes-tunnel-hero-2026.pdf) [16](https://github.com/yammmyu/RM2026_Engineer_Arm)</sup> |
| 2025 | 20,000 J chassis energy budget; infantry limit 25 m/s; two infantry at nationals, not three<sup>[27](https://bbs.robomaster.com/wiki/5275681/343818)</sup> | Energy logging, wireless charging, aiming that models air drag<sup>[28](https://bbs.robomaster.com/wiki/4557148/237511) [29](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf) [30](https://bbs.robomaster.com/wiki/20223328/804666)</sup> |
| 2024 | Tunnel 450 mm high; supplied 17 mm balls cut from 1500 to 400<sup>[31](https://bbs.robomaster.com/article/9566)</sup> | Smaller robots, larger magazines<sup>[31](https://bbs.robomaster.com/article/9566)</sup> |
| 2023 | Sentry leaves its rail and runs itself; ore slot moves in six axes<sup>[32](https://bbs.robomaster.com/article/9204) [33](https://bbs.robomaster.com/article/9224)</sup> | Self-navigation, six-axis arms<sup>[34](https://bbs.robomaster.com/article/9423) [35](https://bbs.robomaster.com/article/9202)</sup> |
| 2022 | More rough road, rotating outpost armor; steering motors count as chassis power<sup>[36](https://bbs.robomaster.com/article/8687) [6](https://bbs.robomaster.com/article/8688)</sup> | Better suspension, aiming at spinning armor<sup>[36](https://bbs.robomaster.com/article/8687)</sup> |
| 2021 | Coins buy ammo; engineers mine ore<sup>[37](https://bbs.robomaster.com/article/7672)</sup> | Mining and the engineer came first<sup>[38](https://bbs.robomaster.com/article/7678) [39](https://bbs.robomaster.com/article/7741)</sup> |
| 2020 | Darts, radar and outpost added<sup>[40](https://bbs.robomaster.com/article/6686)</sup> | Lighter, smaller robots; stricter power control<sup>[41](https://bbs.robomaster.com/article/6954)</sup> |

## When a new manual appears: seven checks

1. Read the list of main changes, section 1.2 in RMUC 2027<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
2. Check terrain first. Alliance (NJUST) said none of its 2025 robots could have left its own half in 2026<sup>[42](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)</sup>.
3. Have every robot group review its rules. Tianjin University partly blamed a misdirected 2023 hero on too few people reading them<sup>[43](https://bbs.robomaster.com/article/9562)</sup>.
4. Read version numbers as X.Y.Z: a new Y changes mechanics or field, a new Z is meant only for corrections<sup>[1](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Check both, because 2026 V2.0.1 changed hero heat limits<sup>[44](https://bbs.robomaster.com/wiki/20204847/809871)</sup>.
5. Compare versions with a PDF tool, because revision logs list only key updates<sup>[45](https://bbs.robomaster.com/wiki/20204847/811012)</sup>.
6. Watch the Chinese list. The 2026 manual had 12 versions, and no English edition of the last is listed<sup>[46](https://bbs.robomaster.com/wiki/20204847/809871)</sup>.
7. Look up unclear points in the official Q&A, which has the same force as the manual<sup>[45](https://bbs.robomaster.com/wiki/20204847/811012)</sup>. Do not rely on AI assistants, which may quote old seasons<sup>[47](https://bbs.robomaster.com/article/1942558)</sup>.

Keep heat, damage and speed limits as settings in code, so an update takes minutes. Changes during a competition will not alter robot structure requirements<sup>[45](https://bbs.robomaster.com/wiki/20204847/811012)</sup>. Updates before it can, as with the battery rules in December 2024<sup>[48](https://bbs.robomaster.com/wiki/8337157/555609)</sup>.

## Read next

- **[2026 Rule Analysis and Robot Roles, Tongji University SuperPower (RM2026)](../translations/rules/rule-analysis/tongji-superpower-rule-analysis-2026/tongji-superpower-rule-analysis-2026.pdf)** `EN`: Start here, in English: 2026 rule changes by robot, with numbers and what they mean for tactics.
- **[RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149)**: Official RMUC 2027 manual, also available in English ([links](../rules/rmuc.md)); section 1.2 lists the season's main changes.
- **[RoboMaster 2027 University Series Rule Changes Preview (September 2026)](https://bbs.robomaster.com/wiki/20204847/1969149)**: Official 2027 preview (Chinese) covering heavy robot limits for both RMUC and RMUL.
- **[How to read the rulebooks: version numbers, Q&A status and what gets translated](https://bbs.robomaster.com/wiki/20204847/811012)**: Explains manual version numbers, the authority of Q&A answers and what gets translated.
- **[Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf)** `EN`: In English: how the engineer's task changed in 2026, and one team's full design in response.
- **[RMUC 2026 Competition Rules Manual V2.1.0 (16 Jul 2026, latest)](https://bbs.robomaster.com/wiki/20204847/809871)**: RMUC 2026 manual V2.1.0 (Chinese) with a dated change log; V2.2.0 of August 2026 came later.

<details><summary>Sources (48)</summary>

1. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
2. [RMUC 2027 rule changes analyzed against 2026](https://bbs.robomaster.com/wiki/78890980/2226768), Jingang (Hebei Normal University), 2027
3. [Central South University FYT Engineer Robot Full Technical Report (RM2026)](../translations/mechanical/engineer/csu-fyt-engineer-report-2026/csu-fyt-engineer-report-2026.pdf), FYT, 2026
4. [Xiangtan University Pathfinder: RMUC 2020 Season Plan](https://bbs.robomaster.com/article/6730), 2019
5. [RoboMaster 2027 University Series Rule Changes Preview (September 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
6. [Shenzhen Technology University Hanjiang Team Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8688), 2021
7. [Fudan EGA reading of the RMUC 2026 rules](https://bbs.robomaster.com/wiki/28708500/1263726), EGA (Fudan University), 2026
8. [RM2026 rule changes by robot type and what they mean for design](https://bbs.robomaster.com/wiki/21498773/841253), TRoMaC (Taiyuan University of Technology), 2026
9. [RMUC 2027 rule change analysis: field, robots and match mechanics](https://bbs.robomaster.com/wiki/78984133/2119969), Qiqi (Shandong University of Technology), 2027
10. [RM2027 sentry plan with review of 2026 navigation failures](https://bbs.robomaster.com/wiki/103309542/2018340), IRobot (Xidian University), 2027
11. [Modular 42 mm shooter for the 2027 heavy robot](https://bbs.robomaster.com/wiki/79756928/2000136), Mas robot (Hebei University of Technology), 2027
12. [Isolated CAN repeater for the 2027 modular 42 mm shooter](https://bbs.robomaster.com/article/2256871), Virtus Apex (Fuzhou University Zhicheng College), 2027
13. [Heavy robot design for RMUC 2027 (merged hero and engineer)](https://bbs.robomaster.com/wiki/79795306/1991696), VGD (Chang'an University), 2027
14. [RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969150), 2026
15. [RCS 2027 infantry design: comparing ways to fit through the tunnel](https://bbs.robomaster.com/wiki/79252748/1977029), RCS (Xiamen University), 2027
16. [RM2026 engineer robot 6-DOF arm and Fin-Ray gripper design write-up](https://github.com/yammmyu/RM2026_Engineer_Arm), Calibur Robotics (National University of Singapore), 2026
17. [RMUC 2026 rule change analysis by PIP](https://bbs.robomaster.com/wiki/21739808/834898), PIP (Beijing University of Technology), 2026
18. [RM2027 armor plate dataset converter (old photos to new plate art)](https://bbs.robomaster.com/article/1985797), Transistor (Beihang University), 2027
19. [RM2027 referee system serial protocol library in portable C11](https://github.com/CUBOT-robomaster/Referee), CUBOT, 2027
20. [North China Univ. of Science and Technology Horizon Team Season Summary (2021)](https://bbs.robomaster.com/article/8521), 2021
21. [Xidian University IRobot Season Plan (RMUC 2024)](https://bbs.robomaster.com/article/9577), 2023
22. [RM2025 infantry robot plan from Zhejiang Sci-Tech University](https://bbs.robomaster.com/wiki/2436481/113471), DragonBot (Zhejiang Sci-Tech University), 2025
23. [2026 Rule Analysis and Robot Roles, Tongji University SuperPower (RM2026)](../translations/rules/rule-analysis/tongji-superpower-rule-analysis-2026/tongji-superpower-rule-analysis-2026.pdf), SuperPower, 2026
24. [Why RPS chose a melee hero for RM2026: map and rule change analysis](https://bbs.robomaster.com/wiki/49406239/1942868), RoboPioneers (China University of Petroleum, East China), 2026
25. [WDR reading of the RMUC 2026 rule changes](https://bbs.robomaster.com/wiki/22675807/972654), Wandering (Hefei University of Technology, Xuancheng), 2026
26. [RM2026 Tunnel-Passing Lob-Shot Hero Robot, Mechanical Design (The Great Lakes)](../translations/mechanical/hero/great-lakes-tunnel-hero-2026/great-lakes-tunnel-hero-2026.pdf), 2026
27. [ARTINX infantry requirements for RMUC 2025](https://bbs.robomaster.com/wiki/5275681/343818), ARTINX (Southern University of Science and Technology), 2025
28. [Triple i 2025 hero robot requirements and design plan](https://bbs.robomaster.com/wiki/4557148/237511), Triple i (Civil Aviation University of China and Tiangong University), 2025
29. [Supercapacitor and Wireless Charging System Technical Report, HKUST ENTERPRIZE (2025)](../translations/electrical/supercapacitors/hkust-supercap-wireless-charging-report-2025/hkust-supercap-wireless-charging-report-2025.pdf), ENTERPRIZE, 2025
30. [RPS 2025 auto-aim algorithm and test results](https://bbs.robomaster.com/wiki/20223328/804666), RoboPioneers (China University of Petroleum, East China), 2025
31. [University of South China MA 2024 RMUC season plan](https://bbs.robomaster.com/article/9566), 2023
32. [Shanghai University of Engineering Science Birdiebot: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9204), 2022
33. [Southeast University 3SE: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9224), 2022
34. [China University of Petroleum (East China) RPS Team Season Summary (2023)](https://bbs.robomaster.com/article/9423), 2023
35. [Capital Normal University PIE: RMUC 2023 season plan](https://bbs.robomaster.com/article/9202), 2022
36. [RMUC 2022 Season Plan, Jiangxi University of Science and Technology Chengfeng](https://bbs.robomaster.com/article/8687), 2021
37. [Northeast Forestry University Ares RM2021 season plan](https://bbs.robomaster.com/article/7672), 2020
38. [RMUC 2021 Season Plan, Anhui Institute of Information Technology Artisans](https://bbs.robomaster.com/article/7678), 2020
39. [Southwest Jiaotong University Helios: RMUC 2021 Season Plan](https://bbs.robomaster.com/article/7741), 2020
40. [Shanghai Jiao Tong University Jiaolong: Season Plan (RMUC 2020)](https://bbs.robomaster.com/article/6686), 2019
41. [Southwest Jiaotong University Helios Season Plan, RMUC 2020](https://bbs.robomaster.com/article/6954), 2020
42. [RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf), Alliance, 2026
43. [Tianjin University Beiyang Jijia RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9562), 2023
44. [RMUC 2026 Competition Rules Manual V2.1.0 (16 Jul 2026, latest)](https://bbs.robomaster.com/wiki/20204847/809871), 2025
45. [How to read the rulebooks: version numbers, Q&A status and what gets translated](https://bbs.robomaster.com/wiki/20204847/811012), 2027
46. [RMUC 2026 rulebooks in English and Chinese, all versions](https://bbs.robomaster.com/wiki/20204847/809871), 2026
47. [How to use AI assistants for robot debugging without losing your own skills](https://bbs.robomaster.com/article/1942558), 2026
48. [RoboMaster 2025 University Series Robot Building Specifications Manual V1.1.0](https://bbs.robomaster.com/wiki/8337157/555609), 2025

</details>

<sub>Written from 1539 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
