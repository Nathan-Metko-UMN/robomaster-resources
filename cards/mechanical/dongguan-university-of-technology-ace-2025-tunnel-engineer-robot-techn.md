# Dongguan University of Technology ACE: 2025 tunnel engineer robot technical report

<!-- source: https://bbs.robomaster.com/article/761042 -->
<!-- section: mechanical/engineer -->
<!-- about: Report on ACE's 26.6 kg tunnel-size 2025 engineer with swerve chassis, two pickup gantries and a six-axis arm, including match results and failures. -->

Technical report by team ACE (Dongguan University of Technology) on its RMUC 2025 engineer: a small swerve robot that fits the highland tunnel and splits ore pickup and ore exchange between two gantries and a six-axis arm. It relies on 2025 ore and field rules, so check them against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fcfc4c5e74694a28a671c9e1bceb328d1754993674569/RM2025-%E4%B8%9C%E8%8E%9E%E7%90%86%E5%B7%A5%E5%AD%A6%E9%99%A2-ACE-%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/761042) · 61 pages · ACE, Dongguan University of Technology · 2025

## Key points

- Size and mass: 26.6 kg with the referee system, 570 x 502 x 447 mm at start, 1199 x 1101 x 1087 mm extended. It holds up to 3 ores. It is sized for the 550 x 450 mm highland tunnel, but in matches it mostly took the longer, easier highway tunnel.
- Two front gantries (333 mm reach, 181 mm lift, pitch joint at the end) pick and store ore; a separate arm only does the exchange. Silver ores sit 270 mm apart, so both gantries take two at once. Gold is taken one at a time, because taking two at once would need about 960 mm of travel.
- Step-climbing chassis were rejected as too risky for little time saved. A lift plus SCARA arm was built as a test vehicle, then dropped because it was heavy, had a high center of mass and could tip over.
- Swerve module: 1.3 kg, GM6020 direct-drive steering, M3508 with a 268:17 gearbox, 105 mm wheel on a single 10 mm aluminum cantilever for quick swaps. It survived dozens of full-speed drops off the highland step.
- Arm: based on Shanghai Jiao Tong University's open-source 2024 design, with a DM8006 yaw, two DM8009P pitch joints and three DM4310 wrist joints. The J5 timing belt skipped and later snapped as S3M; S5M with an idler fixed it.
- Suction: ZP63HBN double-bellows cups plus a rigid tray that stops the ore rocking and breaking the seal. Official ore was rougher than expected, and silicone glue cured on the cup lip clearly improved grip.
- The positioning (UWB) module had no space left in the design, so the team built a telescoping carbon tube mast: 865 mm extended, 2.6 times its stowed length. Fishing line and a coil spring raise it, an M2006 retracts it, and each move takes about 3 s.
- Electronics: a stacked base board, main controller and port board stay within 100 x 100 mm. Arm current could trip or kill the power management module, so that module only signals a separate MOSFET power board with an emergency stop.
- Automatic exchange was still in testing, so operators used a same-geometry custom controller with torque feedback on two pitch joints. The vision code finds the station from its side; the report admits PnP pose jumps, local optima in the KDL solver and no collision checking.
- Results over 12 games at the Southern Regional, practice match included: 17 gold and 18 silver ores. Without the practice match it averaged 770 economy per game (best 1155), ninth in the region. Exchanges were level 3 and usually took about 10 s; two silver ores could be out 15 s into a match.
- Main lesson: the two-mechanism layout is fast in theory but failed too often. Arm joints cut out, probably from loose cables, a check valve kept suction on during ore handover, and gantry joints slipped after impacts. The authors say a simple single-arm engineer may score more overall.
- Schedule: this version only started in late December 2024 after an earlier plan was scrapped, and the full robot was moving by 21 March 2025. The team blames the late restart for too little practice and stress testing.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Goals, 2024 lessons, comparison of other teams' engineers |
| 8-9 | Core specs, motor list, joint ranges |
| 10-14 | Route choice and layout trade-offs |
| 15-20 | Chassis frame, swerve modules, suspension |
| 20-24 | Ore pickup gantries, suction cups, cable routing |
| 25-30 | Six-axis arm, air slip ring, bolt check |
| 30-33 | Telescoping mast for the positioning module; assembly jigs |
| 34-36 | Custom controller |
| 37-40 | Electronics: stacked boards, main controller, power board |
| 41-47 | Firmware framework, tools, run flow, tests |
| 47-51 | Exchange station vision and inverse kinematics |
| 52 | Operator UI and one-key action groups |
| 53-54 | Version timeline and problem log |
| 57-58 | Match results and planned vs. actual performance |
| 58-59 | Known problems and planned fixes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
