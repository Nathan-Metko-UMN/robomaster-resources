# Shenyang Aerospace University TUP: Engineer Robot Technical Report, RMUC 2023

<!-- source: https://bbs.robomaster.com/article/9402 -->
<!-- section: mechanical/engineer -->
<!-- about: TUP's 2023 engineer robot report: chain lift, differential suction arm, vision ore exchange, a table of failures and fixes, and match lessons. -->

Technical report by team TUP (Shenyang Aerospace University) on its RMUC 2023 engineer: lift, extension, 3-axis suction arm, chassis, operator UI and vision-based ore exchange. It relies on the 2023 ore exchange rules, so check later rulebooks.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202308/19/185138ktzsmyym7dk7k4d6.attach/TUP2023%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9402) · 33 pages · TUP, Shenyang Aerospace University · 2023

## Key points

- The robot weighs 37 kg and folds to 590 x 590 x 590 mm, reaching 590 x 1080 x 970 mm extended. It uses eleven M3508 and four M2006 motors, plus four air cylinders for obstacle blocks and rescue.
- The arm mechanism has 5 degrees of freedom: a two-stage lift (240 + 264.6 mm), a 392.2 mm extension, 270 deg yaw, 180 deg pitch, and roll. Two 40 mm suction cups hold the ore.
- The lift is chain driven by two M3508s through bevel gears. Bearings and an added chain tensioner reduce sag at full height, and the two motors need separate dual-loop PIDs plus a compensation PID to stay in step.
- Pitch and roll share a differential driven by two M2006s through belts (about 1:1.4) and 1:1 spiral bevel gears. PLA gears worked for trials; the final pulley-gear part was metal printed in 6061 aluminum to limit wear and backlash.
- Extension failures: the drawer slides broke and were replaced with EGH15 rails. An open-ended timing belt snapped at its clamp and was replaced with a closed belt and a new clamping method.
- Lift motors lost speed control on a long CAN line with many motors and a wiring error. The listed fix was a lower control frequency.
- Auto exchange finds the station's four corners with a YOLOX network, solves PnP, and uses ROS2 TF to express the pose at the arm tip. Repeated readings are averaged and sent only when the error is small.
- In testing, keyboard and mouse exchange of the hardest ore took about 25 s, and automatic level-3 exchange about 15 s. The fastest first exchange at the event took 42 s, but only as a trial in a game due to be stopped over an operator PC fault.
- Match problems: a crash bent the front bumper into a mecanum wheel. With no sideways axis on the arm, aligning ore relied on chassis strafing, so level-4 exchanges kept failing. In the next match, control tuning and suction problems made the robot drop ore.
- The team blames weak match results mainly on too little operator practice and wants repeated runs on a 1:1 field. It judges vision exchange a poor return on effort and makes a custom controller next season's priority.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Goals and review of other teams' engineers |
| 6-8 | Core specs and joint travel |
| 9-10 | Two-stage chain lift |
| 11 | Extension stage and yaw axis |
| 12-13 | Pitch-roll differential, suction cups |
| 13 | Chassis and wheel modules |
| 14-15 | Manufacturing choices and hardware list |
| 16-18 | Wiring topology, software layers, operator UI |
| 18-20 | Vision-based automatic ore exchange |
| 21-23 | Motor control, differential decoupling, UI math |
| 24 | Test log and version history |
| 25-26 | Problem and fix table |
| 29-31 | Technical review and match performance |
| 32 | Lessons and next-season priorities |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
