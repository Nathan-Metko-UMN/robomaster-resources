# LIF304 joint team RMUC 2024 season plan (Tiangong University and Tianjin Univ. of Technology)

<!-- source: https://bbs.robomaster.com/article/9551 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2024 season plan by the first-time joint team LIF304 from Tianjin, with robot designs, schedules, budget and frank lessons from 2023. -->

A 54-page season plan from November 2023 by LIF304, a joint team of two Tianjin universities entering RMUC for the first time. It covers every robot type, staffing, budget, publicity and sponsorship. It relies on 2024 rules, which later seasons changed, and it shows plans, not test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202312/06/193811p3oqp7584h0omp79.attach/%E5%A4%A9%E6%B4%A5%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6%E5%A4%A9%E6%B4%A5%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6LIF304%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9551) · 54 pages · LIF304 (Tiangong University and Tianjin University of Technology) · 2024

## Key points

- Planned budget is 108,000 (currency unit not printed in the table, presumably yuan): infantry 13,000, hero 12,000, engineer 17,000, sentry 15,000, drone 7,000, dart 5,000, radar 1,000, operations 3,000, travel 30,000, other 5,000.
- 304 team in 2023: a long-idle infantry was powered up unchecked, and a short from ESC phase wires to the frame burned four M3508/C620 sets and two C boards. It also dropped a balancing infantry chosen before checking the 2023 RMUL rules. Its sentry got only a finished chassis.
- LIF had one member each for mechanical, embedded and vision in 2023, so it built only an infantry. Its feeder anti-jam rod mount was too weak, its single-shot stop deformed, and PID tuning and vision integration ran out of time.
- Swerve infantry: four 100 mm polyurethane-coated wheels with built-in M3508 motors, GM6020 steering, slip rings to the C620 ESCs, and one C board each for chassis and gimbal linked over CAN. Expected problems are weight and tight space for ESCs.
- Mecanum infantry targets: center of gravity under 200 (likely mm), gimbal range beyond 50 degrees up and 25 down, over 90% hits on small armor within 5 m, gimbal response within 150 ms and overshoot within 5%. The adaptive chassis should handle slopes above 17 degrees.
- Hero: M3508 friction wheel motors without gearboxes, 20 m/s preset muzzle speed, 65-round magazine, and a six-sided feeder wheel with corner bearings and a sloped outlet to prevent jams. Pitch uses a linkage-driven GM6020 with a planetary gearbox for more torque and steadier lob shots.
- Engineer: mecanum chassis and a six-axis electric mechanism (lift, sideways, yaw, extend, pitch, roll). Wrist yaw sits before the extension stage to reach the angled gold ore slots. A second TB48S battery feeds some actuators, and the vacuum pump gets a fan.
- Sentry: omni wheels, two 2D lidars at opposite corners, Cartographer mapping, A* global and DWA local planning, with AMCL compared for localization. Another section instead names a Unitree 4D lidar L1 and move_base, so the lidar choice looks unsettled.
- Drone and dart: the drone uses an X8 rotor layout with optical flow for indoor hover and a top magazine feeding straight down. The dart launcher puts encoders on its aiming lead screws and saves pitch and yaw settings to flash memory, so aim can be restored after a battery change.
- Supercapacitor controller: the old synchronous buck design wasted stored energy and let chassis voltage drift. The new bidirectional buck-boost design wires the chassis motors straight to the battery, for steadier voltage and better use of the capacitor energy.
- Radar station: the 2024 plan uses one borrowed camera and laptop because of budget limits. The longer-term idea is YOLOv8 armor detection plus lidar depth, with calibrated camera ranging and a DPT depth model as backup and Deep SORT for tracking.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Team background, goals, planned technical advances |
| 10-11 | Lessons from the 2023 season |
| 11-13 | Analysis of 2024 rule changes |
| 13-16 | Swerve infantry |
| 16-19 | Mecanum infantry |
| 19-21 | Hero |
| 21-25 | Engineer |
| 26-29 | Sentry |
| 29-31 | Drone |
| 31-33 | Dart system |
| 34-35 | Radar station |
| 35-37 | Operator UI and custom controller |
| 37-39 | Shared technology plans, including power control and radar |
| 40-44 | Team roles and headcount |
| 45-48 | 2023 spending review, resources, 2024 budget |
| 49-53 | Publicity and sponsorship plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
