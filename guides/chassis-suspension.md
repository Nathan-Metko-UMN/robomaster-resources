# Omni and mecanum chassis

[Home](../README.md) › [Guides](README.md)

**In short:** Build your first chassis with mecanum wheels (rollers set at 45 degrees), because they are cheaper and easier to tune<sup>[1](https://bbs.robomaster.com/article/555578) [2](https://bbs.robomaster.com/wiki/697214/8814)</sup>. Mecanum also suits a hero (42 mm shooter) or an engineer (arm robot)<sup>[3](https://bbs.robomaster.com/wiki/21484196/1184734) [4](https://bbs.robomaster.com/wiki/21484196/1185762)</sup>. Move your standard (17 mm shooter) to omni wheels (free rollers around the rim) once the team has experience: almost no top-16 team at the 2024 finals used mecanum standards<sup>[1](https://bbs.robomaster.com/article/555578) [2](https://bbs.robomaster.com/wiki/697214/8814)</sup>. For both, start with independent suspension, where each wheel moves on its own<sup>[5](https://bbs.robomaster.com/wiki/8552994/564559) [2](https://bbs.robomaster.com/wiki/697214/8814)</sup>.

## Start with mecanum, then move standards to omni

| Wheel | Choose it for | Numbers | Watch out for |
|---|---|---|---|
| Mecanum | First build, hero, engineer | About 5,000 yuan per chassis, estimated<sup>[6](https://bbs.robomaster.com/wiki/87269098/2000256)</sup>; sideways efficiency 50-70% of forward<sup>[7](https://bbs.robomaster.com/wiki/104016864/2146876)</sup> | Roller wear, slipping, slow spin<sup>[4](https://bbs.robomaster.com/wiki/21484196/1185762)</sup> |
| Omni | Standard that must spin fast to be harder to hit | About 6,000 yuan, estimated<sup>[6](https://bbs.robomaster.com/wiki/87269098/2000256)</sup>; almost twice mecanum's spin speed at equal power<sup>[8](https://bbs.robomaster.com/article/8735)</sup> | Bumpy road<sup>[9](https://bbs.robomaster.com/wiki/22675807/972654) [10](https://bbs.robomaster.com/wiki/21484196/1184476)</sup> |

The 70 mm bumpy road on the 2026 field is a risk for both. In one team's tests omni hardly passed and mecanum passed very slowly; another team's mecanum robot got stuck<sup>[9](https://bbs.robomaster.com/wiki/22675807/972654) [11](https://bbs.robomaster.com/wiki/36756457/1645628)</sup>. If your robot must cross it, set ground clearance and wheelbase (front-to-rear wheel distance) for it first<sup>[12](https://bbs.robomaster.com/wiki/21518048/824531)</sup>.

## Pick a simple independent suspension

| Type | Choose it for | Watch out for |
|---|---|---|
| Trailing arm (arm runs front to back) | Mecanum engineer; limits nose dive<sup>[13](https://bbs.robomaster.com/wiki/36259839/1637758)</sup> | Body roll in sideways moves<sup>[14](https://bbs.robomaster.com/article/9425)</sup> |
| Vertical rails | Low omni robot<sup>[15](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf)</sup> | Sliders are hard to maintain<sup>[16](https://bbs.robomaster.com/wiki/87269098/1995948)</sup>; about 20 mm travel<sup>[17](https://bbs.robomaster.com/wiki/36827278/1647284)</sup> |
| Parallelogram linkage | More wheel travel: 35.7 mm at HERO (HIT Weihai)<sup>[17](https://bbs.robomaster.com/wiki/36827278/1647284)</sup> | Shocks take chassis space<sup>[5](https://bbs.robomaster.com/wiki/8552994/564559)</sup> |
| Linked, or "adaptive" (wheels share load; not independent) | Better climbing on one 2025 omni standard<sup>[18](https://bbs.robomaster.com/wiki/8552994/564555)</sup> | Weight, difficult service, loose joints<sup>[19](https://bbs.robomaster.com/article/43412) [1](https://bbs.robomaster.com/article/555578)</sup> |

Choose linked suspension only if you have time for trial and error, and build a simple test model first<sup>[2](https://bbs.robomaster.com/wiki/697214/8814) [20](https://bbs.robomaster.com/wiki/4557148/237644)</sup>.

## Design to these numbers

Terrain changes by season, so check the current manual.

- **Slopes:** The 2027 field has road ramps of 11 and 15 degrees, a 20 degree fortress ramp and a 23 degree highland ramp<sup>[21](https://bbs.robomaster.com/article/1969149)</sup>.
- **Clearance:** Keep about 60 mm under an engineer's frame<sup>[13](https://bbs.robomaster.com/wiki/36259839/1637758) [22](https://bbs.robomaster.com/article/22148)</sup>. One 2026 omni chassis has 70 mm<sup>[23](https://bbs.robomaster.com/article/1937999)</sup>.
- **Springs:** Estimate full robot mass before you choose them<sup>[24](https://bbs.robomaster.com/article/9219)</sup>. At rest, leave more compression than extension; one 35 kg engineer was designed to sit 13 mm into 30 mm of travel<sup>[25](https://bbs.robomaster.com/wiki/697214/5354) [26](https://bbs.robomaster.com/article/9342)</sup>.
- **Frame:** Choose taller tube with a thinner wall. HERO calculated 0.233 mm of sag for 20x30x1 mm tube and 0.441 mm for heavier 20x20x1.5 mm tube<sup>[17](https://bbs.robomaster.com/wiki/36827278/1647284)</sup>.
- **Step height:** One team measured 2026 steps at nearly 210 mm in the middle, so leave margin<sup>[27](https://bbs.robomaster.com/article/1970801)</sup>.
- **Step climbing:** Add a lifting mechanism only after the basic chassis works. DreamChaser (BIT) climbs one step in 3 s with about 15 kg of mechanism<sup>[28](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)</sup>. The main risk is tipping backward as the rear legs retract<sup>[29](https://bbs.robomaster.com/wiki/103325896/2017400) [30](https://bbs.robomaster.com/article/1969502)</sup>.

## Prevent these common failures

- **Wheels splay outward:** Hold each wheel between two plates, so the motor only turns it and carries no weight<sup>[31](https://bbs.robomaster.com/article/9137) [32](https://bbs.robomaster.com/wiki/8628672/573088)</sup>.
- **Shock absorber screws bend:** Remove the rod-end bearings and fit 5 mm shoulder screws or class 12.9 M5 bolts<sup>[33](https://bbs.robomaster.com/article/1970152) [34](../translations/mechanical/engineer/sylu-tunnel-engineer-2026/sylu-tunnel-engineer-2026.pdf)</sup>.
- **Omni wheel plates break:** Use carbon fiber, not glass fiber<sup>[35](https://bbs.robomaster.com/article/715920) [23](https://bbs.robomaster.com/article/1937999)</sup>.
- **Omni rollers slip on dust:** Teams disagree on rubber or polyurethane, so test both on your floor<sup>[33](https://bbs.robomaster.com/article/1970152) [36](https://bbs.robomaster.com/article/1935523)</sup>.
- **Belly catches on edges:** Add small guide wheels underneath<sup>[37](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf) [38](https://bbs.robomaster.com/article/1970482)</sup>.
- **Bumper or armor hits first after a jump:** Keep both inside the wheel outline<sup>[39](https://bbs.robomaster.com/article/714486) [25](https://bbs.robomaster.com/wiki/697214/5354)</sup>.
- **Screws loosen:** Use threadlocker on gearbox, motor and shock shaft threads<sup>[40](https://bbs.robomaster.com/wiki/91166/816172) [35](https://bbs.robomaster.com/article/715920)</sup>.

## Test in this order

1. **Load:** Check that wheels stay upright at full weight. RCS (Xiamen) skipped this in 2026, and its wheels splayed<sup>[41](https://bbs.robomaster.com/wiki/79252748/1977037)</sup>.
2. **Drop:** Release the robot from about 300 mm. One dip and one rebound is right; a second dip means the springs are too soft<sup>[25](https://bbs.robomaster.com/wiki/697214/5354)</sup>.
3. **Spin:** Turn the chassis very slowly with the gimbal (turret) still. Stiffen the side it leans toward<sup>[42](../translations/mechanical/sentry/hfut-xuancheng-wdr-sentry-2026/hfut-xuancheng-wdr-sentry-2026.pdf)</sup>.
4. **Slope:** Climb slowly, stop, then restart. Repeat with empty, half and full ammo<sup>[43](../translations/mechanical/hero/wyu-imca-external-3508-hero-2026/wyu-imca-external-3508-hero-2026.pdf)</sup>.
5. **Bumps:** Cast a cheap practice road from cement in 3D-printed shells<sup>[44](https://bbs.robomaster.com/article/815693)</sup>.
6. **Steps down:** Start with one step. Huanan Tiger (SCUT) required 95% success over 20 runs<sup>[45](https://bbs.robomaster.com/wiki/13136008/636999)</sup>.
7. **Ramp jump:** Repeat the 2026 assessment: three jumps from a 17 degree ramp<sup>[46](https://bbs.robomaster.com/wiki/36240299/1637654)</sup>.

## Read next

- **[BIT Zhuimeng Mecanum Infantry with Semi-Bottom Feed (RM2024)](https://bbs.robomaster.com/article/555578)**: Closest match to a first build: a mecanum standard over several seasons, with key dimensions and suspension changes explained (Chinese).
- **[RM Roundtable 3 (2019): chassis and suspension design Q&A](https://bbs.robomaster.com/wiki/697214/5354)**: Answers basic suspension questions: drop test, spring position, wheel load balancing and armor placement (2019).
- **[Low-cost omni wheel rollers, 150 mm wheel design and QQ group](https://github.com/Dadingdang/OpenTpuOmniWheel)**: For the move to omni: a buildable 150 mm wheel with plate stack-up, fasteners and a roller material comparison.
- **[BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf)** `EN`: For step climbing: link design, test order, weights and match success counts (English).
- **[Pneumatic Step-Climbing Lob-Shot Hero, Guangzhou City Univ. of Tech. Wild Wolf (RM2026)](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf)** `EN`: Suspension targets with numbers, plus failures and fixes on a step-climbing hero (English).
- **[RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)** `EN`: For teams past the basics: mechanical and algorithm report on a 2026 active-suspension standard (English).

<details><summary>Sources (46)</summary>

1. [BIT Zhuimeng Mecanum Infantry with Semi-Bottom Feed (RM2024)](https://bbs.robomaster.com/article/555578), DreamChaser, 2025
2. [Infantry chassis choices: mecanum vs swerve vs omni (2022 regional talk)](https://bbs.robomaster.com/wiki/697214/8814), Nooploop Chuangmeng Zhiyi (Harbin Engineering University), 2022
3. [RCIA RM2026 engineer: 7-DoF arm versus gantry](https://bbs.robomaster.com/wiki/21484196/1184734), RCIA (Shenzhen Polytechnic University), 2026
4. [RCIA RM2026 hero robot design choices](https://bbs.robomaster.com/wiki/21484196/1185762), RCIA (Shenzhen Polytechnic University), 2026
5. [Comparison of open-source infantry suspensions and ammo feeds (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/564559), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
6. [Omni-wheel infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/2000256), COD (University of Science and Technology Liaoning), 2027
7. [Tunnel-crossing infantry design for RMUC 2027 (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2146876), Cangqiong (Hefei University of Technology), 2027
8. [Southwest University GKD Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8735), 2021
9. [WDR reading of the RMUC 2026 rule changes](https://bbs.robomaster.com/wiki/22675807/972654), WDR (Hefei University of Technology, Xuancheng), 2026
10. [RCIA RM2026 sentry: omni versus swerve chassis](https://bbs.robomaster.com/wiki/21484196/1184476), RCIA (Shenzhen Polytechnic University), 2026
11. [Delta-arm custom controller design for an engineer robot](https://bbs.robomaster.com/wiki/36756457/1645628), Nangong Xiaoying (Harbin Institute of Technology, Shenzhen), 2026
12. [Infantry plan for RMUC 2026: rule changes, specs and parts](https://bbs.robomaster.com/wiki/21518048/824531), MSE STAR (Wenhua College), 2026
13. [Survey of RM2025 engineer robot designs from top teams](https://bbs.robomaster.com/wiki/36259839/1637758), FYT (Central South University), 2026
14. [Hunan University Yuelu: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9425), 2023
15. [RM2026 Omni Wheel Infantry Technical Report (Qingdao University, WEILAI)](../translations/mechanical/infantry/qingdao-weilai-omni-infantry-2026/qingdao-weilai-omni-infantry-2026.pdf), WEILAI, 2026
16. [Sentry design options for 2027: swerve, half-swerve or omni](https://bbs.robomaster.com/wiki/87269098/1995948), COD (University of Science and Technology Liaoning), 2027
17. [HIT Weihai 2026 sentry: mechanical design and omni wheel sizing](https://bbs.robomaster.com/wiki/36827278/1647284), HERO (Harbin Institute of Technology, Weihai), 2026
18. [Omni-wheel infantry mechanical design with adaptive suspension (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/564555), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
19. [Central South University FYT Infantry Technical Report (RM2024)](https://bbs.robomaster.com/article/43412), 2024
20. [Triple i review of past-season failures and planned fixes](https://bbs.robomaster.com/wiki/4557148/237644), Triple i (Civil Aviation University of China and Tiangong University), 2025
21. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
22. [Engineer robot design guide: the "frame first" method with a USTC RM2024 case study](https://bbs.robomaster.com/article/22148), RoboWalker (University of Science and Technology of China), 2024
23. [Budget omni-wheel chassis for bottom-feed infantry and sentry robots](https://bbs.robomaster.com/article/1937999), WGSPARK (Zhengzhou University), 2026
24. [Guilin University of Technology Qunxing (Stars) 2023 RMUC season plan](https://bbs.robomaster.com/article/9219), 2022
25. [RM Roundtable 3 (2019): chassis and suspension design Q&A](https://bbs.robomaster.com/wiki/697214/5354), 2019
26. [SUSTech ARTINX RM2023 Engineer Robot Full Technical Report](https://bbs.robomaster.com/article/9342), 2023
27. [RMUC 2026 finals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970801), 2026
28. [BIT DreamChaser Single- and Dual-Arm Step-Climbing Engineer Robots, Mechanical (RM2026)](../translations/mechanical/engineer/bit-step-climbing-engineer-2026/bit-step-climbing-engineer-2026.pdf), DreamChaser, 2026
29. [RMUC 2027 heavy robot design: 7-axis arm, 42 mm gimbal and step-climbing chassis](https://bbs.robomaster.com/wiki/103325896/2017400), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2027
30. [Step-climbing swerve chassis for hero, with front tracks and rear lift](https://bbs.robomaster.com/article/1969502), SKY Team (Hefei University of Technology), 2026
31. [Xidian University IRobot: Full Technical Report (2022)](https://bbs.robomaster.com/article/9137), 2022
32. [Mechanical design of a 7-DOF engineer robot arm](https://bbs.robomaster.com/wiki/8628672/573088), I Hiter (Harbin Institute of Technology), 2025
33. [SCAU Taurus Tunnel-Crossing Infantry Development Report (RM2026)](https://bbs.robomaster.com/article/1970152), Taurus, 2026
34. [Shenyang Ligong University Ambition Tunnel Engineer Robot Structure (RM2026)](../translations/mechanical/engineer/sylu-tunnel-engineer-2026/sylu-tunnel-engineer-2026.pdf), Ambition, 2026
35. [Shenyang Ligong University Ambition Omni-Wheel Mid-Feed Infantry Design (RM2025)](https://bbs.robomaster.com/article/715920), Ambition, 2025
36. [Compact omni-wheel suspension and low-cost polyurethane rollers for infantry (RM2026)](https://bbs.robomaster.com/article/1935523), TCP (Northeast Agricultural University), 2026
37. [Pneumatic Step-Climbing Lob-Shot Hero, Guangzhou City Univ. of Tech. Wild Wolf (RM2026)](../translations/mechanical/hero/gcu-wild-wolf-pneumatic-hero-2026/gcu-wild-wolf-pneumatic-hero-2026.pdf), wild wolf, 2026
38. [Wuyi University IMCA: Tunnel Infantry with Scissor-Lift Gimbal (RM2026)](https://bbs.robomaster.com/article/1970482), IMCA, 2026
39. [Ramp jump analysis: center of mass, wheelbase and power split](https://bbs.robomaster.com/article/714486), 2025
40. [Robot mechanical design process, from requirements to iteration (RM Award 2025)](https://bbs.robomaster.com/wiki/91166/816172), South China Tiger (South China University of Technology), 2025
41. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027
42. [RM2026 Sentry Robot Mechanical Report (Hefei University of Technology Xuancheng, WDR)](../translations/mechanical/sentry/hfut-xuancheng-wdr-sentry-2026/hfut-xuancheng-wdr-sentry-2026.pdf), Wandering, 2026
43. [Hero Robot with External 3508 Six-Arc Friction Wheels, Wuyi University IMCA (RM2026)](../translations/mechanical/hero/wyu-imca-external-3508-hero-2026/wyu-imca-external-3508-hero-2026.pdf), IMCA, 2026
44. [Low-cost practice bumpy road from 3D-printed molds filled with cement](https://bbs.robomaster.com/article/815693), Shenzhen Technology University, 2026
45. [RM2025 engineer robot test log: arm joints and wrist differential](https://bbs.robomaster.com/wiki/13136008/636999), South China Tiger (South China University of Technology), 2025
46. [RMUC 2026 infantry assessment tests](https://bbs.robomaster.com/wiki/36240299/1637654), 2026

</details>

<sub>Written from 917 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
