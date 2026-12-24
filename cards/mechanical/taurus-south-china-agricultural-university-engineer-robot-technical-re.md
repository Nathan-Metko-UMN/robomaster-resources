# Taurus (South China Agricultural University) Engineer Robot Technical Report, RM2021

<!-- source: https://bbs.robomaster.com/article/8452 -->
<!-- section: mechanical/engineer -->
<!-- about: 2021 engineer robot report from Taurus covering a single all-purpose ore gripper, two-stage rack-and-pinion lift, two-ore magazine, custom STM32 boards and FreeRTOS control. -->

Technical report by team Taurus of South China Agricultural University on its 2021 engineer robot, covering mechanics, boards, firmware and operator controls. It targets 2021 rules (ore clamping, rescue, obstacle blocks), and later seasons changed the engineer's tasks.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/24/085118tyc959459nt9crqj.attach/%E5%8D%8E%E5%8D%97%E5%86%9C%E4%B8%9A%E5%A4%A7%E5%AD%A6%20Taurus%20%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8452) · 29 pages · Taurus, South China Agricultural University · 2021

## Key points

- One gripper handles ground, silver and gold ore as well as ore exchange, to save space. Moving obstacle blocks and resupplying 42 mm projectiles were ranked low priority; everything else was treated as required.
- The robot weighs 33.6 kg. It measures 592 x 592 x 590 mm folded and 990 x 592 x 980 mm fully extended.
- The lift is all-electric with two stages, each driven by two 3508 motors. The first concept had three stages (one pneumatic, two electric); the final design dropped one and gave the gripper an extra degree of freedom.
- The lift uses rack and pinion with linear guides, chosen as more compact than lead screws, trolleys or round shafts. It is quick to assemble and still lets the gripper reach ground ore.
- One gear design fits both 3508 and 2006 motors, and one rack design serves both lift and forward extension. The rack accepts cheap standard six-sided nut blocks or costlier, more precise four-hole aluminum blocks.
- Standard pitch-circle gear spacing did not always mesh well, so each lift drive has a shim plate to tune engagement. Extra gears and racks can be added for strength; adding a rack means removing four screws.
- Ore is flipped inside the gripper by two 2006 motors turning timing belt pulleys. The two-ore magazine uses one 2006 and a belt to push ore fully forward or back, and a laser distance sensor updates the ore count.
- Lift end points are adjustable. The design let the extended robot slightly exceed the size limit, then the height was set lower at assembly, so no plates had to be recut. Symmetric hole patterns and one shared gripper plate prevent assembly mistakes.
- The chassis has a double floor that stiffens the frame and hides wiring. Mechanical and embedded members agreed on wire routes, board and ESC positions from a topology diagram during design.
- Electronics stack a team-made STM32F407VET6 core board on robot-specific carrier boards. A second carrier drives four air valve channels; both have 5 V 1 A and 5 V 5 A supplies and two CAN buses.
- Firmware runs on FreeRTOS with a system-level state machine and three states: protection, remote control, and keyboard and mouse. Separate tasks handle chassis, lift, gripper, CAN sending and referee data.
- Every mechanism has a mechanical hard stop, so the operator can press a key to re-zero it if something goes wrong mid-match. Key functions depend on the current mode, and four LEDs give a quick check during the 3-minute setup.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Priorities and choice of gripper, storage and lift |
| 6-7 | Dimensions, weight and actuator list |
| 8-9 | Modules: gripper, magazine, lift, chassis |
| 10 | Shared gear and rack design |
| 11-12 | Adjustable parts and gear mesh tuning |
| 13 | Error-proof assembly |
| 14-15 | Wiring, double floor and ESC placement |
| 16 | Exterior design |
| 17-19 | Core board and carrier boards |
| 20-24 | Firmware structure and logic flowcharts |
| 25-26 | Hard stops, operator UI, key layout, LEDs |
| 27-28 | Debugging tools |
| 29 | Summary |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
