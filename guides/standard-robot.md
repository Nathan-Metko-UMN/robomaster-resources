# Standard (infantry) robot

[Home](../README.md) › [Guides](README.md)

**In short:** Build one plain robot first. If nobody on the team has built and tuned a chassis, start with mecanum wheels, which are [cheaper and easier to tune](chassis-suspension.md); if someone has, omni is the common choice today. One 2023 review calls omni the best value, because swerve and balancing robots are hard and expensive to develop<sup>[1](https://bbs.robomaster.com/article/9201)</sup>. Aim for about 530 x 510 mm, 430 to 440 mm high and 17.5 to 19 kg<sup>[2](https://bbs.robomaster.com/article/43412) [3](https://bbs.robomaster.com/article/715920) [4](https://bbs.robomaster.com/article/815930)</sup>. Add a low tunnel version only if your event has the 250 mm tunnel and your plain robot already works.

## Pick the wheels by experience

| Wheels | Choose it when | Example robot | Watch out for |
|---|---|---|---|
| Omni: free sideways rollers | Someone on the team has built and tuned a chassis | FYT (Central South), 2024: 17.8 kg, 530 x 510 x 430 mm, 3.2 m/s<sup>[2](https://bbs.robomaster.com/article/43412)</sup> | Uses energy less efficiently than mecanum<sup>[5](https://bbs.robomaster.com/article/9464)</sup> |
| Mecanum: angled rollers | It is the team's first chassis, or money or experience is short<sup>[1](https://bbs.robomaster.com/article/9201)</sup> | ENTERPRIZE (HKUST), 2024: 21 kg bare, 505 x 490 x 450 mm<sup>[6](https://bbs.robomaster.com/article/766927)</sup> | Spins slower than omni in duels<sup>[5](https://bbs.robomaster.com/article/9464)</sup> |
| Swerve: each wheel steers | You already have a working robot and more budget<sup>[1](https://bbs.robomaster.com/article/9201)</sup> | RoboPioneers (UPC East China), 2023: 22.3 kg, 539 x 539 x 490 mm, 3.4 m/s<sup>[7](https://bbs.robomaster.com/article/9422)</sup> | Heavy modules cost one team agility<sup>[8](https://bbs.robomaster.com/article/9546)</sup> |

## Decide if you need the tunnel

The tunnel is a low passage on the RMUC field. It was 550 mm wide and 450 mm high in 2025, then 800 x 250 mm in 2026<sup>[9](https://bbs.robomaster.com/wiki/2436481/113471) [10](https://bbs.robomaster.com/wiki/21518048/824531)</sup>. Check the current manual before you fix any dimension.

To fit under 250 mm, choose one type of gimbal (the aiming turret):

- **Fixed low gimbal:** lower risk, and it can fire inside the tunnel<sup>[11](https://bbs.robomaster.com/wiki/79252748/1977029)</sup>. It has little up and down travel and poor access to lower electronics<sup>[12](https://bbs.robomaster.com/wiki/98109555/2002851)</sup>.
- **Folding gimbal:** Taurus (SCAU) folded to 245 mm in 2026 and still aimed from -12 to +35 degrees<sup>[13](https://bbs.robomaster.com/article/1970152)</sup>. Some folding designs cannot turn or fire in the tunnel<sup>[11](https://bbs.robomaster.com/wiki/79252748/1977029)</sup>.

## Design to these target numbers

| Item | Plain omni robot | Tunnel robot |
|---|---|---|
| Weight | 17.5 to 19 kg<sup>[14](https://bbs.robomaster.com/article/21990) [4](https://bbs.robomaster.com/article/815930)</sup> | 17.85 kg on Taurus<sup>[13](https://bbs.robomaster.com/article/1970152)</sup> |
| Height | 430 to 440 mm<sup>[2](https://bbs.robomaster.com/article/43412) [3](https://bbs.robomaster.com/article/715920)</sup> | Draw 240 mm at most, to allow for assembly errors<sup>[13](https://bbs.robomaster.com/article/1970152)</sup> |
| Ground clearance | Over 45 mm, so 42 mm balls cannot jam underneath<sup>[15](https://bbs.robomaster.com/article/9063)</sup> | 30 to 35 mm; under 20 mm can ground out<sup>[13](https://bbs.robomaster.com/article/1970152) [16](https://bbs.robomaster.com/article/1970482) [17](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)</sup> |
| Balls carried | 500 as a target, 700 on a strong example<sup>[18](https://bbs.robomaster.com/wiki/91166/816172) [14](https://bbs.robomaster.com/article/21990)</sup> | 550 to 650<sup>[16](https://bbs.robomaster.com/article/1970482) [13](https://bbs.robomaster.com/article/1970152)</sup> |

Keep the center of gravity low. A 2022 omni robot reached 120 mm above ground, while two 2023 mecanum robots had 180 and 210 mm<sup>[19](https://bbs.robomaster.com/wiki/4571/9449) [20](https://bbs.robomaster.com/article/9424) [21](https://bbs.robomaster.com/article/9377)</sup>.

## Lay it out in this order

1. **Budget weight and height by part.** One 2027 plan splits 27.5 kg into chassis 12.5, gimbal 4.5, shooter and feed 3.0, referee system 2.5, armor and shell 2.4, battery 1.6, and the rest wiring and fasteners<sup>[22](https://bbs.robomaster.com/wiki/78920236/1974303)</sup>.
2. **Reserve the gimbal space.** It sets how much room is left in the chassis center<sup>[20](https://bbs.robomaster.com/article/9424)</sup>.
3. **Center the gimbal's turning axis on the chassis.** The gimbal then stays steady while the chassis spins<sup>[23](https://bbs.robomaster.com/article/9568)</sup>.
4. **Put the hopper (ball magazine) in the chassis.** Balls stored in the gimbal slow its aiming<sup>[24](https://bbs.robomaster.com/article/9550)</sup>. Make the loading opening large<sup>[25](https://bbs.robomaster.com/wiki/697214/8826)</sup>.
5. **Place the referee parts.** Keep shielding material out of a 70 mm hemisphere around the referee main controller<sup>[26](https://bbs.robomaster.com/wiki/8552994/564555)</sup>. Keep the computer out of the speed module's clear zone, or your hits may not count as yours<sup>[27](https://bbs.robomaster.com/article/555578)</sup>.
6. **Give each system its own bay:** hopper, battery, control boards and supercapacitor (short-term power storage)<sup>[28](https://bbs.robomaster.com/wiki/29222608/1315531)</sup>.
7. **Plan repairs.** Aim to swap most modules, or any single wire, within 3 minutes<sup>[7](https://bbs.robomaster.com/article/9422)</sup>. Hang electronics from the upper frame on plates held by four screws<sup>[29](https://bbs.robomaster.com/article/9454)</sup>.

## Avoid these mistakes

- **Too many goals:** COD (Liaoning) wanted low weight, tunnel passage, ramp jumps and fast spin together in 2024, and later called the plan unrealistic<sup>[30](https://bbs.robomaster.com/wiki/5580477/371661)</sup>. Pick one or two.
- **Stacked parts:** on a 2026 WEILAI (Qingdao) robot, shooter repair meant removing the computer, a motor controller and the gimbal top plate<sup>[31](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)</sup>.
- **No wiring space:** Tongji ran short even with a nine-bay frame, so draw cables and connectors in CAD<sup>[32](https://bbs.robomaster.com/wiki/697214/8879)</sup>.
- **Low bumper:** a 2023 SCNU omni hit the ground when tilted and tipped over going down steps<sup>[29](https://bbs.robomaster.com/article/9454)</sup>.
- **No rollover plan:** robots tipped 281 times in 369 regional games in 2025, and only 36 righted themselves<sup>[33](https://bbs.robomaster.com/article/716404)</sup>.
- **Late testing:** one 2026 team found its tunnel and slope failures only after the full build<sup>[34](https://bbs.robomaster.com/wiki/50477308/1970105)</sup>. Test a rough mockup first.
- **Old armor brackets:** armor dimensions changed for 2027, so do not reuse older mounts unchecked<sup>[35](https://bbs.robomaster.com/article/760959)</sup>.

## Read next

- **[RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)** `EN`: Start here: an English report on a complete 2026 omni tunnel robot, with honest lessons about wiring and repair access.
- **[Shenyang Ligong University Ambition Omni-Wheel Mid-Feed Infantry Design (RM2025)](https://bbs.robomaster.com/article/715920)**: Closest match to the plain omni robot on this page: a compact, low-cost 2025 design with dimensions, frame materials and layout, meant as a reference for new teams.
- **[BIT DreamChaser Mecanum Infantry with Semi-Bottom Feed (RM2024)](https://bbs.robomaster.com/article/555578)**: Closest match to a first chassis: three mecanum versions, with faults and fixes explained (Chinese).
- **[RMUC 2025 compact omni-wheel infantry (SKT10-2.0) with design review](https://bbs.robomaster.com/article/815930)**: Compact 19 kg omni robot with reported speed and shooting results, plus a design review.
- **[SCAU Taurus Tunnel-Crossing Infantry Development Report (RM2026)](https://bbs.robomaster.com/article/1970152)**: Read this if you need the tunnel: how a 17.85 kg robot folds to 245 mm, with ranked requirements and linkage design.
- **[RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)** `EN`: English report on a very low 2026 active-suspension robot, useful for its weight and ground clearance problems.

<details><summary>Sources (35)</summary>

1. [Zhongkai University of Agriculture and Engineering Singularity: RMUC 2023 season plan](https://bbs.robomaster.com/article/9201), 2022
2. [Central South University FYT Infantry Technical Report (RM2024)](https://bbs.robomaster.com/article/43412), 2024
3. [Shenyang Ligong University Ambition Omni-Wheel Mid-Feed Infantry Design (RM2025)](https://bbs.robomaster.com/article/715920), Ambition, 2025
4. [RMUC 2025 compact omni-wheel infantry (SKT10-2.0) with design review](https://bbs.robomaster.com/article/815930), SKY Team (Hefei University of Technology), 2025
5. [Northeast Forestry University Ares: Technical Report (2023)](https://bbs.robomaster.com/article/9464), 2023
6. [RM2024 direct-drive mecanum infantry built for the tunnel (HKUST)](https://bbs.robomaster.com/article/766927), ENTERPRIZE (Hong Kong University of Science and Technology), 2024
7. [China University of Petroleum (East China) RPS RM2023 Infantry Technical Report](https://bbs.robomaster.com/article/9422), 2023
8. [Capital Normal University PIE RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9546), 2023
9. [RM2025 infantry robot plan from Zhejiang Sci-Tech University](https://bbs.robomaster.com/wiki/2436481/113471), DragonBot (Zhejiang Sci-Tech University), 2025
10. [Infantry plan for RMUC 2026: rule changes, specs and parts](https://bbs.robomaster.com/wiki/21518048/824531), MSE STAR (Wenhua College), 2026
11. [RCS 2027 infantry design: comparing ways to fit through the tunnel](https://bbs.robomaster.com/wiki/79252748/1977029), RCS (Xiamen University), 2027
12. [Design plan for two tunnel-crossing infantry robots (RMUC 2027)](https://bbs.robomaster.com/wiki/98109555/2002851), FGT (Chongqing University of Education), 2027
13. [SCAU Taurus Tunnel-Crossing Infantry Development Report (RM2026)](https://bbs.robomaster.com/article/1970152), Taurus, 2026
14. [RM2024 omni-wheel infantry with adaptive suspension and low center feed (FYT)](https://bbs.robomaster.com/article/21990), FYT (Central South University), 2024
15. [Capital Normal University PIE: Technical Report (2022)](https://bbs.robomaster.com/article/9063), 2022
16. [Wuyi University IMCA: Tunnel Infantry with Scissor-Lift Gimbal (RM2026)](https://bbs.robomaster.com/article/1970482), IMCA, 2026
17. [RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf), Alliance, 2026
18. [Robot mechanical design process, from requirements to iteration (RM Award 2025)](https://bbs.robomaster.com/wiki/91166/816172), SouthChinaTiger (South China University of Technology), 2025
19. [GDUT DynamicX: Infantry Robot Technical Report with Bottom-Feed Design (RM2022)](https://bbs.robomaster.com/wiki/4571/9449), 2023
20. [Infantry Robot Technical Report, Hunan University Yuelu (RM2023)](https://bbs.robomaster.com/article/9424), 2023
21. [RM2023 Robot Technical Report (Chang'an University VGD)](https://bbs.robomaster.com/article/9377), 2023
22. [Infantry robot technical design for RMUC 2027](https://bbs.robomaster.com/wiki/78920236/1974303), Artisans (Anhui Institute of Information Technology), 2027
23. [Qingdao University Future (Weilai) RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9568), 2023
24. [Chongqing University Qianli: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9550), 2023
25. [HERO talk on infantry shot consistency, hero chassis and dart launcher design](https://bbs.robomaster.com/wiki/697214/8826), HERO (Harbin Institute of Technology, Weihai), 2022
26. [Omni-wheel infantry mechanical design with adaptive suspension (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/564555), Mosasaurus (Northeastern University at Qinhuangdao), 2025
27. [BIT DreamChaser Mecanum Infantry with Semi-Bottom Feed (RM2024)](https://bbs.robomaster.com/article/555578), DreamChaser, 2025
28. [HERO 2026 infantry design choices: serial-leg versus parallel-leg balancing chassis](https://bbs.robomaster.com/wiki/29222608/1315531), HERO (Harbin Institute of Technology, Weihai), 2026
29. [SCNU PIONEER: Infantry Robot Technical Report (2023)](https://bbs.robomaster.com/article/9454), 2023
30. [COD 2024 season failure review and root-cause analysis](https://bbs.robomaster.com/wiki/5580477/371661), COD (University of Science and Technology Liaoning), 2025
31. [RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf), WEILAI, 2026
32. [Tongji SuperPower Bottom-Feed Infantry Design Slides (2022)](https://bbs.robomaster.com/wiki/697214/8879), 2022
33. [RMUC 2025 Central Regional Young Engineers Conference: match review and data](https://bbs.robomaster.com/article/716404), 2025
34. [Robot quality management and test process at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970105), EGA (Fudan University), 2026
35. [RM2025 compact 1980 J supercapacitor bank that fits in the armor bracket](https://bbs.robomaster.com/article/760959), ENTERPRIZE (Hong Kong University of Science and Technology), 2025

</details>

<sub>Written from 349 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
