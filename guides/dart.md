# Dart and launcher

[Home](../README.md) › [Guides](README.md)

**In short:** A dart system launches small finned darts at the enemy base or outpost (the tower that guards it). Of seven schools counted as hitting with four out of four darts, three used rubber bands, three used springs and one used a compound bow<sup>[1](https://bbs.robomaster.com/wiki/36213326/1699978)</sup>. Start with a spring launcher, or rubber bands if money is tight<sup>[2](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf) [3](https://bbs.robomaster.com/wiki/29210720/1313968)</sup>. Get unguided darts landing in a tight group before you work on guidance<sup>[4](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf)</sup>.

## Choose springs, or rubber bands on a small budget

| Type | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Springs | You want durability in any weather<sup>[2](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf)</sup> | Qiqi (Shandong University of Technology): 22 of 26 darts hit as blue at one 2026 event<sup>[5](https://bbs.robomaster.com/article/1939231)</sup> | Heavy; one team estimated 12,000 yuan per launcher<sup>[2](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf) [6](https://bbs.robomaster.com/wiki/24232688/919962)</sup> |
| Rubber bands | Budget is tight: about 200 yuan, against 1,000 for springs<sup>[3](https://bbs.robomaster.com/wiki/29210720/1313968)</sup> | Duxing (Xi'an Jiaotong University), 2026: 180 to 330 g darts to about 25.5 m<sup>[7](https://bbs.robomaster.com/wiki/36213326/1699806)</sup> | Heat and aging change the force; one team recalibrated daily<sup>[8](../translations/mechanical/dart/wuyi-imca-dart-rubber-band-report-2025/wuyi-imca-dart-rubber-band-report-2025.pdf) [9](https://bbs.robomaster.com/wiki/36213326/1699755)</sup> |
| Compound bow | You can adapt a complete open design<sup>[10](https://bbs.robomaster.com/wiki/84423720/2000412)</sup> | Used by one of the seven schools above<sup>[1](https://bbs.robomaster.com/wiki/36213326/1699978)</sup> | Costly parts, dangerous to operate<sup>[2](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf)</sup> |
| Friction wheels (spinning wheels grip the dart) | Easy tuning matters most<sup>[2](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf)</sup> | Few hit the base in 2025<sup>[1](https://bbs.robomaster.com/wiki/36213326/1699978)</sup> | Warming from 25 to 38 °C raised impacts 0.7 to 0.8 m<sup>[11](https://bbs.robomaster.com/wiki/4571/715236)</sup> |

## Build and tune in this order

1. Fix pitch (up-down angle) near 35° and set range by how far you pull. Two teams did this in 2026<sup>[12](https://bbs.robomaster.com/wiki/24969388/874040) [2](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf)</sup>.
2. Add a tension sensor. Set launch energy by measured tension, not only stretch<sup>[1](https://bbs.robomaster.com/wiki/36213326/1699978)</sup>.
3. Level the base. Each 0.05° of sideways tilt moves the impact 2 to 3 cm<sup>[13](https://bbs.robomaster.com/article/803765)</sup>.
4. Fire one dart repeatedly and adjust the rail until the 16 m spread is under two small armor plates (robot hit sensors). Then reach 80% hits at 26 m<sup>[11](https://bbs.robomaster.com/wiki/4571/715236)</sup>.
5. Print at least 10 darts with one file, filament and printer. Sort them by weight and impact point, and save settings for each<sup>[11](https://bbs.robomaster.com/wiki/4571/715236) [13](https://bbs.robomaster.com/article/803765) [14](https://bbs.robomaster.com/article/803747)</sup>.
6. Add camera aiming, because the closed gate blocks sighting during setup<sup>[13](https://bbs.robomaster.com/article/803765) [15](https://bbs.robomaster.com/wiki/21488369/870750)</sup>.
7. Rehearse the 2027 spread test: one trial shot, then eight darts at 16 or 25 m<sup>[16](https://bbs.robomaster.com/wiki/20204847/1971755)</sup>. Keep everyone away from the target; a member active there scores zero and costs 20 points<sup>[16](https://bbs.robomaster.com/wiki/20204847/1971755)</sup>.

## Numbers to design for

Rule limits are for 2027. Check the current manual before you build.

- **Target:** about 140 x 141 mm, at 17.0 m (outpost) and 25.6 m (base)<sup>[17](https://bbs.robomaster.com/wiki/78919082/1980389)</sup>.
- **Spread:** the best unguided 2024 launchers stayed under one small armor plate at 25 m<sup>[18](https://bbs.robomaster.com/article/54237)</sup>.
- **Launch speed:** 17 to 19 m/s, with error under 0.05 m/s<sup>[11](https://bbs.robomaster.com/wiki/4571/715236)</sup>. In simulation, that error alone moves the impact 10 cm<sup>[11](https://bbs.robomaster.com/wiki/4571/715236)</sup>.
- **Dart:** at most 0.3915 kg with the trigger device (official nose unit) and 250 x 250 x 150 mm<sup>[19](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Keep darts within 1 g of each other<sup>[20](https://bbs.robomaster.com/article/9555)</sup>.
- **Launcher:** at most 25 kg without darts, pitch 25 to 45°<sup>[19](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Direct compressed-air launch is banned<sup>[19](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- **Match:** 4 darts, 2 gate openings, 30 s to launch<sup>[21](https://bbs.robomaster.com/wiki/78890980/2226768)</sup>.

## Fix common failures

| Symptom | Likely cause | What to do |
|---|---|---|
| All four darts land long or short | Tired buffer springs (they stop the carriage that pushes the dart) | Wait 5 to 8 minutes between rounds<sup>[22](https://bbs.robomaster.com/wiki/79476243/2198816)</sup> |
| Darts leave nose-down | Carriage tips while braking | Use upper and lower rails, or a softer buffer<sup>[22](https://bbs.robomaster.com/wiki/79476243/2198816) [13](https://bbs.robomaster.com/article/803765)</sup> |
| Hits at home, misses in matches | Different distance and angle<sup>[23](https://bbs.robomaster.com/article/803749)</sup> | Measure the real field for each side<sup>[13](https://bbs.robomaster.com/article/803765)</sup> |
| Home settings are useless | Practice base at the wrong height<sup>[24](https://bbs.robomaster.com/wiki/91166/1884426)</sup> | Copy target height and angle from the manual<sup>[25](https://bbs.robomaster.com/wiki/8497362/558150)</sup> |
| Hits do not register | Dim or damaged trigger device | Keep the battery above 4 V; carry spares<sup>[19](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |

## Add guidance only after the group is tight

In 2027 a hit on the randomly moving base target deals 800 damage, against 200 for the fixed one<sup>[26](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Guided darts steer in flight, but they take most of a season.

- **Time:** HERO (Harbin Institute of Technology, Weihai) started in November and got its first guided hit in April<sup>[27](https://bbs.robomaster.com/article/1884423)</sup>.
- **Result:** 3 of its 8 guided darts hit at its 2026 regional<sup>[28](https://github.com/Ruakker/dart_vision_26)</sup>.
- **Reach:** one team's darts corrected about 1 m to either side, so launcher aim still matters<sup>[29](https://bbs.robomaster.com/article/716349)</sup>.
- **Weight:** most 2026 guided darts weighed 180 to 280 g and needed stronger springs<sup>[22](https://bbs.robomaster.com/wiki/79476243/2198816)</sup>.
- **Shape:** start with X-shaped fins; Duxing and HERO both dropped winged designs<sup>[30](https://bbs.robomaster.com/wiki/36213326/1699901) [27](https://bbs.robomaster.com/article/1884423)</sup>.

## Read next

- **[Engineer, Dart System and Catapult Hero Mechanical Design, HKUST ENTERPRIZE (RM2026)](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf)** `EN`: English: start here. Compares four launcher types, then explains the design choices of a 2026 spring launcher.
- **[Dalian University of Technology LingBUG: Dart System Design and Tuning Report (2025)](https://bbs.robomaster.com/article/803765)**: Chinese: spring launcher parts, dart sorting, field measurement and match calibration, with numbers.
- **[Harbin Engineering University: Friction-Wheel Dart System Design Guide (RM2025)](https://bbs.robomaster.com/wiki/4571/715236)**: Chinese: shows which errors move the impact most, plus tuning order and dart batch control. Built around friction wheels.
- **[Shandong University of Technology Qiqi: Dart System Technical Design (RM2026)](https://bbs.robomaster.com/article/1939231)**: Chinese: 2026 spring launcher with dimensions, adjustment ranges and match hit counts.
- **[NJUST Alliance Dart Launcher Base Auto-Leveling with Four Independent Z Axes (RM2026)](../translations/embedded/dart-drone-control/njust-dart-base-leveling-2026/njust-dart-base-leveling-2026.pdf)** `EN`: English: automatic launcher base leveling with four independent vertical axes.
- **[BIT DreamChaser FPGA Guided Dart Controller Technical Report (RM2026)](../translations/embedded/dart-drone-control/bit-fpga-dart-controller-report-2026/bit-fpga-dart-controller-report-2026.pdf)** `EN`: English: technical report on a guided dart controller, for teams ready to add guidance.

<details><summary>Sources (30)</summary>

1. [Comparison of dart launch mechanisms used by RoboMaster teams](https://bbs.robomaster.com/wiki/36213326/1699978), Duxing (Xi'an Jiaotong University), 2026
2. [Engineer, Dart System and Catapult Hero Mechanical Design, HKUST ENTERPRIZE (RM2026)](../translations/mechanical/engineer/hkust-engineer-dart-catapult-hero-2026/hkust-engineer-dart-catapult-hero-2026.pdf), ENTERPRIZE, 2026
3. [RM2026 dart system design options: rubber band vs extension spring launcher](https://bbs.robomaster.com/wiki/29210720/1313968), IMCA (Wuyi University, Guangdong), 2026
4. [Shandong University of Technology QiQi Dart Stereo Ranging and Pre-Launch Guidance (RM2026)](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf), qiqi, 2026
5. [Shandong University of Technology Qiqi: Dart System Technical Design (RM2026)](https://bbs.robomaster.com/article/1939231), qiqi, 2026
6. [Dart design comparison: blown-flap differential control vs thrust vectoring](https://bbs.robomaster.com/wiki/24232688/919962), AIM (University of Nottingham Ningbo China), 2026
7. [Rubber-band dart launcher mechanical design, RM2026](https://bbs.robomaster.com/wiki/36213326/1699806), Duxing (Xi'an Jiaotong University), 2026
8. [Rubber Band Characteristics for Dart Launchers, Wuyi University IMCA (2025)](../translations/mechanical/dart/wuyi-imca-dart-rubber-band-report-2025/wuyi-imca-dart-rubber-band-report-2025.pdf), IMCA, 2025
9. [Rubber-band aging compensation model for dart launchers](https://bbs.robomaster.com/wiki/36213326/1699755), Duxing (Xi'an Jiaotong University), 2026
10. [First-year dart plan adapting Sichuan University's bow-limb launcher](https://bbs.robomaster.com/wiki/84423720/2000412), DeusEXE (Zhejiang University of Technology), 2027
11. [Harbin Engineering University: Friction-Wheel Dart System Design Guide (RM2025)](https://bbs.robomaster.com/wiki/4571/715236), 2025
12. [Dart system design choices: friction wheel vs spring launch (Triple i, 2026)](https://bbs.robomaster.com/wiki/24969388/874040), Triple i (Civil Aviation University of China and Tiangong University), 2026
13. [Dalian University of Technology LingBUG: Dart System Design and Tuning Report (2025)](https://bbs.robomaster.com/article/803765), 2025
14. [Sichuan University Hot Pot (Hot Pot): 2025 Dart System Mechanical Report](https://bbs.robomaster.com/article/803747), 2025
15. [RMUC 2026 rule changes compared with 2025, by TCN](https://bbs.robomaster.com/wiki/21488369/870750), TCN (Liaoning Petrochemical University), 2026
16. [RMUC 2027 final robot assessment criteria](https://bbs.robomaster.com/wiki/20204847/1971755), RoboMaster Organizing Committee, 2027
17. [RM2027 dart system design: precise launcher aiming plus terminal guidance](https://bbs.robomaster.com/wiki/78919082/1980389), TARS Go (Jilin University), 2027
18. [RM2024 guided dart with ducted fan, onboard vision and launcher aiming](https://bbs.robomaster.com/article/54237), Ling BUG (Dalian University of Technology), 2024
19. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
20. [Tongji University SuperPower: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9555), 2023
21. [RMUC 2027 rule changes analyzed against 2026](https://bbs.robomaster.com/wiki/78890980/2226768), Jingang (Hebei Normal University), 2027
22. [RM2027 guided dart and spring launcher design](https://bbs.robomaster.com/wiki/79476243/2198816), SuperPower (Tongji University), 2027
23. [Dart launcher fire-control app using a surveying total station](https://bbs.robomaster.com/article/803749), Hot Pot (Sichuan University), 2025
24. [RPS captain's management case study: goals, planning, quality, people, cost (RM AWARD 2025)](https://bbs.robomaster.com/wiki/91166/1884426), RoboPioneers (China University of Petroleum, East China), 2025
25. [RMUC 2025 dart system review test at 16 m and 25 m](https://bbs.robomaster.com/wiki/8497362/558150), 2025
26. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
27. [RM2026 guided dart electronics and overall design](https://bbs.robomaster.com/article/1884423), HERO (Harbin Institute of Technology, Weihai), 2026
28. [HIT Weihai onboard dart vision for LicheeRV Nano: code and demo](https://github.com/Ruakker/dart_vision_26), HERO (Harbin Institute of Technology, Weihai), 2026
29. [North China Institute of Science and Technology Storm: RM2025 dart system technical report](https://bbs.robomaster.com/article/716349), 2025
30. [Guided dart airframes: flying-wing glider, X-tail and ducted-fan designs](https://bbs.robomaster.com/wiki/36213326/1699901), Duxing (Xi'an Jiaotong University), 2026

</details>

<sub>Written from 1224 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
