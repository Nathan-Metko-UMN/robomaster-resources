# DynamicX (Guangdong University of Technology) 2022 Engineer Robot Mechanical Design Report

<!-- source: https://bbs.robomaster.com/article/9114 -->
<!-- section: mechanical/engineer -->
<!-- about: DynamicX's 2022 engineer robot: suction-cup arm on a swerve chassis, with joint parameters, transmission choices, a problem-fix log and admitted failures. -->

Mechanical write-up of the 2022 engineer robot by team DynamicX, dated October 2022: a multi-axis arm with suction cups on a swerve chassis. It is built around the 2022 rules for ore, the exchange station and robot size, so check current rules before copying dimensions.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/05/151742hvfozzfovgdkfufe.attach/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A_2022%E5%B9%BF%E4%B8%9C%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9114) · 24 pages · DynamicX, Guangdong University of Technology · 2022

## Key points

- Size and speed: 31.2 kg with referee system, 590 x 590 x 595 mm folded, 918 x 995 x 995 mm extended, center of gravity at 216 mm. Listed speed is 4.76 m/s and 16.2 rad/s.
- Arm layout: sliding joints for lift, fore-aft and sideways travel, then three rotating joints at the end. The fore-aft reach is built from two stages (Joint2 and Joint3), so the report counts seven joints for six degrees of freedom.
- Lift: chain drive with M3508 motors re-geared to 1:51 (8.05 N m continuous). Constant-force springs cancel the arm's weight, so it hovers at any height with no motor force.
- Sideways axis: a gear between two racks, one on each aluminum tube, doubles the stroke. The fore-aft axis combines chain with gear and rack; the team lists gear wear, backlash that upsets calibration, chains working loose and high weight as its faults.
- End joints are direct-drive M3508s: 1:51 on the first two, 1:19 on the last. Crossed roller and angular contact bearings take the radial and axial loads so the motor shaft does not. The 1:51 gearing adds noticeable static play.
- Suction cups, an idea credited to Northeastern University's 2021 engineer, were chosen over a claw, which must reach the ore's sides and so loses catch height. Two 50 mm silicone cups sit on springs for longer contact; two carbon fiber plates were added after held ore tipped forward and shook.
- Swerve was chosen over mecanum because mecanum wheels waste force on the larger bumpy road areas of 2022, and engineers had no chassis power limit. The wheel module follows Northeastern University's swerve infantry, with a smaller, lighter, faster reducer.
- Frame lesson: 3D-printed nut inserts inside aluminum tubes wear out with repeated disassembly, and the nuts then spin. They switched to 2 mm carbon fiber plates with rivet nuts inside the main beams.
- Ore bin: holds two ores between 135 degree walls lined with bearings, with PTFE tape on the floor. An earlier version jammed ore and hit the arm's cable chain.
- Other fixes: carbon and plastic lift parts became aluminum tube with linear rails; a lead screw became a chain; a sagging tape-measure rescue card arm became rack and pinion; the drag-rescue claw became one 7 mm carbon fiber plate.
- Admitted failures: weak suction cost them one ore, and late repairs left no time to test and catch it. The robot was top-heavy and unsteady under hard acceleration, and the overloaded lift axis had to be slowed to limit motor heating.
- Their advice: move components from the arm to the chassis, use higher reduction or more spring force on the lift, check every function before the event, and give operators the UI alignment lines early. Theirs were drawn at the venue.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Requirements, rule conflicts and arm reach analysis |
| 4-5 | Why swerve and suction cups; match role |
| 6 | Function definition chart |
| 7-9 | Robot, link and joint parameters |
| 10-12 | Lift, fore-aft and sideways axes |
| 12-14 | Three rotating end joints and bearing layout |
| 15 | Suction cups, gimbal and main frame |
| 15-17 | Rescue mechanisms, protective frame, tube joints |
| 18 | Swerve wheel module and ore bin |
| 19-20 | Machining choices: 2D routing, 3D printing, milling, turning |
| 21-22 | Version history and problem-fix table |
| 23 | Results, failures and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
