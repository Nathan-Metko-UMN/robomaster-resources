# Wheel-legged and balancing robots

[Home](../README.md) › [Guides](README.md)

**In short:** Many teams in our sources now choose a serial leg: a thigh and shank in a chain that can turn 360 degrees at the hip. It climbs steps and can right itself after most falls<sup>[1](https://bbs.robomaster.com/wiki/24969388/1133568) [2](https://bbs.robomaster.com/wiki/21898602/837437)</sup>. The common drive is four DAMIAO 8009 hip motors plus two DJI M3508 wheel motors geared near 16:1<sup>[2](https://bbs.robomaster.com/wiki/21898602/837437) [3](https://github.com/chushanxiaodaoshi/XYEGA_RM2026_WheelLeg_Infatry_RLdeploy) [4](https://bbs.robomaster.com/wiki/29877349/1358175)</sup>. A new team should practice on a desktop robot, adapt a proven open design, and keep a four-wheel robot as the fallback<sup>[5](https://bbs.robomaster.com/article/815703) [6](https://bbs.robomaster.com/article/1969879) [7](https://bbs.robomaster.com/wiki/29210720/1314208)</sup>.

## Choose the leg type

| Type | Choose it when | Chassis cost, team estimates (yuan) | Watch out for |
|---|---|---|---|
| Serial leg | You need steps and self-righting<sup>[2](https://bbs.robomaster.com/wiki/21898602/837437)</sup> | 6000 to 20000<sup>[7](https://bbs.robomaster.com/wiki/29210720/1314208) [8](https://bbs.robomaster.com/wiki/22992148/850069) [9](https://bbs.robomaster.com/wiki/78984133/1975156)</sup> | High shaft loads, hard wiring<sup>[1](https://bbs.robomaster.com/wiki/24969388/1133568)</sup> |
| Five-bar parallel leg (two linked arms per wheel) | You want an easier build<sup>[10](https://bbs.robomaster.com/wiki/86243714/1988277)</sup> | 6000 to 11000<sup>[10](https://bbs.robomaster.com/wiki/86243714/1988277) [8](https://bbs.robomaster.com/wiki/22992148/850069)</sup> | Cannot self-right; legs may splay outward<sup>[2](https://bbs.robomaster.com/wiki/21898602/837437) [11](https://bbs.robomaster.com/wiki/29222608/1315531)</sup> |
| One motor per leg | It is your first learning build<sup>[12](https://github.com/jeffrey070318/infantry_balance_test)</sup> | No figure | Struggles to jump<sup>[13](https://bbs.robomaster.com/wiki/28708500/1263733)</sup> |
| Two large wheels, no legs | You need control working fast<sup>[14](https://bbs.robomaster.com/wiki/24232688/862211)</sup> | 6000<sup>[14](https://bbs.robomaster.com/wiki/24232688/862211)</sup> | Poor on rough ground<sup>[14](https://bbs.robomaster.com/wiki/24232688/862211)</sup> |

- **Budget extra:** RPS (China University of Petroleum, East China) spent about twice its hero robot's cost on its 2025 serial-leg robot<sup>[15](https://bbs.robomaster.com/wiki/91166/1884426)</sup>.
- **Do not rely on jumping:** a serial leg can drive its body onto a step, then retract its legs<sup>[16](https://bbs.robomaster.com/wiki/49406239/1942867) [2](https://bbs.robomaster.com/wiki/21898602/837437)</sup>.

## Build in this order

1. Check your skills. One guide says not to fund a serial leg if changing the radio receiver code takes over two weeks<sup>[17](https://bbs.robomaster.com/article/759789)</sup>.
2. Practice control on a desktop robot of about 4 kg, but do not copy its joints for matches<sup>[5](https://bbs.robomaster.com/article/815703)</sup>.
3. Agree on gimbal (turret) size and leg clearance before detailed CAD<sup>[18](https://bbs.robomaster.com/wiki/20735577/812585)</sup>.
4. Build a single-leg jump rig, then a chassis-only robot, then add a gimbal<sup>[19](https://bbs.robomaster.com/article/803691)</sup>.
5. Get driving and self-righting working before jumps<sup>[20](https://bbs.robomaster.com/wiki/104148053/2155910)</sup>.
6. Make each leg a bolt-on module. Two people at RPS remove one in 5 minutes<sup>[21](https://bbs.robomaster.com/wiki/20223328/804663)</sup>.

SPR (China University of Petroleum, Beijing) reports going from zero to 280 mm jumps in about ten months using open designs<sup>[22](https://bbs.robomaster.com/article/1884251)</sup>.

## Start from these numbers

| Item | Starting point |
|---|---|
| Weight | Target under 23 kg; Jiaolong (SJTU) got under 20 kg in 2024<sup>[23](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf) [19](https://bbs.robomaster.com/article/803691)</sup> |
| Serial links | 215 mm thigh, 254 mm shank; the shorter thigh keeps the knee off the ground<sup>[24](https://bbs.robomaster.com/article/803656) [19](https://bbs.robomaster.com/article/803691)</sup> |
| Five-bar links | 150 mm thigh, 270 mm shank<sup>[25](https://bbs.robomaster.com/article/20424) [26](https://bbs.robomaster.com/article/55220)</sup> |
| Hip torque | 30 to 40 N·m per motor in a jump; the DM-J8009P peaks at 40<sup>[27](https://bbs.robomaster.com/article/1936347) [28](https://bbs.robomaster.com/wiki/104016864/2146876)</sup> |
| Hip power | Peaks of 1100 to 1400 W for all hip motors together<sup>[29](https://bbs.robomaster.com/article/1884440) [30](https://bbs.robomaster.com/article/1889614)</sup> |
| Gas springs (help lift the body) | 300 to 450 N, with a leg stop so they are not pulled apart<sup>[3](https://github.com/chushanxiaodaoshi/XYEGA_RM2026_WheelLeg_Infatry_RLdeploy) [29](https://bbs.robomaster.com/article/1884440) [31](https://bbs.robomaster.com/article/764738)</sup> |
| Jump height | 350 mm worked 90% of the time for DreamChaser (Beijing Institute of Technology); 400 mm often failed<sup>[32](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup> |

Check the current manual for size, weight and power limits before fixing any dimension.

## Prevent these common failures

| Failure | Fix |
|---|---|
| Voltage drops in a jump and hip motors shut off<sup>[29](https://bbs.robomaster.com/article/1884440)</sup> | Large capacitor buffer: twenty 10 F cells held 19 V; 1 to 3 mF barely helped<sup>[29](https://bbs.robomaster.com/article/1884440)</sup> |
| Hip chain loosens, legs shake<sup>[21](https://bbs.robomaster.com/wiki/20223328/804663)</sup> | Wedge blocks that tension the chain<sup>[21](https://bbs.robomaster.com/wiki/20223328/804663) [24](https://bbs.robomaster.com/article/803656)</sup> |
| Hip center shaft breaks | Crossed roller bearings, so the shaft does not take impacts alone<sup>[33](https://bbs.robomaster.com/article/1969888)</sup> |
| Split-plate hip breaks | One-piece 6061 aluminum hip<sup>[28](https://bbs.robomaster.com/wiki/104016864/2146876)</sup> |
| Knee loosens, legs splay<sup>[34](https://bbs.robomaster.com/article/54960)</sup> | Bicycle headset, about 25 yuan, plus one machined cylinder<sup>[34](https://bbs.robomaster.com/article/54960)</sup> |
| Wheel gear teeth chip | Steel gears, bearings at both ends<sup>[2](https://bbs.robomaster.com/wiki/21898602/837437) [23](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)</sup> |
| Front guide-wheel plate cracks | 4 mm carbon plate, not 3 mm<sup>[23](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)</sup> |
| Gimbal blocks self-righting | Shorter gimbal, wider body<sup>[23](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)</sup> |

**Safety:** a capacitor buffer still holds energy after power is cut, about 576 J in this design<sup>[29](https://bbs.robomaster.com/article/1884440)</sup>. Add a cutoff board so the referee system can still stop the motors.

## Test before matches

- **Side hit:** one team sized its hip for a 3 m/s collision, about 700 N and 280 N·m<sup>[35](https://bbs.robomaster.com/article/803691)</sup>. To check yours, strike the end of the fitted thigh<sup>[35](https://bbs.robomaster.com/article/803691)</sup>.
- **Worst cases:** repeat each 3 to 5 times, then inspect the frame and plates<sup>[36](https://bbs.robomaster.com/wiki/49406239/1942858)</sup>.
- **Battery:** test with a worn one; it stopped one rig from retracting its legs<sup>[37](https://bbs.robomaster.com/article/1936347)</sup>.
- **Field:** drive on realistic terrain. SKY Team (Hefei University of Technology) blamed 2026 losses of control on too little of it<sup>[38](https://bbs.robomaster.com/article/1894635)</sup>.
- **Screws:** check linkage screws after every match. One loosened in 2026 and the link broke<sup>[39](https://bbs.robomaster.com/article/1883510)</sup>.

## Read next

- **[HKUST ENTERPRIZE Serial-Leg Wheel-Legged Infantry Design (RM2026)](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf)** `EN`: Start here: in English, a full serial-leg design with real failures, fixes and materials.
- **[RM2026 desktop wheel-legged robot for control practice](https://bbs.robomaster.com/article/815703)**: Low-cost desktop leg robot for practicing control before a full build.
- **[SCUT South China Tiger Wheel-Legged Infantry Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803656)**: Link lengths, chain tensioning and gas spring test results from a 2025 serial-leg robot.
- **[SJTU Jiaolong: Serial-Leg Balancing Infantry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803691)**: Full serial-leg reasoning, with failures and fixes across several versions of SJTU's robot.
- **[Wheel-legged knee joint built from a bicycle headset](https://bbs.robomaster.com/article/54960)**: How to build a stiff, cheap knee joint from a bicycle headset.
- **[Xi'an Jiaotong University Duxing: RM2026 joint motor buffer capacitor and controller](https://bbs.robomaster.com/article/1884440)**: Explains hip motor voltage dropouts, with a tested capacitor buffer and the cutoff board it needs.

<details><summary>Sources (39)</summary>

1. [Wheel-legged infantry design choices: serial vs parallel leg (Triple i, 2026)](https://bbs.robomaster.com/wiki/24969388/1133568), Triple i (Civil Aviation University of China and Tiangong University), 2026
2. [Infantry design options: serial-leg vs parallel-leg wheel-legged chassis](https://bbs.robomaster.com/wiki/21898602/837437), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026
3. [RM2026 wheel-legged infantry: reinforcement learning policy deployment on STM32](https://github.com/chushanxiaodaoshi/XYEGA_RM2026_WheelLeg_Infatry_RLdeploy), Xingyun EGA (Fudan University), 2026
4. [Swerve infantry design and test results, RMUC 2026 mid-season](https://bbs.robomaster.com/wiki/29877349/1358175), Cangqiong (Hefei University of Technology), 2026
5. [RM2026 desktop wheel-legged robot for control practice](https://bbs.robomaster.com/article/815703), SKY Team (Hefei University of Technology), 2026
6. [Taurus RM2026 handover report from a top-16 team](https://bbs.robomaster.com/article/1969879), Taurus (South China Agricultural University), 2026
7. [RM2026 infantry design options: four-wheel vs serial wheel-legged chassis](https://bbs.robomaster.com/wiki/29210720/1314208), IMCA (Wuyi University, Guangdong), 2026
8. [Serial-leg vs parallel-leg balancing infantry: design selection](https://bbs.robomaster.com/wiki/22992148/850069), Horizon (North China University of Science and Technology), 2026
9. [Wheel-legged and tunnel infantry design plan with MPC and LQR control](https://bbs.robomaster.com/wiki/78984133/1975156), Qiqi (Shandong University of Technology), 2027
10. [HERO 2027 infantry technical design and parts selection](https://bbs.robomaster.com/wiki/86243714/1988277), HERO (Harbin Institute of Technology, Weihai), 2027
11. [HERO 2026 infantry design choices: serial-leg versus parallel-leg balancing chassis](https://bbs.robomaster.com/wiki/29222608/1315531), HERO (Harbin Institute of Technology, Weihai), 2026
12. [Wheel-Legged Robot Control Theory Handbook: LQR and VMC (unverified draft)](https://github.com/jeffrey070318/infantry_balance_test), 2026
13. [Fudan EGA wheel-legged infantry design comparison, RMUC 2026](https://bbs.robomaster.com/wiki/28708500/1263733), Xingyun (Nebula) EGA (Fudan University), 2026
14. [Infantry design comparison: wheel-legged vs large two-wheel balancing chassis](https://bbs.robomaster.com/wiki/24232688/862211), AIM (University of Nottingham Ningbo China), 2026
15. [RPS captain's management case study: goals, planning, quality, people, cost (RM AWARD 2025)](https://bbs.robomaster.com/wiki/91166/1884426), RPS / RoboPioneers (China University of Petroleum, East China), 2025
16. [Survey of stair-climbing and wheel-legged designs for a 2026 hero](https://bbs.robomaster.com/wiki/49406239/1942867), RPS (China University of Petroleum, East China), 2026
17. [Small team survival handbook: season timeline on a low budget](https://bbs.robomaster.com/article/759789), 2025
18. [Planned vs achieved technical goals for the 2025 season](https://bbs.robomaster.com/wiki/20735577/812585), South China Tiger (South China University of Technology), 2025
19. [SJTU Jiaolong: Serial-Leg Balancing Infantry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/803691), 2025
20. [RMUC 2027 rule changes and what they mean for robot priorities](https://bbs.robomaster.com/wiki/104148053/2155910), Beijilong joint team (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
21. [RPS serial-leg mechanical design with chain drive](https://bbs.robomaster.com/wiki/20223328/804663), RPS (China University of Petroleum, East China), 2025
22. [SPR wheel-legged infantry firmware with MATLAB files and working notes](https://bbs.robomaster.com/article/1884251), SPR (China University of Petroleum, Beijing), 2026
23. [HKUST ENTERPRIZE Serial-Leg Wheel-Legged Infantry Design (RM2026)](../translations/mechanical/balance-infantry/hkust-serial-leg-infantry-2026/hkust-serial-leg-infantry-2026.pdf), ENTERPRIZE, 2026
24. [SCUT South China Tiger Wheel-Legged Infantry Mechanical Design Report (RM2025)](https://bbs.robomaster.com/article/803656), 2025
25. [HKUST ENTERPRIZE Wheel-Legged Balancing Infantry Technical Report (RM2024)](https://bbs.robomaster.com/article/20424), 2024
26. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
27. [RM2026 one board design for supercapacitor and joint-motor buffer capacitor control](https://bbs.robomaster.com/article/1936347), Hello World (Zhejiang University), 2026
28. [Tunnel-crossing infantry design for RMUC 2027 (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2146876), Cangqiong (Hefei University of Technology), 2027
29. [Xi'an Jiaotong University Duxing: RM2026 joint motor buffer capacitor and controller](https://bbs.robomaster.com/article/1884440), 2026
30. [Supercapacitor buffering for leg joint motors: three topologies compared](https://bbs.robomaster.com/article/1889614), ENTERPRIZE (Hong Kong University of Science and Technology), 2026
31. [HKUST ENTERPRIZE Serial-Leg Balance Infantry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/764738), 2025
32. [Team Knowledge Handover Analysis, Beijing Institute of Technology DreamChaser (RM2026)](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf), DreamChaser, 2026
33. [RM2026 team succession case studies: retention, recruiting and training](https://bbs.robomaster.com/article/1969888), SuperPower (Tongji University), 2026
34. [Wheel-legged knee joint built from a bicycle headset](https://bbs.robomaster.com/article/54960), ACE (Dongguan University of Technology), 2025
35. [SJTU Jiaolong: Structural Part Design Workflow and Lessons (RM2025)](https://bbs.robomaster.com/article/803691), 2025
36. [RM2026 hero test log: feeder, chassis strength and gas springs](https://bbs.robomaster.com/wiki/49406239/1942858), RPS (China University of Petroleum, East China), 2026
37. [Zhejiang University Hello World Team RM2026 Buffer Capacitor Control Design](https://bbs.robomaster.com/article/1936347), Hello World, 2026
38. [2026 Season Review and 2027 Season Kickoff Meeting (Cangqiong)](https://bbs.robomaster.com/article/1894635), SKY Team, 2026
39. [RM2026 offset parallel wheel-legged robot firmware (hero and sentry)](https://bbs.robomaster.com/article/1883510), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026

</details>

<sub>Written from 478 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
