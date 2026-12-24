# Jilin University TARS_Go: RM2024 Engineer Robot Mechanical Design Notes

<!-- source: https://bbs.robomaster.com/article/20361 -->
<!-- section: mechanical/engineer -->
<!-- about: Design report for Jilin University's 2024 engineer robot, covering its SCARA arm, lift, suction system, motor sizing and known failures. -->

Mechanical design report (August 2024) for TARS_Go's 2024 engineer: a SCARA arm on a sideways slide and two-stage lift. It covers the regional robot only. Ore tunnels, exchange heights and size limits follow 2024 rules, so check them against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/203a4d6a27bc40dc8979eb1907889f30.pdf) · [Forum post](https://bbs.robomaster.com/article/20361) · 26 pages · TARS_Go, Jilin University · 2024

## Key points

- Key figures: 33.57 kg, 598 x 598 x 599 mm folded, 598 x 1185 x 1078 mm extended, 620 mm lift travel, 470 mm sideways travel, five arm joints.
- A SCARA arm was chosen because the 2024 exchange station needed more yaw range than a three-axis gantry with a 4-axis wrist gives. A conventional robot arm was dropped for cost and because its spherical reach uses the size limit poorly.
- The sideways slide was meant to collect three gold ores from one parking position. Testing showed that distance and side offset from the resource island were too hard to judge, so the robot took one ore at a time in matches.
- Arm motors were picked from simulation with a 6 kg arm and 1 kg load: DM-J8006 (20 Nm peak) for joint 1, DM-J6006 (12 Nm) for joint 2, MG4005 (2.5 Nm) for joint 3. Simulated peaks were 8.3, 6.3 and 3.4 Nm, so joint 3 exceeds its motor's listed peak in one case.
- The wrist uses two M2006 motors, timing belts and three bevel gears for pitch and roll. 1 mm module spiral gears in sintered nylon wore, broke and shifted; metal printing only stopped the breakage. The final gears are straight-cut, 1.5 mm module, printed in PLA.
- A 63 mm heavy-duty suction cup is fed by an 80 kPa, 15 L/min vacuum pump, with a calculated grip time of 0.13 s. Ore met high resistance in the tunnel at the event, so the author advises higher vacuum and a larger cup.
- Loosening fixes: threadlocker on motor bolts because the pump shakes the arm, spring washers and paint marks on outer bolts, and thread tape plus a spring washer on the suction cup threads.
- Weak spots admitted: arm tubes bend after collisions, the slide rail mount deforms so the motor sags, the video link lift wobbles because it was added late, and its yaw motor overheated and was replaced by a servo.
- The lift uses two M3508 motors on the middle frame with 04C chains, so the carriage moves twice as far as the middle frame. Electric push rods in the suspension level the body as the arm moves, keeping the suction cup parallel to the ore.
- The ground ore mechanism uses a 1:24 worm drive with about 0.5 degrees of backlash. Its M2006 gearbox was changed from 1:36 to 1:6 by replacing three planet gears with a 3D-printed part, giving about 60 rpm and 3.6 Nm at the output.
- Without vision or a custom controller, the operator exchanged mostly level 3 and 4 ore and never level 5. The robot played 11 regional games with no formal strength or fatigue tests.
- The author blames late-season trouble on conflict between campuses, no fixed embedded control lead, and too many embedded members to give each a clear task. The team still reached the regional top eight.

## Where to look

| Pages | Topic |
|---|---|
| 3 | How 2024 rules shaped the engineer |
| 4-5 | Core specifications and motor list |
| 6-9 | Choice of layout, ore pickup and exchange reach checks |
| 9 | Manufacturing methods |
| 9-12 | Two-axis wrist, bevel gears, suction cup |
| 12-15 | Front three joints, bearings, tip-over load check |
| 15-17 | Arm simulation and motor selection |
| 17 | Sideways slide |
| 18-19 | Two-stage chain lift |
| 19-20 | Video link lift |
| 20-21 | Ground ore mechanism and modified M2006 gearbox |
| 21-23 | Suspension leveling and wheel modules |
| 23 | Vacuum system |
| 24-25 | Team lessons and advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
