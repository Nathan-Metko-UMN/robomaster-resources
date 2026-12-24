# Tongji University Team 1: RoboMasters 2015 technical report (all robots)

<!-- source: https://bbs.robomaster.com/article/946 -->
<!-- section: team-admin/knowledge -->
<!-- about: Tongji Team 1's 2015 report on its sentry, shooter robot, pneumatic golf-ball launcher and supply station, with failures and fixes. -->

First-year report by Tongji University Team 1, dated July 2015, on its sentry, 17 mm shooter robot, golf-ball gunner robot and ammo supply station: mechanics, control, pneumatics and vision. It is old; the robot classes, pole-climbing sentry and golf-ball ammo belong to the 2015 rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201508/28/105004unwmx8vnawnhhnx8.attach/%E4%BC%98%E7%A7%80%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%20%E5%90%8C%E6%B5%8E%E4%B8%80%E9%98%9F%20%E5%90%8C%E6%B5%8E%E5%A4%A7%E5%AD%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/946) · 59 pages · Tongji University Team 1 · 2015

## Key points

- Pneumatic golf-ball launcher: the team judged friction wheels too weak (about 2 m range) and used a 43 mm bore barrel, 12 V 120 W pump, 0.3 L tank, safety valve set to 0.6 MPa and a diaphragm solenoid valve. It reached 12 m against a 15 m design target.
- Tank sizing is worked through: 15 m at 45 degrees needs about 12.1 m/s. Assuming 65% flight efficiency and 10% pneumatic efficiency gives 5.2 J and a minimum volume of 0.22 L. The team blames its loose, off-the-shelf layout for lost efficiency.
- One-key reload on the gunner robot: the pump runs 8 s, the barrel rises to 65 degrees, a stepper turns 120 degrees to drop one ball, then the barrel returns. The team admits reloading was too slow and aiming was poor because this robot had no camera view.
- The sentry had to climb a 90 mm pole, 2 m high. Version 3 uses 3 mm aluminum, servo clamp arms and a steel pawl on the gear so it cannot slide back. The off-center motor twisted it 180 degrees over 1.5 m; listed parts total 1073.2 (currency not stated).
- Chassis fixes to the official model: axles lengthened 5 mm per side to clear the body shell, and 85 mm shock absorbers instead of about 100 mm so hanging wheels do not push the motors into the sheet metal. Stock springs were too soft and were replaced.
- 3D printing lessons: resin (SLA) parts were precise but brittle, while PLA was tougher and cheaper. Printed couplings and most chassis supports broke in practice and became metal couplings and 50 mm copper standoffs. Only about 50% of planned prints were kept.
- Friction wheel problems: silicone rings flew off at high speed, and AB glue does not bond to silicone. The team built glue ridges on the motor on both sides of the ring to hold it. Motor heat also warped the PLA friction wheel frame.
- Shooter robot changes: magazine raised from about 50 to 100 projectiles, gimbal yaw locked with screws, and an aluminum bar added at the muzzle as a counterweight. Balance was found by trial and error; the team recommends a static analysis next time.
- Supply station: projectiles jammed in a plain funnel, so the team made one whose outlet changes shape at constant area. It then switched to PVC tubes with motor-driven feeder wheels started by a bump switch. The switch was too small to hit reliably in a match.
- Electronics: STM32F407 main and gimbal boards with STM32F103 motor boards on CAN for the shooter robot, Arduino Mega 2560 for the sentry and Uno for the supply station. Connectors worked loose, so XT60 and Molex were planned as replacements.
- Vision used color-difference histograms and an SVM on 80 x 80 pixel blocks to find enemy robots, sending positions over Bluetooth. It was never used in a match, because the car bodies changed from solid color to color stickers and time ran out.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Robot priorities and schedule |
| 6-13 | Sentry: three pole-climbing designs and cost |
| 14-18 | Shared chassis: changes, parts, problems |
| 18-23 | 17 mm shooter mechanism and fixes |
| 23-28 | Golf-ball launcher mechanics |
| 29-32 | Ammo supply station designs |
| 33-41 | 3D printing: PLA versus SLA, part-by-part results |
| 42-44 | Sentry control |
| 44-47 | Shooter robot control and key bindings |
| 47-49 | Gunner robot control and one-key reload |
| 49-50 | Supply station control |
| 51-55 | Pneumatic launcher design and calculations |
| 56-58 | Vision algorithm and results |
| 59 | Team conclusions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
