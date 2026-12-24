# Fujian Agriculture and Forestry University UIDI: RM2020 design report with self-critique

<!-- source: https://bbs.robomaster.com/article/7178 -->
<!-- section: mechanical/chassis -->
<!-- about: RM2020 design report from a rebuilt team: infantry suspension, FEA, coupling sizing, part costs and three gimbal versions, with frank comments on its mistakes. -->

RM2020 design report by UIDI, a newly rebuilt team, mostly about its infantry chassis suspension, coupling and gimbal. It was shared as a "what not to do" example, with margin comments on weak spots and some scores. Dated March 2020, so its targets follow the 2020 season rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202003/22/192314rmetemoee8s7t2oe.attach/%E7%A6%8F%E5%BB%BA%E5%86%9C%E6%9E%97%E5%A4%A7%E5%AD%A6UIDI%E6%88%98%E9%98%9F%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/7178) · 37 pages · UIDI, Fujian Agriculture and Forestry University · 2020

## Key points

- Infantry targets: 200 projectiles without a jam, over 85% hits on small armor within 5 m, over 15 shots/s, over 2.3 m/s on flat ground, under 15 kg without the referee system. The comments admit that some targets were borrowed from other schools; this section scored 9 points.
- Suspension: independent type, chosen over a slanted-arm type for less space and lower cost despite weaker roll behavior. It uses 105 mm all-metal shocks rated for 20-30 kg robots, for a car of about 22 kg. Comments fault the missing selection calculation and say ramp jumps need a check against car weight.
- FEA of the 3 mm FR-4 fiberglass shock mounting plate: 54 N static load, 1 mm mesh, peak stress 42.7 MPa, peak displacement 1.80 mm. The team accepted this, but it is a static case only, and a comment calls the analysis rough.
- M3508 motor bracket: the 2 mm welded sheet steel version cost 35-50 yuan, had poor perpendicularity and was hard to remove. The new one is wire-cut 6061 aluminum with an 8 mm motor face and two M5x10 screws, at 30-45 yuan.
- The wheel coupling was split into a shaft (15-20 yuan) and an end cap (30-45 yuan) press-fitted in a bearing with a circlip. A separate process plan cuts the shaft part from 67.9 to 48 yuan with no center hole, fewer steps and cheaper drilling; it also lists a 45 steel blank instead of 6061 aluminum.
- Coupling choice: a flexible jaw coupling protects the M3508 shaft from impacts that direct drive would pass on. With a work factor of 1.9 the design torque is 8.90 N·m; the 17.79 N·m maximum only just exceeds the 17.43 N·m shock load. They picked size XL0 and warn of possible errors.
- Gimbal version 1 (6020 yaw motor) shook badly while driving. Causes listed: shallow motor threads, 3 mm bent aluminum supports without ribs, high center of mass, small contact area and mecanum wheel vibration.
- Gimbal version 2 adapted Shenzhen University's open-source design with a 6623 motor, 5 mm fiberglass and a direct coupling. It shook less, but did not solve the gimbal breaking off in ramp jumps.
- Gimbal version 3 puts a 120 mm turntable bearing between chassis and gimbal, joined by long nuts, to spread impact and unload the motor shaft. It adds weight, and a reviewer still calls the robot top-heavy and asks for backup plans. The innovation section scored only 4 points.
- Cost habits: thinner or lighter material in non-critical places, square tube with shared fiberglass connectors instead of a machined gimbal bracket, 3D-printed test pieces, screws and tools from 1688 instead of Taobao, and one combined machining order for all robots.
- Lessons admitted: parts designed by feel without strength checks, too little testing and data recording, and weak embedded control and algorithms. The team skipped radar station design and limited its drone to extra vision with no shooter.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Overall needs and target numbers for each robot type |
| 9-12 | Infantry suspension: needs, shock choice, motor bracket drawing |
| 12-15 | Coupling shaft machining steps and cost, before and after |
| 16-19 | FEA of the fiberglass shock mounting plate |
| 20-23 | Design for manufacture: motor bracket and split wheel coupling |
| 24 | Infantry chassis program flowchart |
| 25-28 | Jaw coupling selection calculation |
| 29-31 | Three gimbal versions and the yaw axis problems |
| 32-33 | Cost control, prototypes and purchasing |
| 34-36 | Shell design, materials and carrying the robot |
| 37 | Team reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
