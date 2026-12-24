# RM2017 High School Summer Camp Technical Report, Group 1 (Runner-up): Block-Grabbing Infantry

<!-- source: https://bbs.robomaster.com/article/5978 -->
<!-- section: mechanical/infantry -->
<!-- about: High school camp report on an infantry robot with side grippers that lift field blocks for projectiles, covering motor sizing, STM32 PWM control and debugging. -->

Report by Group 1, runner-up at the RoboMaster 2017 high school summer camp, on adding two side grippers to an infantry robot so it could lift field blocks and tip their projectiles into its magazine. It is old, and the task and size limits are specific to that camp.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/28/120306tn2g8i59l3nooll8.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-1%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5978) · 16 pages · RM2017 High School Summer Camp, Group 1 · 2017

## Key points

- Layout: the infantry was about 430 mm wide with a 600 mm limit, and the gaps between blocks were also 600 mm. The team put one folding gripper on each side to take two blocks at once, with an arm lifting each gripper to tip projectiles into the magazine.
- The first gripper pulled its front half with a motor and steel cable. The cable snapped easily and the motor code was never working, so for the final they used a servo-driven front half that swings horizontally.
- Arm motor sizing: raising a block 0.5 m in 0.5 s was estimated at about 35 W and 40 kg-cm. They bought 24 V, 40 W brushless motors with two gearboxes: 295 rpm at 16 kg-cm and 80 rpm at 60 kg-cm (no-load speed, rated maximum torque).
- The final gripper used PDI-HV5932MG-300 digital servos, listed at 17.2 kg-cm at 4.8 V. Tests confirmed they could clamp and lift a block.
- Control ran on an STM32F427 board. Plan one used four motors on PWM plus GPIO direction pins and four PWM servos. That many outputs made tuning and debugging hard, so plan two did the same job with fewer motors.
- Two days of tuning exposed reversed PWM connectors, damaged signal wires and tangled program logic. They checked in a fixed order: control panel output, signal wire, port, then servo, using a multimeter and oscilloscope.
- To spare the chassis battery, the arm motors ran from a separate DJI supply through a custom board with four motor drivers, a step-down module and a ducted fan ESC. It shared ground with the STM32. The ducted fan was kept as a backup for the arm.
- Two analog grayscale sensors followed the white floor line with PID, or squared the robot to the line using a separate proportional term for each side. A limit switch touching the block started the grab, and a key could cancel it.
- To dodge hits, the chassis turned to a new random angle every 8 s while the gimbal aimed independently, an early form of spinning.
- Cheap operator feedback: an LED beside the video link camera lights when the limit switch is pressed, so the operator sees on screen that the robot is in position to grab.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Gripper requirements, motion steps, first and final designs |
| 5 | Motor and servo sizing |
| 8 | PWM and GPIO control plan one |
| 9-10 | Keyboard, servo and motor code |
| 11 | Debugging problems and simplified plan two |
| 12-13 | Separate power, motor driver board, ducted fan backup |
| 13-14 | Limit switch and line-following automation |
| 14 | Independent chassis and gimbal motion |
| 15-16 | LED position indicator for the operator |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
