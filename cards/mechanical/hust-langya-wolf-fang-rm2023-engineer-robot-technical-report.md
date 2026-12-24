# HUST Langya (Wolf Fang) RM2023 engineer robot technical report

<!-- source: https://bbs.robomaster.com/article/9458 -->
<!-- section: mechanical/engineer -->
<!-- about: HUST's 2023 engineer robot report: 7-joint arm, suction cups, main board, exchange vision, custom controller, practice station and an honest review of match failures. -->

Technical report by the Langya team of Huazhong University of Science and Technology on its RMUC 2023 engineer: arm mechanics, boards, code, vision, custom controller and a frank review. Published August 2023. The design is built around the 2023 ore exchange rules, so check it against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/16/220227ss3b1o2m1zoxf1u1.attach/华中科技大学%2B狼牙%2B技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9458) · 66 pages · Langya (Wolf Fang), Huazhong University of Science and Technology · 2023

## Key points

- The arm has 4 rotary and 3 linear joints: chain lift, rack-and-pinion forward and sideways travel, a large pitch joint geared 1:2 on two M3508 motors, then a direct-drive yaw, pitch and roll wrist (M3508, M3508, M2006).
- The robot weighs 32.1 kg with the referee system, folds to 590 x 590 x 580 mm and extends to 920 x 995 x 995 mm. Listed top speed is 5.12 m/s and climb angle 41 degrees.
- Two 6 kg constant-force springs offset the arm's weight on the lift. Forward travel runs on drawer slides, chosen for low weight and long stroke. Machined gears and carbon fiber racks limit wear and backlash.
- With the arm extended, the robot tipped forward beyond the team's 2 degree limit. The fix was stiffer front suspension springs (2.8 x 24 x 45 against 2.5 x 24 x 45 at the rear) plus the constant-force springs.
- Mid-air ore catches often failed with the first suction cups, which were too long and had no cushioning. The team switched to two 45 mm L-shaped silicone cups with built-in springs, which stay on the ore longer and let the air line exit sideways.
- The in-house main board uses a plug-in STM32F405RGT6, MP2482 24 V to 5 V conversion, CAN, DBUS, a TF card for logs, and MOSFET or transistor switches for pumps and valves. Check the MOSFET comparison against datasheets: its polarity entries contradict the text.
- Exchange vision crops the station using depth limits, thresholds the corner lights, fits the triangle inside each L-shaped light and runs solvePnP on the visible corners. A second method uses RealSense D435 depth plus one reliable corner. DenseFusion was still in development.
- Lights on the station's own arm were sometimes mistaken for corner lights. The proposed cure weights each contour by how well it fits the expected layout, and solves only with two front lights or a side light visible.
- The team built a practice exchange station from an off-the-shelf 6-axis arm with STM32 control. It moves to random poses by difficulty level and sends its true pose over Bluetooth, so vision errors can be measured.
- The custom controller is a three-encoder copy of the wrist joints. Low-pass filtering smooths hand shake, and data reaches the robot through the referee system. The team says its third version clearly sped up exchange.
- Match results: all level 4 and most level 5 exchanges worked, but small resource island pickup was slow, the large island function failed and taking ore from storage was slow. In one match the robot could not move at all.
- The team blames a late first robot, too little testing, a cost-driven controller choice, poor division of work and ignoring known regional faults before nationals. Its advice: fix faults at once, keep backup designs and test stability in harsh conditions.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | 2023 rule changes and comparison of other teams' engineers |
| 8-10 | Function priorities and core specifications |
| 11-14 | Arm joints, drives and suction cups |
| 14-16 | Chassis, mecanum wheels, suspension, rescue claw, camera gimbal |
| 17-18 | Referee system mounting and manufacturing choices |
| 19-26 | Main board schematics, tests and part selection |
| 27-33 | MATLAB simulation, firmware structure, safety functions, tests |
| 33-37 | Vision flow and RealSense D435 depth camera |
| 37-42 | General image processing background (skippable) |
| 42-47 | Exchange station detection and pose solving |
| 47-50 | Ore detection, false detections, DenseFusion plan |
| 51-52 | Self-built practice exchange station |
| 52-56 | Qt debugging program and serial protocol |
| 57-58 | Custom controller |
| 59-63 | Schedule, test records, versions and fixes |
| 63-64 | Team member roles and references |
| 64-65 | Match performance and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
