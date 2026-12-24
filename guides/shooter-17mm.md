# 17 mm shooter

[Home](../README.md) › [Guides](README.md)

**In short:** A 17 mm shooter squeezes each ball between spinning, rubber-coated friction wheels. Start with the common proven build: two 60 mm wheels with centers 73 mm apart, on DJI M3508 motors with the gearboxes removed<sup>[1](https://bbs.robomaster.com/article/760698) [2](../translations/mechanical/infantry/hfut-sky-team-infantry-report-2022/hfut-sky-team-infantry-report-2022.pdf) [3](https://bbs.robomaster.com/wiki/4571/9449)</sup>. Add a stop that centers every ball before the wheels grip it, and keep the ball off the barrel wall afterward<sup>[4](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf) [5](https://bbs.robomaster.com/article/1937989)</sup>. Then tune wheel gap and coating hardness together, because the best gap changes with hardness<sup>[6](https://bbs.robomaster.com/wiki/36827278/1647279)</sup>.

## Start with these numbers

- **Wheel gap:** about 13 mm, which is what 60 mm wheels at 73 mm centers leave<sup>[3](https://bbs.robomaster.com/wiki/4571/9449)</sup>. That squeezes a 16.8 mm ball<sup>[5](https://bbs.robomaster.com/article/1937989)</sup> by about 3.8 mm in total.
- **Coating hardness (higher number is harder):** HERO (HIT Weihai) chose 60A at a 12.8 mm gap for its 2026 sentry<sup>[6](https://bbs.robomaster.com/wiki/36827278/1647279)</sup>. Its first sweep favored 13.3 mm for 55A and 13.6 mm for 50A<sup>[6](https://bbs.robomaster.com/wiki/36827278/1647279)</sup>.
- **Barrel bore:** 17.5 mm where balls wait, 19 mm after the stop<sup>[5](https://bbs.robomaster.com/article/1937989) [7](https://bbs.robomaster.com/article/9414)</sup>. A shooter [without a barrel](troubleshooting/shooter-feeder.md#spread) is often more accurate.
- **2027 speed limit:** 25 m/s at RMUC, RMUL and ARC ([table](arc-dji-limits.md)). For the RMUC check of the UV light that makes balls glow, the shooter must fire at least 10 shots per second at more than 20 m/s<sup>[8](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. RMUL does not need the light, but [ARC does](arc-open-designs.md).
- **Target:** for 2027, HERO aims for 22.5±0.5 m/s and 80% of 30 burst shots within 50 mm at 5 m<sup>[9](https://bbs.robomaster.com/wiki/86243714/1988277)</sup>.
- **Real result:** in 2026, Hello World (Zhejiang University) used softer 45A wheels at 73.2 mm centers and measured a spread of 80 x 66 mm at 5 m and 114 x 94 mm at 8 m. A small armor plate, the hit sensor you aim at, is 140 x 125 mm<sup>[5](https://bbs.robomaster.com/article/1937989)</sup>.

## Change the wheels only for a reason

| Option | Choose it when | Teams report | Watch out for |
|---|---|---|---|
| Two flat wheels, M3508 | First shooter | Stable, quick to tune<sup>[10](../translations/mechanical/drone/sztu-hanjiang-drone-2026/sztu-hanjiang-drone-2026.pdf)</sup> | 315 g with controllers; wheels do not center the ball<sup>[11](https://bbs.robomaster.com/wiki/87269098/2000256) [12](https://bbs.robomaster.com/wiki/28708500/1263733)</sup> |
| Two curved (grooved) wheels | You have time to test | Ball speed within 0.5 m/s; flat wheels missed that team's speed target<sup>[13](https://bbs.robomaster.com/wiki/21518048/868921)</sup> | Custom coating cost; more wear<sup>[14](https://bbs.robomaster.com/wiki/79795306/1979837) [12](https://bbs.robomaster.com/wiki/28708500/1263733)</sup> |
| Three wheels, small M2006 motors | Weight or width is critical | 163.5 g with controllers<sup>[11](https://bbs.robomaster.com/wiki/87269098/2000256)</sup> | About 1.5 times the cost; harder to maintain<sup>[15](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> |
| Snail motors (no speed feedback) | Avoid | Marked slowdown after the first shot<sup>[16](https://bbs.robomaster.com/article/9230)</sup> | Too weak to clear jams<sup>[17](https://bbs.robomaster.com/article/9588)</sup> |

HERO and Combat chose three wheels for 2027<sup>[9](https://bbs.robomaster.com/wiki/86243714/1988277) [18](https://bbs.robomaster.com/wiki/103325896/2017409)</sup>. One 3D-printed 2026 prototype only matched its team's older two-wheel shooter<sup>[19](https://bbs.robomaster.com/wiki/28979283/1297452)</sup>.

## Center every ball before it fires

The ball stop holds one ball ready in front of the wheels. Pick one of the first two designs.

- **Two U-groove bearings:** WEILAI (Qingdao University) put ten shots in a circle of about 4.8 cm at about 5.2 m in 2026<sup>[20](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)</sup>.
- **V-groove plus one sprung pin:** ENTERPRIZE (HKUST) hit very effectively at 6 m in 2026, with worse but acceptable spread at 8 m<sup>[4](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)</sup>.
- **Position:** put bearings above and below the ball. Front and rear bearings gave one 2022 shooter much wider spread<sup>[21](https://bbs.robomaster.com/article/9117)</sup>.
- **Use a soft (sprung) stop:** Huanan Tiger (SCUT) got worse spread with hard stops<sup>[22](https://bbs.robomaster.com/article/803656)</sup>.
- **Check the springs:** on one 2022 shooter, spread worsened after 200 continuous shots as bearing springs tired<sup>[21](https://bbs.robomaster.com/article/9117)</sup>.

## Test in this order

1. Break in new wheels with a few thousand shots, and keep alcohol off them<sup>[5](https://bbs.robomaster.com/article/1937989)</sup>.
2. Get a steady ball speed before you judge spread. If it will not settle, lower the fire rate<sup>[5](https://bbs.robomaster.com/article/1937989)</sup>.
3. Fix the shooter to a weighted stand. Fire at white paper over carbon paper<sup>[23](https://bbs.robomaster.com/article/8741) [5](https://bbs.robomaster.com/article/1937989)</sup>.
4. Start at 3 m, then 5 m and 8 m. If close results are poor, fix them before going farther<sup>[5](https://bbs.robomaster.com/article/1937989)</sup>.
5. Change one thing at a time, and log distance, ball speed and fire rate<sup>[24](https://bbs.robomaster.com/wiki/697214/5998) [5](https://bbs.robomaster.com/article/1937989)</sup>.
6. Sweep the gap in 0.3 mm steps, then 0.1 mm, as HERO did<sup>[6](https://bbs.robomaster.com/wiki/36827278/1647279)</sup>.
7. Repeat with longer bursts and other ball batches. HERO rejected 50A because it softened with heat<sup>[6](https://bbs.robomaster.com/wiki/36827278/1647279)</sup>.

## Read the target, then fix the cause

The speed module is the referee sensor at the muzzle.

| What you see | Likely cause | Fix |
|---|---|---|
| Vertical scatter | Ball speed varies<sup>[5](https://bbs.robomaster.com/article/1937989)</sup> | Use wheels with more inertia; aim for under 200 rpm drop per shot<sup>[25](https://bbs.robomaster.com/article/9422)</sup> |
| Sideways scatter | Yaw axis shakes, or wheels differ in speed or wear<sup>[5](https://bbs.robomaster.com/article/1937989)</sup> | Clamp the shooter to a stand. If the scatter disappears, fix the yaw axis. If it stays, measure wheel speed with a tachometer and use same-batch motors and wheels<sup>[5](https://bbs.robomaster.com/article/1937989) [26](https://bbs.robomaster.com/article/9136) [27](../translations/mechanical/sentry/ustl-cod-swerve-sentry-2026/ustl-cod-swerve-sentry-2026.pdf)</sup> |
| Two separate groups | Ball touches barrel or speed module<sup>[5](https://bbs.robomaster.com/article/1937989)</sup> | Realign; replace a bent barrel tip<sup>[5](https://bbs.robomaster.com/article/1937989)</sup> |
| Spread suddenly far wider | Dirty speed module or peeling wheels<sup>[28](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf) [29](https://bbs.robomaster.com/article/9461)</sup> | Replace the module; sand or change wheels<sup>[28](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf) [29](https://bbs.robomaster.com/article/9461)</sup> |
| Speed readings jump, shooter steady | Dusty or loose speed module<sup>[30](https://bbs.robomaster.com/wiki/20204847/804681)</sup> | Clean and tighten it<sup>[30](https://bbs.robomaster.com/wiki/20204847/804681)</sup> |
| Speed drifts with heat | Ultraviolet lamps that make balls glow warm the wheels<sup>[31](https://bbs.robomaster.com/wiki/697214/8880)</sup> | Mount them as far away as the rules allow<sup>[31](https://bbs.robomaster.com/wiki/697214/8880) [8](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |

## Read next

- **[Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989)**: Full 2026 infantry shooter in Chinese: barrel dimensions, spread at four distances, test method and fault diagnosis.
- **[HKUST ENTERPRIZE Serial-Leg Wheel-Legged Infantry Design (RM2026)](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)** `EN`: English HKUST 2026 design with concave wheels, V-groove and sprung pin centering, and clear shooter targets.
- **[HIT Weihai 2026 sentry: friction wheel gap and hardness test data](https://bbs.robomaster.com/wiki/36827278/1647279)**: Friction wheel gap and hardness sweep with data tables you can copy as a test plan.
- **[RM2026 Swerve Sentry/Infantry Mechanical Design (Univ. of Science and Technology Liaoning, COD)](../translations/mechanical/sentry/ustl-cod-swerve-sentry-2026/ustl-cod-swerve-sentry-2026.pdf)** `EN`: English 2026 design with a step-by-step friction wheel fitting order and wheel matching advice.
- **[RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)** `EN`: English 2026 infantry report with a two-bearing ball stop and a measured ten-shot spread.
- **[RMUC 2026 Qiongsun Drone Technical Design V1.1 (Zhongkai University, QiDian)](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf)** `EN`: English 2026 drone report showing sprung centering and how a dirty speed module ruined spread.

<details><summary>Sources (31)</summary>

1. [Dongguan University of Technology ACE: RM2025 sentry robot technical document](https://bbs.robomaster.com/article/760698), 2025
2. [Infantry Robot Technical Report, Hefei University of Technology SKY Team (2022 Season)](../translations/mechanical/infantry/hfut-sky-team-infantry-report-2022/hfut-sky-team-infantry-report-2022.pdf), SKY Team, 2025
3. [GDUT DynamicX: Infantry Robot Technical Report with Bottom-Feed Design (RM2022)](https://bbs.robomaster.com/wiki/4571/9449), 2023
4. [HKUST ENTERPRIZE Serial-Leg Wheel-Legged Infantry Design (RM2026)](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf), ENTERPRIZE, 2026
5. [Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989), Hello World, 2026
6. [HIT Weihai 2026 sentry: friction wheel gap and hardness test data](https://bbs.robomaster.com/wiki/36827278/1647279), HERO (Harbin Institute of Technology, Weihai), 2026
7. [RM2023 Technical Report, Taiyuan University of Science and Technology NewMaker](https://bbs.robomaster.com/article/9414), 2023
8. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
9. [HERO 2027 infantry technical design and parts selection](https://bbs.robomaster.com/wiki/86243714/1988277), HERO (Harbin Institute of Technology, Weihai), 2027
10. [RMUC 2026 Drone Mechanical Report (Shenzhen Technology University, HanJiang)](../translations/mechanical/drone/sztu-hanjiang-drone-2026/sztu-hanjiang-drone-2026.pdf), HanJiang, 2026
11. [Omni-wheel infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/2000256), COD (University of Science and Technology Liaoning), 2027
12. [Fudan EGA wheel-legged infantry design comparison, RMUC 2026](https://bbs.robomaster.com/wiki/28708500/1263733), EGA (Fudan University), 2026
13. [Shared 17 mm shooter module for several robots](https://bbs.robomaster.com/wiki/21518048/868921), MSE STAR (Wenhua College), 2026
14. [Folding tunnel infantry design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/1979837), VGD (Chang'an University), 2027
15. [Sentry design options for 2027: swerve, half-swerve or omni](https://bbs.robomaster.com/wiki/87269098/1995948), COD (University of Science and Technology Liaoning), 2027
16. [Nanchang University Passion 2023 RMUC season plan](https://bbs.robomaster.com/article/9230), 2022
17. [Beijing Jiaotong University BNGU: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9588), 2023
18. [RMUC 2027 sentry and infantry design with two steered wheels and a folding gimbal](https://bbs.robomaster.com/wiki/103325896/2017409), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2027
19. [TARS Go 2026 drone design options: compact X8 without folding arms](https://bbs.robomaster.com/wiki/28979283/1297452), TARS Go (Jilin University), 2026
20. [RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf), WEILAI, 2026
21. [South China Agricultural University Taurus: RM2022 technical report (infantry)](https://bbs.robomaster.com/article/9117), 2022
22. [SCUT SouthChinaTiger Wheel-Legged Infantry Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803656), 2025
23. [HIT Weihai HERO: Infantry Racing and Smart Shooting Season Plan (RMUT 2022)](https://bbs.robomaster.com/article/8741), 2021
24. [Roundtable 13: how barrels and speed-measuring modules affect accuracy](https://bbs.robomaster.com/wiki/697214/5998), 2019
25. [China University of Petroleum (East China) RPS RM2023 Infantry Technical Report](https://bbs.robomaster.com/article/9422), 2023
26. [Huazhong University of Science and Technology Wolf Fang: RM2022 technical report](https://bbs.robomaster.com/article/9136), 2022
27. [RM2026 Swerve Sentry/Infantry Mechanical Design (Univ. of Science and Technology Liaoning, COD)](../translations/mechanical/sentry/ustl-cod-swerve-sentry-2026/ustl-cod-swerve-sentry-2026.pdf), COD, 2026
28. [RMUC 2026 Qiongsun Drone Technical Design V1.1 (Zhongkai University, QiDian)](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf), QiDian, 2026
29. [Harbin Institute of Technology I Hiter RMUC 2023 Sentry Technical Report](https://bbs.robomaster.com/article/9461), 2023
30. [RoboMaster Referee System FAQ V2.4 (2026-01-30)](https://bbs.robomaster.com/wiki/20204847/804681), 2025
31. [Southeast University 3SE Sentry Mechanical Technical Report (RM2021)](https://bbs.robomaster.com/wiki/697214/8880), 2022

</details>

<sub>Written from 580 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
