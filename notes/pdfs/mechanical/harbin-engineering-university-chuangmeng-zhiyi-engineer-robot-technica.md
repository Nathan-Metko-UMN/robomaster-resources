# Harbin Engineering University (Chuangmeng Zhiyi) Engineer Robot Technical Report, 2021

<!-- source: https://bbs.robomaster.com/article/8523 -->
<!-- section: mechanical/engineer -->
<!-- about: 2021 engineer robot report from Harbin Engineering University: pneumatic ore gripper, auto-grab, CAN/power board, operator UI and a frame redesign after weld cracks. -->

Technical report on the 2021 engineer robot by Harbin Engineering University's Chuangmeng Zhiyi team, revised after its regional. Covers mechanics, a power/CAN board, control tasks and operator UI. Ore, obstacle block and rescue tasks follow 2021 rules, so check them against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/30/220408yexfmohpmzeijeov.attach/%E5%93%88%E5%B0%94%E6%BB%A8%E5%B7%A5%E7%A8%8B%E5%A4%A7%E5%AD%A6%20%E5%88%9B%E6%A2%A6%E4%B9%8B%E7%BF%BC%E6%88%98%E9%98%9F%202021%20%E5%B7%A5%E7%A8%8B%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8523) · 14 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2021

## Key points

- Robot data: 31 kg, 600 x 600 x 600 mm minimum size, eight 3508 motors, six 2006 motors, 11 air cylinders and six photoelectric sensors.
- Claimed performance: 90% success catching ore in the air at the resource island, about 1.5 s to grab one ore, 4 s for two in a row, 3 s to pick up an obstacle block and 5 s for a small-projectile resupply.
- At the regional, the earlier version's upper structure tilted forward and chassis welds cracked. The team could not guarantee weld strength, so it changed to a frame joined from aluminum square tube and carbon fiber plate.
- The new upper structure ties directly to the wheel modules, and carbon fiber plates link front and rear wheels. With the upper structure fully raised, then fully lowered, it took 10 frontal and 10 25% collision tests in each state, with no obvious deformation.
- Three cylinder groups move the gripper between four working states instead of a motor-driven vertical lift. The team chose this for reliability and reports a week of stress testing with no failures or obvious deformation.
- Rubber bands and rollers combine grabbing and storage in one mechanism. It holds ore and also small projectiles, so the engineer can resupply infantry away from the supply station.
- Auto-grab: the left and right mouse buttons strafe the robot. It grabs when both forward photoelectric sensors see ore and the claw sensors see none. Manual and air-catch modes are chosen by key.
- The custom UI shows a simple robot sketch with cylinder states, the ore mode, and rescue status. It helps operators avoid leaving mechanisms extended. Showing the mode matters because in manual mode the mouse buttons fire the rescue and card cylinders instead of strafing.
- The center board is a 4-layer, 1.6 mm FR-4 PCB with XT30 input, rated 15 A continuous and 30 A peak, and eight parallel GH1.25 2-pin CAN ports. Inner layers are ground and the bottom layer is VCC.
- Rescue uses a compact gear-and-linkage claw that grabs the other robot's bumper. The rescue card extends on a bent PVC plate and one non-rotating cylinder. The video link sits at the highest point, rear center, so no reversing camera is needed.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Design goals: stable, simple, easy to use |
| 3 | Main parameters and task times |
| 4 | Video link position, gripper motion, storage |
| 5 | Rescue card and rescue claw mechanisms |
| 6 | Obstacle block mechanism and gripper claw |
| 7-9 | Hardware topology and center board design |
| 10 | Firmware tasks for chassis and gimbal |
| 11 | Automatic ore grabbing and flowchart |
| 12-13 | Operator UI layout and reasons |
| 14 | Frame redesign and collision tests |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
