# Dinghang Shuangchuang (Henan Univ. of Sci. & Tech.) engineer ore-mining season plan, 2022

<!-- source: https://bbs.robomaster.com/article/9101 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 season plan for an ore-mining engineer robot: two-stage belt lift, air gripper, ore turning by barcode, firmware tasks, schedule and budget. -->

2022 season plan by the Dinghang Shuangchuang team of Henan University of Science and Technology for the single-event engineer ore-mining contest: rules, mechanics, electronics, code, schedule, budget. It is a plan with few test results, and later seasons changed the ore and exchange rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202209/22/213253jrvhdbwpwvpndvhp.attach/（2022赛季）河南科技大学%2B鼎行.双创战队%2B工程采矿%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/9101) · 60 pages · Dinghang Shuangchuang, Henan University of Science and Technology · 2022

## Key points

- Rule changes that drove the design: maximum extended size grew to 1200 x 1200 x 1000 mm, but the ore gripper may still reach only 400 mm past the body. Ores 2 and 4 sit in deeper slots, one ore is tilted 37 degrees and one is upside down, and the barcode must face down at exchange.
- The team reads the official Q&A as allowing extra grippers for ground ore or for exchange, as long as only one mechanism takes ore from the resource islands. They see the exchange arm as free of the 400 mm reach limit.
- Listed robot data: 21 kg, 590 x 570 x 580 mm folded, 990 x 570 x 990 mm extended, approach angle 40 degrees, departure angle 43 degrees.
- The lift has two nested stages of aluminum square tube, like a fire-truck ladder, driven by motors and belts: four motors on stage one, two on stage two. It replaced an air-cylinder lift that was faster but costlier, harder to control and less precise.
- An earlier robot tossed ore from the gripper into the lift. Small angle errors made it miss and upset the later steps, so the new design raises the whole gripper instead.
- Ore is turned inside the robot by a GM6020 turntable for yaw and a pair of side motors on air-cylinder slides for pitch. A GM65 barcode module or a camera (the plan leaves this open) finds the code: turn 180 degrees if it is seen, otherwise turn 90 degrees and check again.
- Electronics: RoboMaster A board (STM32F427), chassis and gimbal motors on CAN1, gripper and lift motors on CAN2, solenoid valves on GPIO, and a Jetson TX2 over serial. The plan also describes a self-made lift motor board over RS485, so the lift wiring is not fully settled.
- The firmware runs six FreeRTOS tasks. The lift task has the highest priority so the body cannot drop during a grab. Motors lock if remote data stops for a set time.
- Budget: about 12,393 yuan for parts, 24,000 yuan for travel for 8 people and 4,000 yuan for operations. The largest part costs are 12 M3508 motors (3,588 yuan) and 12 C620 ESCs (2,868 yuan).
- Check the engineering figures before reuse. The text gives 20 MPa as the cylinder's maximum pressure, and the cylinder model named does not match the bore and rod size chosen from the force table.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Rule changes and technical difficulties |
| 8-9 | Mechanical concept, robot data and three views |
| 10-14 | Gripper, air cylinder and slides |
| 14-15 | Ore turning mechanism |
| 15-17 | Two-stage lift, comparison with the old design, expected faults |
| 17-21 | Main controller choice, hardware diagram, sensors |
| 21-28 | Software structure, FreeRTOS tasks, remote control keys |
| 29-31 | Communication links: DBUS, CAN, GPIO, serial, RS485 |
| 32-35 | Subsystem choices and reasons |
| 35-45 | PID, Kalman filter and test tools |
| 46-47 | Test plan |
| 48-50 | Task split and schedule, October to April |
| 50-54 | Team roles, recruiting, handover, member reviews |
| 54-58 | Budget and sponsorship |
| 58-59 | References and what the team took from each |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
