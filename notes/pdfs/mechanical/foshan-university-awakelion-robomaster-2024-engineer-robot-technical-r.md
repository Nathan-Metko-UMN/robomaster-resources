# Foshan University Awakelion: RoboMaster 2024 Engineer Robot Technical Report

<!-- source: https://bbs.robomaster.com/article/9677 -->
<!-- section: mechanical/engineer -->
<!-- about: Report on a 2024 engineer robot with a gantry and two small arms, covering design, custom controller, code, test failures and an honest match review. -->

52-page technical report by the Awakelion team of Foshan University on its RMUC 2024 engineer: a gantry with two small arms, plus custom controller, firmware and navigation. Unusually frank about failures. Dimensions follow the 2024 resource island and exchange rules, so check them against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202406/28/155103g6fwf2hfwdhh2eef.attach/佛山大学%2B醒狮战队%2B技术报告%20.pdf) · [Forum post](https://bbs.robomaster.com/article/9677) · 52 pages · Awakelion, Foshan University · 2024

## Key points

- Two separate suction arms split the work: a simple yaw/pitch arm on a slide takes gold ore from the resource island, and a small 3-axis arm on a lift and extension does the ore exchange. A 6-axis arm was rejected for cost, motor load and the team's limited experience.
- Core figures: 32.15 kg, 589 x 592 x 585 mm folded and 1190 x 592 x 1070 mm extended, with eight 3508 motors, three 2006 motors and three 20 kg servos. The chassis frame is 20 x 20 x 2 mm aluminum square tube on four independently sprung mecanum wheels.
- The lift is a lead screw plus a timing belt on a moving pulley, so 1 mm of screw travel gives 2 mm at the top. A self-locking trapezoidal screw stops the upper structure from dropping when the robot is killed and loses power.
- The extension needed about 549 mm of reach for the hardest exchange pose. A two-stage design covers it: a 500 mm drawer slide plus a short linear rail, driven by rack and pinion and a timing belt. The racks bent, and the drawer slides were badly damaged when the gantry splayed outward.
- Roller carriages on the lift had too much play and the front sagged. Linear rails, an extra rail on each side and triangulated fiberglass plates between the tubes stiffened it, but the match review still lists loose tube joints and a forward lean.
- Worm gears on the exchange arm's pitch axis stop sag under load. The torque broke the 3D-printed motor mounts until they were reinforced, and the worm, held on one side only, wore and skipped teeth. This was never fully fixed.
- The second exchange arm gave up level-5 exchange so it could pass ore between arms with the QR code facing correctly. In matches it exchanged level-4 ore at about 30 s each, but passing and storing ore still failed: the pickup arm's extension skipped teeth and the exchange arm's pitch axis lost its level position.
- The custom controller is a small copy of the arm with AS5600 magnetic encoders on 28 mm round boards. Six encoders share one software I2C clock with separate data lines. An IMU version was smaller but drifted. In matches, delay and lost packets made the controller a hindrance.
- Suction fixes: nitrile cups with printed supports replaced silicone cups to cut sag, and a second solenoid valve with rerouted air lines gave instant grip and release. Suction was still too weak in matches, and ore fell off when the robot shook.
- Match failures: preset pickup motions collided with the field, the video link view was partly blocked, riveted corner joints were too weak, and a chassis leg broke. Small-island ore needed a slower two-step grab, which had a clearly higher success rate.
- Lessons for next season: plan the video link position first, shorten the build to leave time for embedded control tuning, make accurate field props early, and use an arm for ore pickup because this gantry suited the 2024 ore channels poorly.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Review of other teams' engineers and choice of concept |
| 7-8 | Core parameters and requirements table |
| 8-10 | Chassis, suspension spring choice, battery retainer |
| 10-12 | Two-stage lift |
| 12-13 | Two-stage extension and ore pickup arm |
| 14-15 | Exchange arm: 3-axis versus 6-axis, sag fixes |
| 15-17 | Custom controller mechanical design |
| 17-19 | Wiring diagram, AS5600 encoder board, distribution board |
| 20-23 | Firmware structure, motor homing, encoder and IMU controllers |
| 23-26 | ROS1 navigation with Mid-360 LiDAR and Point-LIO |
| 26-32 | Behavior tree decision code |
| 33-39 | Test records: extension, lift, suspension, pickup arm |
| 40-42 | Exchange arm versions and failures |
| 43-45 | Version history and problem-fix table |
| 46-47 | Reference links to other teams' open-source posts |
| 47-51 | Match performance review and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
