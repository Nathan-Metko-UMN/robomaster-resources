# Wheel-Legged Engineer Robot: Mechanical Report, TRoMaC (Taiyuan Univ. of Technology), 2025

<!-- source: https://bbs.robomaster.com/article/803743 -->
<!-- section: mechanical/engineer -->
<!-- about: TRoMaC's 2025 engineer robot with a six-axis arm and four wheeled legs: specs, joint and leg design, and what failed across three chassis versions. -->

Mechanical design report by team TRoMaC of Taiyuan University of Technology for its RMUC 2025 engineer: a six-axis arm on a chassis with four wheeled legs. It covers arm sizing, leg joints, materials and three chassis versions. Ore and field details follow the 2025 rules, so check them against the current season.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/b2d0a38e788243fbb25fc2b929a2337d1756112071094/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.docx) · [Forum post](https://bbs.robomaster.com/article/803743) · TRoMaC, Taiyuan University of Technology · 2025

## Key points

- Why legs: the 2025 central highland can be reached by a long ramp, a tunnel or steps. The team judged the ramp too slow for the gold ore race and the tunnel too tight for an engineer, so it built a chassis that climbs steps.
- Key specs: 30.2 kg, 590 x 595 x 570 mm folded and 1100 x 595 x 1050 mm extended, 2.5 m/s top speed, 50 degree maximum slope, 240 mm maximum obstacle. The chassis uses eight DM8009P joint motors and four 3508 wheel motors. Design targets: 150 mm thigh, 180 mm shin, at least 150 mm wheel travel.
- Climbing results: V1.0 could not jump even a 100 mm step, so the team switched to crawling up. V1.0 without the arm cut its 200 mm step time from 41 s to 18 s through tuning; V3.0 with carbon fiber legs is reported at 5 s.
- V1.0 failures: 10010b joint motors gave about 15 Nm in practice while the 32 kg robot needed at least 18 Nm at the knee. With the off-center arm mounted, the robot could not even stand. V2.0 moved to DM8009P motors.
- Knee joint lesson: V1.0 used a 10 mm shoulder bolt, flanged bearings and copper washers; the washers crushed and the legs splayed outward. V2.0 used a custom 60 mm flanged shaft; two thin-wall bearings with a printed TPU spacer between them add preload.
- Leg material lesson: slotted fiberglass plate legs resisted bending but twisted easily. V2.0 used a 15 mm 6061 aluminum thigh and a 15 mm carbon fiber shin; V3.0 went to carbon fiber legs, saving almost 40% weight and lowering inertia.
- Shin drive changed twice. V1.0 linkages limited leg travel, so V2.0 used a chain. Chain backlash caused oscillation, and each re-tensioning meant retuning the controls, so V3.0 returned to a linkage with revised lengths and pivots.
- The report is uneven on versions: the main design chapter still describes the chain-driven leg with an aluminum thigh, while the test chapter names the linkage-driven V3.0 as final. Read the iteration chapter before copying the leg.
- Leg layout: the front and rear knees bend in opposite directions for a wide wheelbase and long reach. From V2.0, each leg's two joint motors are stacked, one stator fixed to the other's rotor, which frees space and decouples thigh and shin control.
- Arm: J1 (DM8009) and J2 (DM4340) are direct drive with bearing support on the far side. The upper arm is bent sheet metal with many cutouts and slotted plate reinforcement, chosen over tube and plate to cut parts, screws and weight.
- Arm end: a 3508 drives roll directly; pitch (3508) and the last axis (2006) use 0.6 module gears. A linkage multiplies the angle to turn ore through 135 degrees, so the first three joints move less during ore exchange.
- Arm sizing method: sketch the gold ore, silver ore and exchange poses first, then fix link lengths and hard stops within the size limit. A later revision aimed to pull gold ore out without moving the chassis, to avoid jamming it in the resource island.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
