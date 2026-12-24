# RM2017 High School Summer Camp, Group 2: report on an infantry robot with a pickup arm

<!-- source: https://bbs.robomaster.com/article/5980 -->
<!-- section: mechanical/infantry -->
<!-- about: High school camp report on adding a pneumatic gripper arm to an infantry robot, with useful lessons on CAN wiring, solenoid valve power and arm PID. -->

Report by a high school group at the 2017 RoboMaster summer camp. In about two weeks they added a front arm to a stock infantry robot to grab obstacle blocks and tip the projectiles inside into its magazine, then fought 2v2. The camp rules and the RM3510/820 ESC hardware are old.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/28/125727fgd120gkdy2kw1yc.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-2%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5980) · 18 pages · RM2017 High School Summer Camp, Group 2 · 2017

## Key points

- The arm grips a block at the front and swings it up and over to pour projectiles into the magazine. Front pickup was chosen because the operator can see the grip on the video link, so no extra sensors or rotating camera were needed. A ducted-fan suction idea was dropped over size limits and clutter.
- The gripper uses an air cylinder (listed as 125 stroke, no unit given) instead of a servo: lighter in total, and it only needs open and closed. It went from a linkage to steel-shaft guides to industrial linear rails, getting lower and faster each time. Air leaks were the main weakness.
- Gripper plus block weighed up to 0.8 kg on a 35 cm arm, so one RM3510 motor with a 1:27 gearbox drives the lift. A single motor avoided synchronizing two. The arm was changed from extruded profile to carbon fiber plate to save weight.
- The solenoid valve is rated 24 V. Switching it directly from the switch board burned out that board's 24 V circuit after a few uses; the supply measured about 25 V and was unstable. The fix was a relay driven by the board's 5 V output, with the valve fed from main controller power.
- The arm ESC did not respond when plugged into the switch board's CAN port, but worked directly on the main controller's CAN2. With only CAN2 free, they soldered the ESC and switch board CAN wires in parallel onto one cable to CAN2.
- Constant motor current made the arm speed up as it rose and throw projectiles out. PID plus a limit switch was preferred, but there was no room for the switch, so they used encoder position and speed loops only.
- To limit arm speed without losing torque, the code moves the target angle by 0.2 per loop while a key is held. Keys select stop angles of -88, -93, -98 and -125, the last one parking the arm clear of the shooter. The code is printed in the report.
- To stay within the height limit yet stop projectiles escaping, they tried a magazine guard of dense broom bristles that the arm can push through (works, but tedious to make) and a flexible clear-tape film (poorly fixed, so it shifted angle and worked badly).
- Reported result: about 10 s from start to the first block, at least 50% of its projectiles collected, and no jams. Admitted weak points: long arm that strains the motor, unstable PID, small catch area, complex supports, and no backup plan.
- Teamwork advice: keep each task to 4 people or fewer, do not change the owner midway, and have core members explain the next technical step clearly, or less experienced members end up idle.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Match tactics and overall concept |
| 4 | Gripper and arm actuator choice, rejected concepts |
| 5-8 | Arm, supports, magazine and armor changes |
| 9 | CAN and solenoid valve wiring |
| 10-13 | Arm and valve code, unused PWM and chassis experiments |
| 13-14 | Burned switch board, arm stopping and PID tuning |
| 15-16 | Timeline, results, SWOT, magazine guards, teamwork |
| 17-18 | Personal reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
