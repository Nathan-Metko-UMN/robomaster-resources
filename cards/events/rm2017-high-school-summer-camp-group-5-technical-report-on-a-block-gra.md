# RM2017 High School Summer Camp, Group 5: Technical Report on a Block-Grabbing Robot

<!-- source: https://bbs.robomaster.com/article/5980 -->
<!-- section: events/rmyc -->
<!-- about: High school camp report on a robot that grabs blocks for projectiles, with a failed pneumatic lift, a winch fix and a ducted-fan suction pickup test. -->

Report by a seven-person high school group at the RoboMaster 2017 summer camp on a modified infantry robot that grabs obstacle blocks, tips out the projectiles inside, then fights 2v2. The camp used its own relaxed rules (no power limit, extra battery), so the rule-driven choices do not carry over to current seasons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/28/125731vxh1w434wmxgiwl4.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-5%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5980) · 15 pages · RM2017 High School Summer Camp, Group 5 · 2017

## Key points

- Task: blocks sit 600 mm apart, so the group aimed for a chassis under 600 mm wide and a claw on each side. Opening both sides at once broke the expansion limit, so the claws had to work in turn.
- Alignment: front and rear 7-channel grayscale sensors follow the white floor tape, and four infrared sensors detect when the boxes are beside the robot. A servo-turned camera is the manual backup.
- Lift mistake: a wrong arm torque calculation made them think 16 mm air cylinders could lift a block. They could not, and a servo at the arm end also failed.
- Lift fix: a 1:144 gearmotor drives a winch that pulls the arm in and tips out the projectiles. The cylinders stay connected to an air tank and act as springs that push the arm out when the winch releases.
- Sensor lesson: the low-cost adjustable infrared sensors did not work on black blocks. The group had to negotiate for blocks with white tape on them.
- Second concept, a suction pickup: a 70 mm, 12-blade ducted fan on 6S (over 2 kg measured thrust) pulls a vacuum in a sealed acrylic ammo box. Best test was about 6 s per pickup, but an ESC failed days before the match and it never ran on the robot.
- Suction box took five versions. A smaller volume built vacuum faster; version 3 could not lift projectiles, blamed on swirling air and a tube not lined up with the inlet; version 5 cut gimbal interference and pulled much harder.
- Tube choice: 52 mm foil and soft plastic tubes both gave enough suction, while a larger foil tube was too weak. The foil tube shook at its mouth in the airflow, so soft plastic was chosen.
- Firmware: STM32 with FreeRTOS and six threads. Each claw runs a switch-case state machine advanced by microswitches, because a blocking while() loop stalled the thread. An AUTO chassis mode follows the line and stops when a box is detected.
- Result: the robot weighed 21.1 kg, the heaviest there, and exceeded the width and height limits. It needed about 2 minutes to grab two blocks. The group blames poor schedule planning and weak communication during the three-week project.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule reading, field constraints and 2v2 strategy |
| 4-5 | Overall design, pneumatics, sensors and the torque mistake |
| 6 | Overall layout |
| 7 | Three versions of the claw arm; start of the suction pickup concept |
| 8 | Suction box versions 1 to 5 and tube tests |
| 9-10 | Firmware threads, claw state machine and camera servo |
| 11-13 | Chassis AUTO mode and line following; gimbal control changes |
| 14 | CAN messages to the air cylinder control board |
| 15 | Results, weight, timing and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
