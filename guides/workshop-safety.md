# Workshop safety

[Home](../README.md) › [Guides](README.md)

**In short:** Wear goggles, never do dangerous jobs alone, stay with charging batteries, and switch tools off after use<sup>[1](https://bbs.robomaster.com/article/1969149) [2](https://bbs.robomaster.com/article/7650)</sup>. The risks are real: runaway robots have hurt people, and one team's capacitor bank exploded in 2026<sup>[3](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md) [4](https://bbs.robomaster.com/article/1884263)</sup>. A new team should start with four rules: a wireless power cut on every robot, two people for risky work, attended charging, and training before machine use<sup>[3](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md) [2](https://bbs.robomaster.com/article/7650) [5](https://bbs.robomaster.com/article/931709)</sup>. Limits from competition rules carry their season below, so check the current manual.

## What can hurt you, and how to prevent it

| Hazard | Do this | Numbers | Watch out for |
|---|---|---|---|
| Lithium batteries | Stay while charging, stop when full, store in an explosion-proof box<sup>[6](https://bbs.robomaster.com/article/8696)</sup> | About 75% charge for long storage<sup>[7](https://bbs.robomaster.com/article/8704)</sup> | Metal tables and carbon plates can short them<sup>[7](https://bbs.robomaster.com/article/8704)</sup> |
| Capacitor banks (store energy for fast release) | Two people, one ready to cut power<sup>[8](https://bbs.robomaster.com/article/1936347)</sup> | One exploded at about 410 V<sup>[4](https://bbs.robomaster.com/article/1884263)</sup> | Bad solder joints: check both sides of the board<sup>[4](https://bbs.robomaster.com/article/1884263)</sup> |
| Projectiles | Wear goggles, never aim at people, clear the impact area<sup>[9](https://bbs.robomaster.com/article/9238) [10](https://bbs.robomaster.com/wiki/91166/816172)</sup> | RMUC 2026 hero long-range test: a member near the target means 0 for the item and minus 20 points<sup>[11](https://bbs.robomaster.com/wiki/36240299/1637656)</sup> | Balls catch fire easily: store away from heat<sup>[12](https://bbs.robomaster.com/article/2007)</sup> |
| Air tanks | Fix firmly, put the regulator directly at the outlet<sup>[13](https://bbs.robomaster.com/article/9236) [14](https://bbs.robomaster.com/article/555609)</sup> | 2025 rules: at most 20 MPa in the bottle, 0.8 MPa working pressure<sup>[14](https://bbs.robomaster.com/article/555609)</sup> | Release pressure before pulling a tube<sup>[15](https://bbs.robomaster.com/article/1945317)</sup> |
| Drills, lathes | Clamp work, wear goggles, cover long hair<sup>[15](https://bbs.robomaster.com/article/1945317) [16](https://bbs.robomaster.com/article/8679)</sup> | Lathe tool sticks out at most 1.5 times its height<sup>[16](https://bbs.robomaster.com/article/8679)</sup> | No gloves; stop before clearing chips<sup>[15](https://bbs.robomaster.com/article/1945317) [17](https://bbs.robomaster.com/article/7709)</sup> |
| CNC engraver | Check cooling and lubrication, start with a hand at the emergency stop<sup>[18](https://bbs.robomaster.com/article/8688)</sup> | Stock over 2 mm thicker than the cut depth<sup>[18](https://bbs.robomaster.com/article/8688)</sup> | Never leave it while it runs<sup>[19](https://bbs.robomaster.com/article/9582)</sup> |
| Lasers | Get trained before using the laser cutter<sup>[20](https://bbs.robomaster.com/article/9220)</sup> | RL35 aiming sight: Class IIIB, up to 35 mW<sup>[21](https://bbs.robomaster.com/wiki/20204847/811035)</sup> | Keep the sight's beam away from eyes |
| Drones | Remove propellers before debugging<sup>[22](https://bbs.robomaster.com/article/4832)</sup> | Stay at least 5 m away when arming the motors<sup>[23](https://bbs.robomaster.com/article/9550)</sup> | After a crash, wait until propellers stop<sup>[23](https://bbs.robomaster.com/article/9550)</sup> |

## Power up a new robot in this order

1. With power off, check all wiring twice<sup>[2](https://bbs.robomaster.com/article/7650) [24](https://bbs.robomaster.com/article/8690)</sup>. One team skipped a full check, and a shorted wire destroyed four motor and driver sets<sup>[25](https://bbs.robomaster.com/article/9551)</sup>.
2. Fit a remote power cut. RoboGrinder (Virginia Tech) requires a wireless relay before any motor tuning<sup>[3](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md)</sup>.
3. Lift the robot off the ground<sup>[26](https://github.com/kanbudongyeyaokan/SYSU_Infantry) [27](https://github.com/zeitvex/RC_WheelLeg)</sup>.
4. Connect by remote desktop, because monitor cables can wrap around a runaway robot<sup>[28](https://github.com/pym96/MA_training)</sup>.
5. Start in zero-torque or low-power mode<sup>[26](https://github.com/kanbudongyeyaokan/SYSU_Infantry)</sup>.
6. Check the emergency stop, then motor IDs, directions, zero positions and limits<sup>[27](https://github.com/zeitvex/RC_WheelLeg)</sup>.
7. If anything moves unexpectedly, cut power first, then inspect<sup>[7](https://bbs.robomaster.com/article/8704)</sup>.

**Exception:** some mechanisms are unsafe to switch off mid-cycle. On one 2026 rubber-powered dart launcher, never cut power while the slider holds an unlocked carriage; reset the fault, then unload or return the slider to the top<sup>[29](https://github.com/li718peizhe/feibiao)</sup>.

## When something goes wrong

- **Swollen battery:** stop using it, never puncture it, report it, and put it in campus battery recycling<sup>[30](https://bbs.robomaster.com/article/1062) [6](https://bbs.robomaster.com/article/8696)</sup>.
- **Capacitor fault:** cut the low-voltage supply, then drain the bank slowly through a high-power resistor<sup>[4](https://bbs.robomaster.com/article/1884263)</sup>. Never short it<sup>[31](https://github.com/GKD-RM-Lab/SuperCap_GKD)</sup>.
- **Uncontrolled firing, fire or drone runaway:** stop use until the review and fixes are done, as South China Tiger (SCUT) proposes<sup>[32](https://bbs.robomaster.com/wiki/50467823/1969858)</sup>.
- **Before any of this happens:** teach extinguisher use, escape routes, bandaging and burn care<sup>[33](https://bbs.robomaster.com/article/6842)</sup>.

## Last person out: check these

- [ ] No battery is charging, and chargers are disconnected<sup>[5](https://bbs.robomaster.com/article/931709)</sup>.
- [ ] Soldering irons and hot-air guns are unplugged<sup>[2](https://bbs.robomaster.com/article/7650)</sup>.
- [ ] Fired projectiles are collected<sup>[34](https://bbs.robomaster.com/wiki/957031/59215)</sup>.
- [ ] Equipment power is off and doors are locked. Teams differ on cutting the main breaker, so ask your lead<sup>[5](https://bbs.robomaster.com/article/931709) [35](https://bbs.robomaster.com/article/8710)</sup>.

## For team leads: rules people actually follow

- **Keep them few.** ARTINX (SUSTech) found its 2023 rules failed through too many clauses, patchy training and weak supervision<sup>[36](https://bbs.robomaster.com/article/9418)</sup>.
- **Control machine access.** Triple i (Tiangong University) requires training, a check, and an experienced person at first use<sup>[5](https://bbs.robomaster.com/article/931709)</sup>.
- **Control live fire.** Illini RoboMaster (UIUC, 2018) fired only outdoors in empty areas with a lead present<sup>[37](https://bbs.robomaster.com/article/3964)</sup>.
- **Use physical limits.** Keeping the angle grinder in the machining room works better than reminders, says the captain of FYT (Central South University)<sup>[38](https://bbs.robomaster.com/article/9192)</sup>.

## Read next

- **[TUP Lab Management Rules v1.3, Shenyang Aerospace University](../translations/team-admin/project-management/tup-lab-management-rules/tup-lab-management-rules.pdf)** `EN`: English lab rules to adapt, covering permissions for machines, wiring and shooter tests.
- **[RoboGrinder embedded manual in English, with a glossary](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md)** `EN`: English embedded manual from a US team that puts its power-relay rule first.
- **[TUP CNC Engraver Operating Rules, Shenyang Aerospace University](../translations/mechanical/manufacturing/tup-cnc-engraver-rules/tup-cnc-engraver-rules.pdf)** `EN`: English operating rules for a CNC engraver.
- **[Wireless Switch Power Meter User Manual V2.0.0 (CUIT, Hyacinth)](../translations/electrical/debug-tools/cuit-hyacinth-wireless-power-meter/cuit-hyacinth-wireless-power-meter.pdf)** `EN`: English manual for a power module that doubles as a remote kill switch.
- **[Accident report: capacitor bank short in an electromagnetic dart launcher](https://bbs.robomaster.com/article/1884263)**: Full report on a 410 V capacitor bank explosion, with photos, root cause and lessons.
- **[Guangzhou Maritime University ICBK: Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8704)**: Lab rules covering batteries, storage, cutting tools and hot tools.

<details><summary>Sources (38)</summary>

1. [RMUC 2027 Participant Manual V1.1.0 (December 2026)](https://bbs.robomaster.com/article/1969149), 2026
2. [Tongji University SuperPower: RMUC 2021 Season Plan](https://bbs.robomaster.com/article/7650), 2020
3. [RoboGrinder embedded manual in English, with a glossary](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md), RoboGrinder (Virginia Tech)
4. [Accident report: capacitor bank short in an electromagnetic dart launcher](https://bbs.robomaster.com/article/1884263), SPR (China University of Petroleum, Beijing), 2026
5. [Lab Safety and Cleanliness Rules (Tiangong University, 2025)](https://bbs.robomaster.com/article/931709), Triple i, 2025
6. [Beijing Institute of Technology Dream Chaser Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8696), 2021
7. [Guangzhou Maritime University ICBK: Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8704), 2021
8. [Zhejiang University Hello World Team RM2026 Buffer Capacitor Control Design](https://bbs.robomaster.com/article/1936347), Hello World, 2026
9. [South China Agricultural University Taurus Team Season Plan (RMUC 2023)](https://bbs.robomaster.com/article/9238), 2022
10. [Robot mechanical design process, from requirements to iteration (RM Award 2025)](https://bbs.robomaster.com/wiki/91166/816172), South China Tiger (South China University of Technology), 2025
11. [RMUC 2026 hero assessment tests: slalom and shot grouping](https://bbs.robomaster.com/wiki/36240299/1637656), 2026
12. [Yanshan University: RoboMasters 2016 new projectile performance test report](https://bbs.robomaster.com/article/2007), 2016
13. [Jilin University TARS_Go: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9236), 2022
14. [RoboMaster 2025 University Series Robot Building Specifications Manual V1.1.0](https://bbs.robomaster.com/article/555609), 2025
15. [Beginner mechanical tutorial 03: common parts and tools handbook](https://bbs.robomaster.com/article/1945317), AIM (University of Nottingham Ningbo China), 2026
16. [Hunan University Yuelu Team Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8679), 2021
17. [Nanchang University Passion 2021 Season Plan](https://bbs.robomaster.com/article/7709), 2020
18. [Shenzhen Technology University Hanjiang Team Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8688), 2021
19. [Sichuan University Hotpot: RMUC 2024 season plan](https://bbs.robomaster.com/article/9582), 2023
20. [Shanghai University SRM 2023 RMUC season plan](https://bbs.robomaster.com/article/9220), 2022
21. [Red Laser Sight RL35: official English manual and CAD (discontinued)](https://bbs.robomaster.com/wiki/20204847/811035), 2025
22. [Official RM2019 drone frame reference design (E2000 Pro, N3, Guidance)](https://bbs.robomaster.com/article/4832), RoboMaster Organizing Committee (DJI), 2019
23. [Chongqing University Qianli: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9550), 2023
24. [Southwest Jiaotong University Helios: RMUC 2022 Season Plan](https://bbs.robomaster.com/article/8690), 2021
25. [Tiangong University and Tianjin University of Technology LIF304 2024 RMUC season plan](https://bbs.robomaster.com/article/9551), 2023
26. [SYSU 2026 infantry firmware framework (STM32F407, FreeRTOS)](https://github.com/kanbudongyeyaokan/SYSU_Infantry), Sun Yat-sen University, 2026
27. [Four-legged wheeled ROBOCON robot design files, QQ group 767195310](https://github.com/zeitvex/RC_WheelLeg), HYNova (Shandong Huayu University of Technology), 2026
28. [Hunan University Yuelu 2022: introduction to computer vision and the RoboMaster vision group](https://github.com/pym96/MA_training), 2024
29. [Dart launcher firmware, MuJoCo simulation and test logs](https://github.com/li718peizhe/feibiao), 2026
30. [LiPo battery care for beginners: swelling, charging and storage](https://bbs.robomaster.com/article/1062), 2015
31. [RM2025 supercapacitor controller based on the HKUST design, with bring-up guide](https://github.com/GKD-RM-Lab/SuperCap_GKD), GKD (University of Chinese Academy of Sciences), 2025
32. [South China Tiger quality management process and fault severity levels](https://bbs.robomaster.com/wiki/50467823/1969858), South China Tiger (South China University of Technology), 2026
33. [Jiangsu University FIVE PINES: RoboMaster 2020 Season Plan](https://bbs.robomaster.com/article/6842), 2019
34. [TARS Go RM2025 team rules: lab safety, finance and member assessment](https://bbs.robomaster.com/wiki/957031/59215), TARS Go (Jilin University), 2025
35. [Guangdong Univ. of Technology DynamicX Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8710), 2021
36. [SUSTech ARTINX Season Review (RM2023)](https://bbs.robomaster.com/article/9418), 2023
37. [University of Illinois Urbana-Champaign Illini RoboMaster: 2018 season plan](https://bbs.robomaster.com/article/3964), 2018
38. [Outstanding Captain's Season Report (Central South University FYT, 2022)](https://bbs.robomaster.com/article/9192), 2022

</details>

<sub>Written from 206 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
