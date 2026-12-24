# Gimbal mechanics

[Home](../README.md) › [Guides](README.md)

**In short:** Several 2025 and 2026 robots turn the gimbal (the aiming head) left and right with a DM4310, a geared Damiao motor, through a timing belt<sup>[1](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf) [2](https://bbs.robomaster.com/article/764738) [3](https://bbs.robomaster.com/wiki/26543070/1130797)</sup>. For a first 17 mm robot, start there: a 1:1 yaw belt with a tensioner, a yaw bearing that carries the head, and a DM4310 directly on pitch (up and down). For a hero (42 mm robot) that shoots far, choose a pitch drive without gear play<sup>[4](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf) [5](../translations/mechanical/shooter/tianjin-hero-two-stage-shooter-2025/tianjin-hero-two-stage-shooter-2025.pdf)</sup>.

## Pick one yaw drive and one pitch drive

| Option | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Yaw: DM4310 + belt | Heavy head, or wires run through the center | About 850 yuan<sup>[6](https://bbs.robomaster.com/wiki/26543070/1132686)</sup> | Skips teeth without a tensioner<sup>[3](https://bbs.robomaster.com/wiki/26543070/1130797)</sup> |
| Yaw: direct GM6020 (gearless DJI motor) | Light head, modest turn speed | About 1200 yuan<sup>[6](https://bbs.robomaster.com/wiki/26543070/1132686)</sup>; calculated 180° in 0.6 s<sup>[7](https://bbs.robomaster.com/wiki/103904966/2129184)</sup> | Tilt and shock loads<sup>[6](https://bbs.robomaster.com/wiki/26543070/1132686)</sup> |
| Pitch: direct DM4310 | 17 mm robot, few parts | About 500 yuan; linkage 700<sup>[8](https://bbs.robomaster.com/wiki/21484196/1184476)</sup> | Exposed motor is easily damaged<sup>[8](https://bbs.robomaster.com/wiki/21484196/1184476)</sup> |
| Pitch: direct GM6020 + spring | Long shots<sup>[4](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)</sup> | 1.7 kg head, no spring: overheats within 2 min<sup>[9](https://bbs.robomaster.com/wiki/4571/8561)</sup> | Spring friction<sup>[10](https://bbs.robomaster.com/wiki/4571/9449)</sup> |
| Pitch: parallelogram linkage | Motor must sit low | Helped cut inertia nearly 73%<sup>[11](https://bbs.robomaster.com/wiki/20223328/804663)</sup> | Stacked-plate links loosen; machine them<sup>[12](https://bbs.robomaster.com/article/803686)</sup> |

**If yaw is slow,** check motor torque. On RPS's 2026 hero, replacing a GM6020 with a DM4310 cut a 90° step from over 500 ms to within 200 ms<sup>[13](https://bbs.robomaster.com/wiki/49406239/1942856)</sup>.

**If long shots drift,** suspect gear play (backlash). Tianjin University's 2025 hero sometimes shifted pitch after a shot, and zero-backlash drives ended it<sup>[5](../translations/mechanical/shooter/tianjin-hero-two-stage-shooter-2025/tianjin-hero-two-stage-shooter-2025.pdf)</sup>.

## Design in this order

1. **Agree on parts.** Settle the mini PC, camera and largest lens with the vision group before drawing<sup>[14](https://github.com/hhhhhhhmer/sp_vision_25_rbclone)</sup>.
2. **Line up the axes.** Make yaw and pitch intersect<sup>[15](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf)</sup>. Run the barrel line through the pitch axis, or the head can kick up when firing<sup>[16](https://bbs.robomaster.com/article/9155)</sup>.
3. **Choose the ammo path.** Side feed gives wide pitch range<sup>[17](../translations/mechanical/sentry/hfut-xuancheng-wdr-sentry-2026/hfut-xuancheng-wdr-sentry-2026.pdf)</sup> but slower yaw<sup>[18](https://bbs.robomaster.com/wiki/8552994/564559)</sup>. A gooseneck feed, from below, keeps the head light but jams more easily<sup>[19](https://bbs.robomaster.com/article/803691)</sup>.
4. **Support the head.** Let the yaw bearing take weight and landing shocks, not the motor<sup>[20](https://bbs.robomaster.com/article/555578)</sup>. A crossed roller bearing can do this alone on a stiff, flat mount<sup>[21](https://bbs.robomaster.com/article/1983525)</sup>; a 61816 ball bearing costs about 20 yuan instead of 600 but needs a tight clamp<sup>[22](https://bbs.robomaster.com/article/9246)</sup>.
5. **Set up the belt.** Use 1:1; a 1:2 drive left one sentry with two possible yaw angles after revival<sup>[23](https://bbs.robomaster.com/article/9555)</sup>. For tension, press a bearing on the belt's outside<sup>[3](https://bbs.robomaster.com/wiki/26543070/1130797)</sup> or [adapt, not copy](arc-open-designs.md), HKUST's screw-driven wedges<sup>[24](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)</sup>.
6. **Route the wires.** For a GM6020, look for a slip ring (a rotating wire joint) with a 15.5 mm outer diameter, often 24 wires at 2 A each. Check the size first: one team's 24-wire ring did not fit<sup>[3](https://bbs.robomaster.com/wiki/26543070/1130797)</sup>. Never use it as the bearing. Mounting, plugs and wire plans are in [gimbal problems](troubleshooting/gimbal-mechanical.md#slip-rings) and [wiring](wiring-reliability.md). Leave about 20 mm for its wires to bend<sup>[1](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup> and 40 mm behind the camera<sup>[15](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf)</sup>.
7. **Set pitch range.** Work out the angles your targets need, then add 5° at each end; SCUT's 2026 sentry got 36° up and 20° down<sup>[1](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup>.

## Balance pitch if the motor runs hot

Use a zero-free-length spring, a setup whose pull grows with the full distance between its anchors.

- **Size it:** k = m × g × L / (h1 × h2). L runs from pivot to center of mass; h1 and h2 run from pivot to each anchor<sup>[9](https://bbs.robomaster.com/wiki/4571/8561)</sup>.
- **Keep it soft:** stay below 1 N/mm<sup>[20](https://bbs.robomaster.com/article/555578)</sup>.
- **Tune it:** make one anchor adjustable. If the head sags at every angle, move the anchor outward; if it rises, move it inward<sup>[20](https://bbs.robomaster.com/article/555578)</sup>.

## Find and fix common failures

- **Play:** tighten all bolts, then nudge each axis. Any roll means loose bearings<sup>[25](https://bbs.robomaster.com/article/1937989)</sup>.
- **Loose yaw bearing:** leave a gap between the clamp parts so the bearing takes all the force<sup>[25](https://bbs.robomaster.com/article/1937989)</sup>.
- **Wobble:** replace 3 mm fiberglass at the yaw motor with 4 mm carbon<sup>[26](https://bbs.robomaster.com/article/760698)</sup>.
- **Stripped GM6020 threads:** engage M3 screws 4 mm and tighten to 0.3 to 0.5 N·m<sup>[27](https://bbs.robomaster.com/article/6157)</sup>.
- **Stripped aluminum threads:** fit a steel insert<sup>[24](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)</sup>.
- **Broken pitch stops:** use soft TPU blocks, not rigid stops<sup>[28](https://bbs.robomaster.com/wiki/49406239/1942864)</sup>.
- **Camera shift:** fix it rigidly, not only by its top threads<sup>[15](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf)</sup>.

## Avoid a folding head for the tunnel if you can

The 2026 tunnel is 250 mm high<sup>[29](https://bbs.robomaster.com/wiki/21498773/823534)</sup>; check the current manual. WEILAI (Qingdao University) puts a folding head at about 5000 yuan and 2 to 3 s per pass, against 4000 yuan and no delay for a fixed one<sup>[30](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)</sup>. If you must fold, use a linkage that locks upright without motor torque<sup>[31](https://bbs.robomaster.com/article/1970152)</sup>, and recheck auto-aim after unfolding<sup>[32](https://bbs.robomaster.com/wiki/104148053/2155905)</sup>.

## Read next

- **[Yuanyin Sentry Robot Mechanical Design Report, SCUT SouthChinaTiger (RM2026)](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)** `EN`: English sentry report: why the yaw motor sits beside the axis, and how pitch range follows from geometry.
- **[HKUST ENTERPRIZE Serial-Leg Wheel-Legged Infantry Design (RM2026)](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)** `EN`: English infantry report: belt tensioning wedges, thread failures and the fixes that worked.
- **[RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)** `EN`: English infantry report comparing folding and fixed heads for the tunnel, with costs.
- **[Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989)**: Chinese gooseneck gimbal report: measured weight, bearing clamping, play checks and real failures.
- **[BIT DreamChaser Mecanum Infantry with Semi-Bottom Feed (RM2024)](https://bbs.robomaster.com/article/555578)**: Chinese report: yaw bearing choices, and how to size and tune a pitch balance spring.
- **[GM6020 stripped rotor threads: causes, screw limits and mounting fixes](https://bbs.robomaster.com/article/6157)**: Chinese post on GM6020 rotor threads: screw length, torque and safer mounting.

<details><summary>Sources (32)</summary>

1. [Yuanyin Sentry Robot Mechanical Design Report, SCUT SouthChinaTiger (RM2026)](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf), SouthChinaTiger, 2026
2. [HKUST ENTERPRIZE Serial-Leg Balance Infantry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/764738), 2025
3. [RM2026 sentry design options and chassis comparison](https://bbs.robomaster.com/wiki/26543070/1130797), Zhuxi (Xiangtan University), 2026
4. [Pneumatic Step-Climbing Lob-Shot Hero, Guangzhou City Univ. of Tech. Wild Wolf (RM2026)](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf), wild wolf, 2026
5. [RM2025 Hero Two-Stage Friction Wheel Shooter Design Notes (Tianjin University, Peiyang Robot)](../translations/mechanical/shooter/tianjin-hero-two-stage-shooter-2025/tianjin-hero-two-stage-shooter-2025.pdf), Peiyang Robot, 2026
6. [RM2026 infantry chassis options: mecanum, omni with struts, wheel-legged, tracked](https://bbs.robomaster.com/wiki/26543070/1132686), Zhuxi (Xiangtan University), 2026
7. [Technical design plan for an RMUL 2027 1v1 infantry robot](https://bbs.robomaster.com/wiki/103904966/2129184), OVo (Lanzhou University of Technology), 2027
8. [RCIA RM2026 sentry: omni versus swerve chassis](https://bbs.robomaster.com/wiki/21484196/1184476), RCIA (Shenzhen Polytechnic University), 2026
9. [Gimbal Pitch Gravity Compensation with Zero-Free-Length Springs, GDUT DynamicX (RM2021)](https://bbs.robomaster.com/wiki/4571/8561), 2021
10. [GDUT DynamicX: Infantry Robot Technical Report with Bottom-Feed Design (RM2022)](https://bbs.robomaster.com/wiki/4571/9449), 2023
11. [RPS serial-leg mechanical design with chain drive](https://bbs.robomaster.com/wiki/20223328/804663), RoboPioneers (China University of Petroleum, East China), 2025
12. [SCUT SouthChinaTiger Hero Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803686), 2025
13. [Wheel-legged hero problems and fixes: yaw response, gas springs, liftoff](https://bbs.robomaster.com/wiki/49406239/1942856), RoboPioneers (China University of Petroleum, East China), 2026
14. [Modified Tongji sp_vision_25 auto-aim with a step-by-step deployment guide](https://github.com/hhhhhhhmer/sp_vision_25_rbclone), 2026
15. [Zhongkai University QiDian Auto-Aim Guide for Mechanical, Electrical and Operators (RM2026)](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf), QiDian, 2026
16. [RMUC 2022 Full Technical Report, Nanjing Univ. of Aeronautics and Astronautics](https://bbs.robomaster.com/article/9155), 2022
17. [RM2026 Sentry Robot Mechanical Report (Hefei University of Technology Xuancheng, WDR)](../translations/mechanical/sentry/hfut-xuancheng-wdr-sentry-2026/hfut-xuancheng-wdr-sentry-2026.pdf), Wandering, 2026
18. [Comparison of open-source infantry suspensions and ammo feeds (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/564559), Mosasaurus (Northeastern University at Qinhuangdao), 2025
19. [SJTU Jiaolong: Serial-Leg Balancing Infantry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803691), 2025
20. [BIT DreamChaser Mecanum Infantry with Semi-Bottom Feed (RM2024)](https://bbs.robomaster.com/article/555578), DreamChaser, 2025
21. [Bearings and shaft systems: guide for new mechanical members](https://bbs.robomaster.com/article/1983525), AIM (University of Nottingham Ningbo China), 2026
22. [Northeastern University TDT Balancing Infantry Challenge Report (RM2022)](https://bbs.robomaster.com/article/9246), 2023
23. [Tongji University SuperPower: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9555), 2023
24. [HKUST ENTERPRIZE Serial-Leg Wheel-Legged Infantry Design (RM2026)](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf), ENTERPRIZE, 2026
25. [Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989), Hello World, 2026
26. [Dongguan University of Technology ACE: RM2025 sentry robot technical document](https://bbs.robomaster.com/article/760698), 2025
27. [GM6020 stripped rotor threads: causes, screw limits and mounting fixes](https://bbs.robomaster.com/article/6157), 2019
28. [RM2026 hero mechanical design: serial-leg hip joint and tube-carbon frame](https://bbs.robomaster.com/wiki/49406239/1942864), RoboPioneers (China University of Petroleum, East China), 2026
29. [Infantry design trade study: swerve, wheel-legged or omni with step lift](https://bbs.robomaster.com/wiki/21498773/823534), TRoMaC (Taiyuan University of Technology), 2026
30. [RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf), WEILAI, 2026
31. [SCAU Taurus Tunnel-Crossing Infantry Development Report (RM2026)](https://bbs.robomaster.com/article/1970152), Taurus, 2026
32. [RM2027 tunnel infantry plan: omni-wheel chassis with folding double-pitch gimbal](https://bbs.robomaster.com/wiki/104148053/2155905), Polar Dragon (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027

</details>

<sub>Written from 618 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
