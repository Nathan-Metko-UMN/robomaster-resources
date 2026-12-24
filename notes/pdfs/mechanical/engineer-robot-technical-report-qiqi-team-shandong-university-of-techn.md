# Engineer robot technical report, Qiqi team, Shandong University of Technology, RM2024

<!-- source: https://bbs.robomaster.com/article/9670 -->
<!-- section: mechanical/engineer -->
<!-- about: RM2024 engineer robot report covering a six-axis arm that overheated and was replaced, suction cup fixes, a custom controller, arm kinematics and honest match results. -->

Technical report (June 2024) by the Qiqi team of Shandong University of Technology on its RMUC 2024 engineer: a six-axis arm, silver ore lift and teaching-style custom controller. That robot never played; pages 68-70 cover the five-axis replacement that did. Ore rules are those of 2024.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202406/27/152756tuy8xa58vqnvy2xy.attach/%E5%B1%B1%E4%B8%9C%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E9%BD%90%E5%A5%87%E6%88%98%E9%98%9F%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9670) · 71 pages · Qiqi, Shandong University of Technology · 2024

## Key points

- Planned robot: 32 kg, 596 x 598 x 596 mm, mecanum chassis, 2.5 m/s top speed. It uses six RM3508, two RM2006 and four Unitree A1 joint motors, plus three vacuum pumps.
- Main failure: the Pitch1 joint motor lacked torque, overheated and tripped its protection. The team admits it did not calculate the load properly. A tension spring at the arm base made easier level 4 exchanges possible without cutting out.
- The six-axis arm was dropped after the complete-form review. Besides motor heat, the kinematics solution never worked well enough (page 69, despite the success claimed on page 58) and the 3.01 kg custom controller was too heavy to steer the arm well. The new arm's controller never got past drawings.
- Match result with the five-axis arm on a gantry lift, over three regional matches: 8 gold ores and no silver ores collected, 5 exchanged (four level 3, one level 4) for 1414 coins. Exchange took about 15 s at level 3 and 22 s at level 4.
- Collecting ore was the weak point, often close to 1 minute each. Play in the new lift kept the arm from sitting level, while ore must be pulled straight up out of a tight, high-friction slot. The silver ore lift no longer fit.
- Suction cup fix: a soft bellows cup lets ore tilt and leak air. A rigid support frame partway along the cup's compression travel gives the ore a hard surface to press on, and it then stayed attached through bumps and sudden stops.
- Arm structure: Link1 uses two 5 mm carbon fiber plates and extends on drawer slides with a 3508-driven lead screw. Joint2 has 6 mm carbon fiber plates, with the motor held on both end faces and a bearing on the far side.
- The wrist is a differential driven by two 2006 motors, reduced 1:2 by timing belt and then 9:26 by gears. 3D-printed gears and pulleys were strong enough in testing. A microswitch at the pitch limit sets the zero at power-on.
- Chassis: a cross-shaped plate is sandwiched between stacked aluminum tubes and bolted, so screw holes do not stretch and let tubes shift. A 35.57 degree suspension transmission angle lowered the arm mount to 127.85 mm.
- Arm wiring broke often because the joint motor plugs stick out past the mounting face. Rewiring with more fixing points cured it. Across the telescoping link, wires are wound around a coiled air hose so they stretch with it.
- Electronics: an A board handles inputs, pumps and most motors, while a C board mainly runs the four A1 joints and the arm math. The custom controller has its own STM32F407ZET6 board with RS232, two UART and two CAN ports.
- Team advice: improve a proven design instead of starting over, do not build mechanisms your embedded control group cannot program, and shorten CAD, machining and assembly to leave time for tuning and changes.

## Where to look

| Pages | Topic |
|---|---|
| 5-10 | Comparison of other schools' ore grippers, arms and custom controllers |
| 11-13 | Functions, target numbers and core parameters |
| 14-18 | Chassis, suspension, frame and board layout |
| 19-23 | Six-axis arm, joint by joint, and differential wrist |
| 24-26 | Silver ore lift and suction cup support frame |
| 27-29 | Custom controller mechanics |
| 30-34 | Power and communication diagrams, controller board |
| 35-40 | Firmware structure on the A and C boards |
| 41-43 | Fuzzy PID |
| 44-55 | Arm kinematics, Jacobian and quintic trajectory planning |
| 56-58 | MATLAB arm model and simulation |
| 59-62 | LiDAR navigation overview: A*, TEB, FAST-LIO2 (kept as technical reserve) |
| 63 | Operator UI: modes, joint status, ore count |
| 64-65 | Test log, version history and problem fixes |
| 68-70 | Redesigned robot, match results and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
