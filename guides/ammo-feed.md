# Ammo feed and magazines

[Home](../README.md) › [Guides](README.md)

**In short:** For 17 mm balls, start with a tangential feeder: a toothed disk that pushes balls out at its edge. Cangqiong (Hefei UT) ran one with a DM4310 motor for 60,000 test rounds without a hard jam<sup>[1](https://bbs.robomaster.com/wiki/104016864/2146876)</sup>. Put the hopper on the yaw stage, the part that turns left and right with the gimbal (aiming head)<sup>[2](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup>. Aim for 20 Hz (balls per second) first, because empty feeds rose sharply at 25 Hz in one team's tests<sup>[3](https://bbs.robomaster.com/article/1937989)</sup>.

## Pick a feeder: tangential first for 17 mm

A center feeder drops balls out through the middle of the disk. The hero is the robot that fires 42 mm balls.

| Option | Choose it when | Teams report | Watch out for |
|---|---|---|---|
| 17 mm tangential | You must clear jams during a match<sup>[4](https://bbs.robomaster.com/wiki/79795306/1992454)</sup> | RCIA (Shenzhen Polytechnic), 2026: 28 Hz, no jams<sup>[5](https://bbs.robomaster.com/wiki/21484196/1186956)</sup> | Off-center weight<sup>[6](https://bbs.robomaster.com/wiki/21484196/1184476)</sup> |
| 17 mm center | Chassis space is tight<sup>[7](../translations/mechanical/feeder/qlut-adam-9-hole-center-feed-2026/qlut-adam-9-hole-center-feed-2026.pdf)</sup> | Adam (Qilu UT), 2026: claims 25 Hz, no jams<sup>[8](../translations/mechanical/sentry/qlut-adam-swerve-sentry-2026/qlut-adam-swerve-sentry-2026.pdf)</sup> | Long development: three months of separator trials<sup>[7](../translations/mechanical/feeder/qlut-adam-9-hole-center-feed-2026/qlut-adam-9-hole-center-feed-2026.pdf)</sup> |
| 42 mm tangential | Hero is low or has a rectangular chassis<sup>[9](https://bbs.robomaster.com/wiki/49406239/1942867) [10](https://bbs.robomaster.com/wiki/28708500/1263614)</sup> | About 500 yuan, versus 800 for center<sup>[10](https://bbs.robomaster.com/wiki/28708500/1263614)</sup> | Balls lock in an arch when half empty<sup>[11](https://bbs.robomaster.com/wiki/24232688/868900)</sup> |
| 42 mm center | Hopper must surround the middle<sup>[12](https://bbs.robomaster.com/article/1892264)</sup> | SuperPower (Tongji) claims 5,000 feeds, no jam<sup>[12](https://bbs.robomaster.com/article/1892264)</sup> | Disk is 230 to 289 mm wide<sup>[13](https://bbs.robomaster.com/article/1938911)</sup> |

**Motor:** Use a DM4310 for a long ball path; RCS (Xiamen) found the smaller M2006 short of torque there<sup>[14](https://bbs.robomaster.com/wiki/79252748/1977029)</sup>. An M2006 is slimmer and faster, but may stall on oversized balls<sup>[15](https://bbs.robomaster.com/wiki/79795306/1995016)</sup>.

## Put the hopper on the yaw stage

| Hopper position | Gain | Cost |
|---|---|---|
| Yaw stage | No ammo weight on pitch (up-down aim)<sup>[2](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf)</sup> | More weight to turn, but no obvious response loss reported<sup>[16](https://bbs.robomaster.com/wiki/87269098/2000256)</sup> |
| Pitch stage | Short path, few jams, low cost<sup>[17](https://bbs.robomaster.com/wiki/91166/816172)</sup> | Changing load strains the pitch motor<sup>[18](https://bbs.robomaster.com/article/9588)</sup> |
| Chassis | Over 700 balls, lightest gimbal<sup>[19](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)</sup> | Long path; spinning keeps balls out of the disk<sup>[20](https://bbs.robomaster.com/wiki/28708500/1263733)</sup> |

The path must also flex as the gimbal pitches. A gooseneck path, which slides to change length, is shorter and lighter than a side path<sup>[21](https://bbs.robomaster.com/wiki/79795306/1991696)</sup>. Its slot can wear and jam<sup>[5](https://bbs.robomaster.com/wiki/21484196/1186956)</sup>, and folding gimbals need a side path instead<sup>[22](https://bbs.robomaster.com/wiki/36418838/1670911)</sup>.

## Draw it with these numbers

- **17 mm disk:** about 12 finger positions with a DM4310<sup>[23](../translations/mechanical/feeder/hfut-sky-17mm-tangential-feeder-2026/hfut-sky-17mm-tangential-feeder-2026.pdf)</sup>.
- **17 mm pocket:** draw the ball as 17.5 mm and leave room for 1.2 balls<sup>[23](../translations/mechanical/feeder/hfut-sky-17mm-tangential-feeder-2026/hfut-sky-17mm-tangential-feeder-2026.pdf)</sup>.
- **17 mm path:** 17.5 to 18 mm clearance and at least 17 mm bend radius<sup>[3](https://bbs.robomaster.com/article/1937989)</sup>. Use over 20 mm at the pitch axis<sup>[24](https://bbs.robomaster.com/wiki/20223328/804659)</sup>.
- **42 mm path:** 44 mm wide, with bend radii down to 28 or 30 mm<sup>[25](../translations/mechanical/hero/hfut-sky-double-arc-hero-2024/hfut-sky-double-arc-hero-2024.pdf) [26](https://bbs.robomaster.com/article/767135)</sup>.
- **Hopper:** at least 500 balls, one team's figure after RMUC 2025 ended physical resupply<sup>[27](https://bbs.robomaster.com/wiki/5813406/394126)</sup>. Check the current manual.
- **Jam target:** at most 2 per 1,000 rounds, each cleared within 30 s<sup>[28](https://bbs.robomaster.com/wiki/104148053/2158238)</sup>.

## Build and test in this order

1. Print the feeder and turn it by hand. TUP (Shenyang Aerospace) uses 100 turns without a jam as its example test before cutting metal<sup>[29](https://bbs.robomaster.com/wiki/21459839/1023178)</sup>.
2. Add one path stage at a time, and recheck earlier stages<sup>[30](https://bbs.robomaster.com/article/2778)</sup>.
3. Take off the friction wheels (they launch the ball). Test several pitch angles and ball loads<sup>[31](https://bbs.robomaster.com/article/803637)</sup>.
4. Run 3 minutes per setting and grade it: no jam, cleared by reversing, or locked<sup>[32](https://bbs.robomaster.com/wiki/20735577/812635)</sup>.
5. Repeat nearly empty. With 20 balls, a Huanan Tiger (SCUT) center feeder reversed once at 15 Hz but 24 times at 25 Hz<sup>[32](https://bbs.robomaster.com/wiki/20735577/812635)</sup>.
6. Repeat with the chassis spinning<sup>[27](https://bbs.robomaster.com/wiki/5813406/394126)</sup>.
7. Add automatic reversal last. Tongji relied on it, and worn printed parts led to jams that would not reverse<sup>[33](https://bbs.robomaster.com/wiki/9302731/645460)</sup>.

## Find the cause of a jam

Power off and push the balls by hand. If they move, check code, motor connection and motor ID. If they are stiff, the cause is mechanical<sup>[3](https://bbs.robomaster.com/article/1937989)</sup>.

| Symptom | Likely cause | Fix |
|---|---|---|
| Locks at the separator (plate between ball layers) | Rigid or chamfered plate wedges into balls<sup>[34](https://bbs.robomaster.com/wiki/8552994/564555) [35](https://bbs.robomaster.com/article/715915)</sup> | Soft edge on a thin, stiff plate<sup>[36](https://bbs.robomaster.com/wiki/22992148/853009) [7](../translations/mechanical/feeder/qlut-adam-9-hole-center-feed-2026/qlut-adam-9-hole-center-feed-2026.pdf)</sup> |
| Empty feeds | Spin throws balls out<sup>[23](../translations/mechanical/feeder/hfut-sky-17mm-tangential-feeder-2026/hfut-sky-17mm-tangential-feeder-2026.pdf)</sup> | Bin wall 0.5 to 1 ball above the fingers<sup>[23](../translations/mechanical/feeder/hfut-sky-17mm-tangential-feeder-2026/hfut-sky-17mm-tangential-feeder-2026.pdf)</sup> |
| Sudden hard jam | Zip ties, bolts, glue<sup>[3](https://bbs.robomaster.com/article/1937989)</sup> | Clear debris; add openings in the feeder floor<sup>[37](https://bbs.robomaster.com/article/715920) [38](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)</sup> |
| Sticks in a bend | Large, widely spaced bearings<sup>[39](https://bbs.robomaster.com/article/9453)</sup> | 2x5x2.5 mm bearings, closer together<sup>[39](https://bbs.robomaster.com/article/9453)</sup> |
| 42 mm balls stop dropping | Balls lock in an arch<sup>[40](../translations/mechanical/hero/sdut-hero-chassis-2026/sdut-hero-chassis-2026.pdf)</sup> | Add a stirrer; improve the bin shape<sup>[40](../translations/mechanical/hero/sdut-hero-chassis-2026/sdut-hero-chassis-2026.pdf)</sup> |
| Hero double shots | Feeder position drifts<sup>[41](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf)</sup> | Dual-encoder motor or proximity switch<sup>[41](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf) [42](https://bbs.robomaster.com/article/803686)</sup> |

## Read next

- **[17 mm Tangential Feeder Wheel Design with DM4310 Motor, HFUT SKY Team (RM2026)](../translations/mechanical/feeder/hfut-sky-17mm-tangential-feeder-2026/hfut-sky-17mm-tangential-feeder-2026.pdf)** `EN`: Start here: English, step-by-step sizing of a 17 mm tangential feeder around a DM4310 motor.
- **[RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)** `EN`: English comparison of hopper positions, with causes and fixes for feed jams.
- **[27 Hz tangential ammo feeder driven by a DM-2325 motor](https://bbs.robomaster.com/article/1969507)**: Drawings for a light 17 mm tangential feeder, with endurance results and assembly pitfalls.
- **[9-Hole Center Ammo Feed Design, Qilu University of Technology Adam (RM2026)](../translations/mechanical/feeder/qlut-adam-9-hole-center-feed-2026/qlut-adam-9-hole-center-feed-2026.pdf)** `EN`: English account of center feed trade-offs and separator materials after three months of trials.
- **[Design guide for 42 mm center-feed mechanisms, with CAD (Tongji, RM2026)](https://bbs.robomaster.com/article/1892264)**: Editable CAD and a design guide for a 42 mm center feeder.
- **[Gooseneck Ammo Feed Chain Design Report, Xi'an Jiaotong University Duxing (RM2025)](https://bbs.robomaster.com/article/767135)**: Gooseneck path sketch method with adjustable parameters and 42 mm dimensions.

<details><summary>Sources (42)</summary>

1. [Tunnel-crossing infantry design for RMUC 2027 (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2146876), Cangqiong (Hefei University of Technology), 2027
2. [Yuanyin Sentry Robot Mechanical Design Report, SCUT South China Tiger (RM2026)](../translations/mechanical/sentry/scut-tiger-yuanyin-sentry-2026/scut-tiger-yuanyin-sentry-2026.pdf), SouthChinaTiger, 2026
3. [Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989), Hello World, 2026
4. [Serial-leg balancing infantry design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/1992454), VGD (Chang'an University), 2027
5. [RCIA RM2026 swerve-drive infantry design choices](https://bbs.robomaster.com/wiki/21484196/1186956), RCIA (Shenzhen Polytechnic University), 2026
6. [RCIA RM2026 sentry: omni versus swerve chassis](https://bbs.robomaster.com/wiki/21484196/1184476), RCIA (Shenzhen Polytechnic University), 2026
7. [9-Hole Center Ammo Feed Design, Qilu University of Technology Adam (RM2026)](../translations/mechanical/feeder/qlut-adam-9-hole-center-feed-2026/qlut-adam-9-hole-center-feed-2026.pdf), Adam, 2026
8. [Swerve Sentry Mechanical Design, Qilu University of Technology Adam (RM2026)](../translations/mechanical/sentry/qlut-adam-swerve-sentry-2026/qlut-adam-swerve-sentry-2026.pdf), Adam, 2026
9. [Survey of stair-climbing and wheel-legged designs for a 2026 hero](https://bbs.robomaster.com/wiki/49406239/1942867), RPS (China University of Petroleum, East China), 2026
10. [Fudan EGA close-range swerve hero design comparison, RMUC 2026](https://bbs.robomaster.com/wiki/28708500/1263614), Xingyun (Nebula) EGA (Fudan University), 2026
11. [Hero chassis comparison: four swerve modules vs two swerve plus two passive wheels](https://bbs.robomaster.com/wiki/24232688/868900), AIM (University of Nottingham Ningbo China), 2026
12. [Design guide for 42 mm center-feed mechanisms, with CAD (Tongji, RM2026)](https://bbs.robomaster.com/article/1892264), SuperPower (Tongji University), 2026
13. [Offset center-feed module for 42 mm projectiles, V3.5](https://bbs.robomaster.com/article/1938911), Astra (Beijing Information Science and Technology University), 2026
14. [RCS 2027 infantry design: comparing ways to fit through the tunnel](https://bbs.robomaster.com/wiki/79252748/1977029), RCS (Xiamen University), 2027
15. [Shape-changing sentry design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/1995016), VGD (Chang'an University), 2027
16. [Omni-wheel infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/2000256), COD (University of Science and Technology Liaoning), 2027
17. [Robot mechanical design process, from requirements to iteration (RM Award 2025)](https://bbs.robomaster.com/wiki/91166/816172), South China Tiger (South China University of Technology), 2025
18. [Beijing Jiaotong University BNGU: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9588), 2023
19. [RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf), WEILAI, 2026
20. [Fudan EGA wheel-legged infantry design comparison, RMUC 2026](https://bbs.robomaster.com/wiki/28708500/1263733), Xingyun (Nebula) EGA (Fudan University), 2026
21. [Heavy robot design for RMUC 2027 (merged hero and engineer)](https://bbs.robomaster.com/wiki/79795306/1991696), VGD (Chang'an University), 2027
22. [Storm RM2026 sentry: design trade-offs for a tunnel-capable folding robot](https://bbs.robomaster.com/wiki/36418838/1670911), Storm (University of Emergency Management), 2026
23. [17 mm Tangential Feeder Wheel Design with DM4310 Motor, HFUT SKY Team (RM2026)](../translations/mechanical/feeder/hfut-sky-17mm-tangential-feeder-2026/hfut-sky-17mm-tangential-feeder-2026.pdf), SKY Team, 2026
24. [RPS survey of step-climbing robot designs](https://bbs.robomaster.com/wiki/20223328/804659), RPS (China University of Petroleum, East China), 2025
25. [RM2024 Double Arc-Wheel Close-Combat Hero Mechanical Design (Hefei Univ. of Technology, SKY)](../translations/mechanical/hero/hfut-sky-double-arc-hero-2024/hfut-sky-double-arc-hero-2024.pdf), SKY Team, 2026
26. [Gooseneck Ammo Feed Chain Design Report, Xi'an Jiaotong University Duxing (RM2025)](https://bbs.robomaster.com/article/767135), 2025
27. [Compact swerve infantry for the 2025 tunnel: size, ammo capacity and power limiting](https://bbs.robomaster.com/wiki/5813406/394126), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
28. [RM2027 sentry plan: swerve chassis, dual-yaw gimbal, stance switching](https://bbs.robomaster.com/wiki/104148053/2158238), Beijilong joint team (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
29. [TUP failure review of the 2025 season: problems, root causes and fixes](https://bbs.robomaster.com/wiki/21459839/1023178), TUP (Shenyang Aerospace University), 2026
30. [Anti-jam ammo feed, crank-rocker magazine lid and controller board from XJTU](https://bbs.robomaster.com/article/2778), Xi'an Jiaotong University, 2016
31. [South China Univ. of Technology: Ciqian Sentry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803637), 2025
32. [Test records: sentry ammo path jamming and drone thrust loss](https://bbs.robomaster.com/wiki/20735577/812635), South China Tiger (South China University of Technology), 2025
33. [17 mm feeder wheel design with a Ruby script for the drum curve](https://bbs.robomaster.com/wiki/9302731/645460), SuperPower (Tongji University), 2025
34. [Omni-wheel infantry mechanical design with adaptive suspension (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/564555), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
35. [RM2025 17 mm center-feed wheel (Type B) with design analysis](https://bbs.robomaster.com/article/715915), Helios (Southwest Jiaotong University), 2025
36. [17 mm center-feed wheel design, compared with three earlier designs](https://bbs.robomaster.com/wiki/22992148/853009), Horizon (North China University of Science and Technology), 2026
37. [Shenyang Ligong University Ambition Omni-Wheel Mid-Feed Infantry Design (RM2025)](https://bbs.robomaster.com/article/715920), Ambition, 2025
38. [HKUST ENTERPRIZE Serial-Leg Wheel-Legged Infantry Design (RM2026)](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf), ENTERPRIZE, 2026
39. [Sentry Technical Report, South China Agricultural University Taurus (RM2023)](https://bbs.robomaster.com/article/9453), 2023
40. [Shandong University of Technology QiQi Hero Robot Chassis Design (RM2026)](../translations/mechanical/hero/sdut-hero-chassis-2026/sdut-hero-chassis-2026.pdf), qiqi, 2026
41. [Xi'an UST QinFeng Three-Friction-Wheel Hero Robot Mechanical Design for RMUL (RM2026)](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf), QinFeng, 2026
42. [SCUT South China Tiger Hero Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803686), 2025

</details>

<sub>Written from 914 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
