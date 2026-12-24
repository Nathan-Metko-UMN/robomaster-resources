# Hero robot and 42 mm shooter

[Home](../README.md) › [Guides](README.md)

**In short:** For 2027, build one stage of three friction wheels (spinning rubber-coated wheels that throw the ball), set 120° apart. Several teams plan this layout because it is light and centers the ball<sup>[1](https://bbs.robomaster.com/wiki/79795306/1991696) [2](https://bbs.robomaster.com/wiki/93338328/2184779)</sup>. Strong 2025-2026 results past 20 m came from six wheels<sup>[3](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf) [4](https://bbs.robomaster.com/article/716301)</sup>, but IRobot found its six-wheel design too big and heavy for 2027<sup>[5](https://bbs.robomaster.com/wiki/103309542/2018377)</sup>. Get tight groups at 5 m and 8 m before you try long shots.

## Choose three wheels unless you have a clear reason not to

"Lobs" are long, high-arc shots. "Small armor" is the smaller sensor plate that detects hits.

| Option | Choose it for | Reported results | Watch out for |
|---|---|---|---|
| Three wheels | First build | 8 m lab spread of about one ball, QinFeng (Xi'an UST) 2026<sup>[6](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf)</sup> | Misalignment wears wheels unevenly<sup>[1](https://bbs.robomaster.com/wiki/79795306/1991696)</sup> |
| Two wheels | Close combat; calculated 53% lighter than four<sup>[7](https://bbs.robomaster.com/wiki/28979283/1297432)</sup> | ±0.15 m/s with rough tuning, RoboPioneers (China University of Petroleum, East China) 2026<sup>[8](https://bbs.robomaster.com/wiki/49406239/1942864)</sup> | More spread expected<sup>[7](https://bbs.robomaster.com/wiki/28979283/1297432)</sup> |
| Four wheels, two stages | Steadier speed<sup>[2](https://bbs.robomaster.com/wiki/93338328/2184779)</sup> | About 50% lob hits, 64% at regional, RPS 2025<sup>[9](https://bbs.robomaster.com/wiki/49406239/1942867)</sup> | Heavy and long for 2027<sup>[2](https://bbs.robomaster.com/wiki/93338328/2184779)</sup> |
| Six wheels, two stages | Lobs past 20 m | At least 90% on small armor at 22 m, Wild Wolf (Guangzhou City UT) 2026<sup>[3](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)</sup> | DreamChaser (Beijing IT) got 10% at 21 m: wheel wobble, shifting motors<sup>[10](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup> |
| Pneumatic (air) | Not a first build | Taurus (South China Agricultural) dropped it: slow fire, heavy parts<sup>[11](https://bbs.robomaster.com/article/1969879)</sup> | Pressure changes can lower speed<sup>[2](https://bbs.robomaster.com/wiki/93338328/2184779)</sup> |
| Rubber band or catapult | Not a first build | 70 of 80 test hits at 21 m, Shenzhen University 2022<sup>[12](https://bbs.robomaster.com/article/9242)</sup> | 31 kg robot<sup>[12](https://bbs.robomaster.com/article/9242)</sup>; another team's catapult often failed<sup>[13](https://bbs.robomaster.com/article/812995)</sup> |

Accuracy drops fast with distance: one 2025 hero fell from 80% hits at 7 m to 20% at 20 m<sup>[14](https://bbs.robomaster.com/wiki/5813406/450795)</sup>.

## Design inside the 2027 limits

At DJI's 2027 events the launcher is a removable module on the Heavy Engineer, also called the heavy robot. ARC still has a hero with an attached 42 mm launcher ([limits](arc-dji-limits.md)). Check the current manual before cutting parts.

- **Size:** at most 6 kg with referee parts, stowed within 400 x 400 x 400 mm<sup>[15](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Mounting:** in RMUL (league), the robot must fit the module without human help<sup>[16](https://bbs.robomaster.com/wiki/20204847/1970940)</sup>. Its stats improve only after one recognized 42 mm shot<sup>[17](https://bbs.robomaster.com/wiki/20204847/1969150)</sup>.
- **Firing:** RMUC (championship) allows 16.5 m/s and 300 heat. Each shot adds 100; cooling removes 100 per second<sup>[18](https://bbs.robomaster.com/wiki/79756928/2000060)</sup>.
- **Connector:** losing 5% or more of data packets blocks 42 mm damage<sup>[17](https://bbs.robomaster.com/wiki/20204847/1969150) [19](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Balls:** 41 g in RMUL, 44.5 g in RMUC, so tune with the right ones<sup>[17](https://bbs.robomaster.com/wiki/20204847/1969150) [19](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Feeder:** on the module, it adds weight but avoids jams at the joint<sup>[20](https://bbs.robomaster.com/wiki/87269098/1995983)</sup>. On the robot, docking is simpler but balls must be preloaded<sup>[21](https://bbs.robomaster.com/wiki/103782514/2208839)</sup>.

## Start from these numbers

- **Motors:** DJI M3508 without its gearbox; an 80 mm wheel needs about 3,700-4,150 rpm<sup>[22](https://bbs.robomaster.com/wiki/79756928/2000136)</sup>.
- **Wheels:** The Great Lakes used three 75 mm wheels with a gap under 37 mm and held ±0.03 m/s<sup>[23](../translations/mechanical/hero/great-lakes-tunnel-hero-2026/great-lakes-tunnel-hero-2026.pdf)</sup>.
- **Rubber:** choose 50A hardness. Huanan Tiger (SCUT) found 55A spread worse<sup>[24](https://bbs.robomaster.com/article/803686)</sup>.
- **Ball stop** (holds one ball until you fire): three rubber-coated bearings with a 40.5-40.8 mm opening<sup>[25](https://bbs.robomaster.com/article/813002) [3](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)</sup>.
- **Travel from stop to wheels:** start at 1.2-1.5 mm<sup>[3](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)</sup>. Compare 2 mm and zero, which other teams prefer<sup>[25](https://bbs.robomaster.com/article/813002) [4](https://bbs.robomaster.com/article/716301)</sup>.

## Build and test in this order

1. Locate the barrel and motors on one machined plate with pins and bosses<sup>[26](../translations/mechanical/shooter/tianjin-hero-two-stage-shooter-2025/tianjin-hero-two-stage-shooter-2025.pdf)</sup>.
2. With power off, push a ball through. Add thin shims until all three wheels touch it together<sup>[24](https://bbs.robomaster.com/article/803686)</sup>.
3. Fire about 100 shots to break in new wheels<sup>[27](https://bbs.robomaster.com/article/803404)</sup>.
4. Warm the wheels before accuracy tests<sup>[25](https://bbs.robomaster.com/article/813002)</sup>, but not with a hot air gun<sup>[27](https://bbs.robomaster.com/article/803404)</sup>.
5. Fire 20 balls at carbon paper at 5 m and 8 m, logging speeds<sup>[28](https://bbs.robomaster.com/wiki/49406239/1942858)</sup>. Change one thing at a time<sup>[12](https://bbs.robomaster.com/article/9242)</sup>.
6. Get the speed range under 0.1 m/s, then tune centering<sup>[29](https://bbs.robomaster.com/article/715941)</sup>. Aim for groups inside one small armor plate at 8 m<sup>[1](https://bbs.robomaster.com/wiki/79795306/1991696)</sup>.
7. Before matches, fire 500+ shots continuously<sup>[30](https://bbs.robomaster.com/wiki/23486459/872349)</sup> and repeat docking 20 times<sup>[31](https://bbs.robomaster.com/wiki/78896461/2005762)</sup>.

## Match the symptom to a fix

| Symptom | Likely cause | Fix |
|---|---|---|
| Two vertical groups | Mismatched motors, no speed feedback | Match motors<sup>[28](https://bbs.robomaster.com/wiki/49406239/1942858)</sup> |
| Sideways spread | Hardness varies around a wheel | Use uniform wheels<sup>[27](https://bbs.robomaster.com/article/803404)</sup> |
| Wide scatter | Ball touches barrel or speed sensor | Align both with the wheels<sup>[32](https://bbs.robomaster.com/article/9146)</sup> |
| Double shots | Weak ball stop | Tighten bearings<sup>[33](https://bbs.robomaster.com/wiki/49406239/1942856)</sup>; too tight jams<sup>[34](https://bbs.robomaster.com/wiki/49406239/1942862)</sup> |
| Speed drifts | Wheel temperature | Add speed feedback and operator trim<sup>[35](https://bbs.robomaster.com/wiki/46351571/1894510) [25](https://bbs.robomaster.com/article/813002)</sup> |
| Fewer hits at events | Mixed ball types | Sort by type and size<sup>[3](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)</sup> |

## Read next

- **[RM2026 Tunnel-Passing Lob-Shot Hero Robot, Mechanical Design (The Great Lakes)](../translations/mechanical/hero/great-lakes-tunnel-hero-2026/great-lakes-tunnel-hero-2026.pdf)** `EN`: Read first: a three-wheel shooter in English, with wheel gap, shim adjustment, and measured speed and spread.
- **[Xi'an UST QinFeng Three-Friction-Wheel Hero Robot Mechanical Design for RMUL (RM2026)](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf)** `EN`: A second three-wheel hero in English, built for RMUL, with centering layout and 8 m lab spread.
- **[Modular 42 mm shooter for the 2027 heavy robot](https://bbs.robomaster.com/wiki/79756928/2000136)**: A modular three-wheel launcher for 2027: motor speed calculation, wheel calibration and feed choice (Chinese).
- **[RM2025 Hero Two-Stage Friction Wheel Shooter Design Notes (Tianjin University, Peiyang Robot)](../translations/mechanical/shooter/tianjin-hero-two-stage-shooter-2025/tianjin-hero-two-stage-shooter-2025.pdf)** `EN`: English design notes on precise mounting, and why the team's six-wheel version performed poorly.
- **[South China Agricultural University Taurus: Friction Wheel Tuning Guide for Hero (2025)](https://bbs.robomaster.com/article/813002)**: Tuning guide for ball stop, travel distance, wheel stages and preheating (Chinese).
- **[Pneumatic Step-Climbing Lob-Shot Hero, Guangzhou City Univ. of Tech. Wild Wolf (RM2026)](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)** `EN`: For later long-range work: a six-wheel lob hero in English, with ball stop tests, hit rates and match lessons.

<details><summary>Sources (35)</summary>

1. [Heavy robot design for RMUC 2027 (merged hero and engineer)](https://bbs.robomaster.com/wiki/79795306/1991696), VGD (Chang'an University), 2027
2. [RMUC 2027 heavy robot: requirements, design options and risks](https://bbs.robomaster.com/wiki/93338328/2184779), Zhuxi (Xiangtan University), 2027
3. [Pneumatic Step-Climbing Lob-Shot Hero, Guangzhou City Univ. of Tech. Wild Wolf (RM2026)](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf), wild wolf, 2026
4. [RM2025 six-friction-wheel hero for long-range lob shots](https://bbs.robomaster.com/article/716301), Magician (ShanghaiTech University), 2025
5. [RM2027 heavy robot plan: six-axis arm and docking 42 mm shooter](https://bbs.robomaster.com/wiki/103309542/2018377), IRobot (Xidian University), 2027
6. [Xi'an UST QinFeng Three-Friction-Wheel Hero Robot Mechanical Design for RMUL (RM2026)](../translations/mechanical/hero/xust-three-friction-hero-2026/xust-three-friction-hero-2026.pdf), QinFeng, 2026
7. [TARS Go 2026 hero robot development priorities](https://bbs.robomaster.com/wiki/28979283/1297432), TARS Go (Jilin University), 2026
8. [RM2026 hero mechanical design: serial-leg hip joint and tube-carbon frame](https://bbs.robomaster.com/wiki/49406239/1942864), RoboPioneers (China University of Petroleum, East China), 2026
9. [Survey of stair-climbing and wheel-legged designs for a 2026 hero](https://bbs.robomaster.com/wiki/49406239/1942867), RoboPioneers (China University of Petroleum, East China), 2026
10. [Team Knowledge Handover Analysis, Beijing Institute of Technology DreamChaser (RM2026)](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf), DreamChaser, 2026
11. [Taurus RM2026 handover report from a top-16 team](https://bbs.robomaster.com/article/1969879), Taurus (South China Agricultural University), 2026
12. [Hero Long-Range Lob Shot Experience Report, Shenzhen University RobotPilots (RM2022)](https://bbs.robomaster.com/article/9242), 2023
13. [North China University of Technology DreamTeam: Captain's Lessons, 2025 Season](https://bbs.robomaster.com/article/812995), 2025
14. [Hero long-range shooting: measured hit rates from 7 m to 20 m and lessons learned](https://bbs.robomaster.com/wiki/5813406/450795), Mosasaurus (Northeastern University at Qinhuangdao), 2025
15. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
16. [RMUL 2027 final robot assessment: required demo videos and scoring](https://bbs.robomaster.com/wiki/20204847/1970940), 2027
17. [RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969150), 2026
18. [RMUC 2027 rule analysis for season planning](https://bbs.robomaster.com/wiki/79756928/2000060), Mas robot (Hebei University of Technology), 2027
19. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
20. [Heavy robot design options for 2027 (merged hero and engineer)](https://bbs.robomaster.com/wiki/87269098/1995983), COD (University of Science and Technology Liaoning), 2027
21. [RM2027 heavy robot (merged hero and engineer) design with two 6-axis arms](https://bbs.robomaster.com/wiki/103782514/2208839), Mosasaurus (Northeastern University at Qinhuangdao), 2027
22. [Modular 42 mm shooter for the 2027 heavy robot](https://bbs.robomaster.com/wiki/79756928/2000136), Mas robot (Hebei University of Technology), 2027
23. [RM2026 Tunnel-Passing Lob-Shot Hero Robot, Mechanical Design (The Great Lakes)](../translations/mechanical/hero/great-lakes-tunnel-hero-2026/great-lakes-tunnel-hero-2026.pdf), 2026
24. [SCUT SouthChinaTiger Hero Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803686), 2025
25. [South China Agricultural University Taurus: Friction Wheel Tuning Guide for Hero (2025)](https://bbs.robomaster.com/article/813002), 2025
26. [RM2025 Hero Two-Stage Friction Wheel Shooter Design Notes (Tianjin University, Peiyang Robot)](../translations/mechanical/shooter/tianjin-hero-two-stage-shooter-2025/tianjin-hero-two-stage-shooter-2025.pdf), Peiyang Robot, 2026
27. [DUT Ling BUG Lightweight Hero Body Design and Friction Wheel Tests (RM2025)](https://bbs.robomaster.com/article/803404), 2025
28. [RM2026 hero test log: feeder, chassis strength and gas springs](https://bbs.robomaster.com/wiki/49406239/1942858), RoboPioneers (China University of Petroleum, East China), 2026
29. [Guangdong University of Technology DynamicX: Hero Robot Mechanical Design (2024)](https://bbs.robomaster.com/article/715941), 2025
30. [Hero design trade-offs: step-climbing linkage chassis vs passive suspension (2026)](https://bbs.robomaster.com/wiki/23486459/872349), Junlin (National University of Defense Technology), 2026
31. [WMJ 2027 heavy robot (merged hero and engineer) technical design](https://bbs.robomaster.com/wiki/78896461/2005762), WMJ (Northwestern Polytechnical University), 2027
32. [Dalian University of Technology Ling BUG Team RM2022 Hero Mechanical Technical Report](https://bbs.robomaster.com/article/9146), 2022
33. [Wheel-legged hero problems and fixes: yaw response, gas springs, liftoff](https://bbs.robomaster.com/wiki/49406239/1942856), RoboPioneers (China University of Petroleum, East China), 2026
34. [RM2026 hero firmware design on STM32F4 and FreeRTOS](https://bbs.robomaster.com/wiki/49406239/1942862), RoboPioneers (China University of Petroleum, East China), 2026
35. [TCN 2026 hero: match failures and testing blind spots](https://bbs.robomaster.com/wiki/46351571/1894510), TCN (Liaoning Petrochemical University), 2026

</details>

<sub>Written from 1026 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
