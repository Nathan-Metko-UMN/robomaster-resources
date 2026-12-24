# SUSTech ARTINX 2023 engineer robot technical report (six-axis arm, 4-ore storage)

<!-- source: https://bbs.robomaster.com/article/9342 -->
<!-- section: mechanical/engineer -->
<!-- about: ARTINX's 2023 engineer robot report: SCARA-style six-axis arm, suction cups, four-ore storage, firmware, exchange station vision, and frank test results. -->

Complete-form technical report by team ARTINX (Southern University of Science and Technology) on its RMUC 2023 engineer robot: mechanics, electronics, firmware, vision and tests. It relies on 2023 ore exchange rules, so check current rules before copying the concept.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202305/31/172336dvzwfhdz4serkecv.attach/南方科技大学%2BARTINX%2B技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9342) · 104 pages · ARTINX, Southern University of Science and Technology (SUSTech) · 2023

## Key points

- Strategy: skip gold ore, collect all five silver ores in one trip (four stored, one on the arm) and exchange them within the first 4 minutes. The team judged a higher exchange level worth more than extra ore.
- Robot: 28.3 kg, 590 x 590 x 585 mm folded and 980 mm tall extended, mecanum chassis, 2.5 m/s. It uses eight M3508, two M2006 and two Unitree GO-M8010-6 motors, plus six air cylinders.
- Arm: a vertical lift, two parallel rotary joints with 215 mm links, then a spherical wrist. This SCARA-like layout lets the frame carry the arm's weight, takes less room than a 3-axis gantry and leaves space for ore storage.
- Lift joint: two synchronized stages with 500 mm target travel, driven by one M3508 through 04C chain on MGN9 rails. Joints 2 and 3 use the Unitree motors; the calculated peak loads are about 25 and 31 N·m.
- Suction: two 60 mm double-layer sponge cups, each with its own ZU05L tube-type vacuum generator. At 0.25 MPa supply, a 0.5 L bottle filled to 20 MPa lasted about 5 min 10 s. Tube type was chosen over box type for lower air use and weight.
- Main failure: picking ore from the side of the small resource island had a 0% success rate, because cup pressure wedged the ore against the island wall. A quick test picking from above reached 100%, so two downward cups were planned.
- Exchange levels 0-3 worked in every tested pose, but some level 4 poses were out of reach. The simulation had checked the kinematics and ignored the robot height limit. Turning the ore in the grip may help: it slid in above 35° pitch.
- Arm control: the wrist is solved first, then position, and joint 4 cancels the rotation from joints 2 and 3. Feedforward for joints 2 and 3 was tried on a one-motor rig, but the fitted constants shifted with torque and a friction model did not help. The team went back to PID with smooth trajectories.
- Operation: eight arm states mix recorded motions with manual control. Ore pickup leaves x and y to the operator, because the chassis never stops in exactly the same place.
- Vision: a ROS 2 Foxy program on an NUC finds three L-shaped lights on the exchange station and runs solvePnP on nine points. Test errors were up to about 1.2 cm in position and under 4° in rotation angle for poses up to level 3.
- Ore storage: a 2 x 2 vertical stack moved by double-sided timing belts. One air cylinder stage lifts the whole unit and a second opens the gap between layers. Ore jammed when the wheel sets and layers were too close; version 2 changed the spacing and added guards.
- Rescue: a rotating hook with a one-way gate grabs or releases within 1 s. Version 1 could slip off during sideways motion because the arm was too long and the gap at the rescue bar too wide.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Rule reading, survey of other teams' engineers, required functions |
| 8-12 | Core parameters and overall design |
| 12-25 | Six-axis arm: layout choice, MATLAB workspace, joint design |
| 25-32 | Suction end effector, vacuum calculation, air routing |
| 32-38 | Four-ore storage mechanism |
| 38-43 | Mecanum chassis and suspension |
| 43-46 | Rescue mechanism |
| 46-52 | Wiring and 12-channel solenoid valve board |
| 52-60 | C++ firmware framework and CAN messaging |
| 60-68 | Arm motor sizing and torque control tests |
| 69-75 | Arm kinematics, state machines, automated pickup |
| 76-84 | Exchange station pose recognition (ROS 2) |
| 85-92 | Arm reach, exchange and pickup tests |
| 92-97 | Storage, vacuum and rescue tests |
| 98-100 | Vision accuracy tests |
| 100-102 | Version history and problem log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
