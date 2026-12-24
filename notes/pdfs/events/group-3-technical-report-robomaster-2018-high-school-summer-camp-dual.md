# Group 3 technical report, RoboMaster 2018 high school summer camp (dual-gripper block robot)

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: 2018 high school camp report on a dual-gripper block-carrying robot: three gripper versions, belt lift, PID values and lessons from failures. -->

Eight-page report by Group 3 of the 2018 RoboMaster high school summer camp on a mecanum robot that grabs, lifts and places blocks in a camp-only game. It is old and the game is not RMUC or RMUL, so only the gripper, lift and control lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/191952ntfpozoitb3do7dt.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-3%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 8 pages · RoboMaster 2018 High School Summer Camp, Group 3 · 2018

## Key points

- The team dropped onboard block storage because transfers cost time, add size and can jam. Instead, two grippers sit on a turntable driven by a 3508 motor, so the robot carries two blocks per trip.
- Blocks are gripped vertically, so the robot can reach into the resource zone from the main field without driving in and leveling itself there.
- Gripper version 1 was a servo-driven parallelogram that took about 75% of robot mass, gripped poorly and broke after two matches. The first servo overheated quickly; with a better one, the servo horn slipped. The team also found its 20 kg servo too weak.
- Version 2 used 2006 motors, carbon fiber plate with aluminum profile, and silicone and rubber pads, halving gripper mass and volume. Version 3 raised the gear ratio (23:80) and added elastic bands for extra force.
- The 2006 motor seemed strong enough until ESC overcurrent protection became a problem. With a current limit added, torque no longer held the blocks reliably, and the fix was mechanical rather than in code.
- The lift moved from chain to a 3 mm thick timing belt, because chain was noisy and unsteady and the supplied 1 mm belt kept snapping in the warm-up match. Two smooth rods guide it and one 3508 motor drives it.
- A 600 mm lift made the robot tip over, so the team shortened it and accepted less reach. The text is unclear on whether it was cut to 450 mm or by 450 mm; the data list gives 210 mm of travel.
- Final robot: 10.5 kg, 370 mm track, 465 mm wheelbase, 22 mm ground clearance, 876 mm maximum height, 920 mm maximum length, center of gravity at 157 mm.
- The first two-layer plate chassis was slow to cut and top-heavy. An aluminum profile frame came first, with plate added later; fiberglass was chosen over carbon fiber because carbon conducts and could short the boards.
- Lift limit switches connect a GPIO pin to ground. The floating input had to be changed to pull-up, and the lift backs off a short distance on contact, like a 3D printer, to protect the switch.
- Remote and keyboard commands for the turntable conflicted until the code reacted to changes in the remote switch instead of its state. Cascaded PID gains for lift, turntable and grippers are listed.
- A PC tool finds block layouts with a depth-first search in C++ and a VB6 interface, exchanging text files. The team reports first place with its alliance, but admits poor hardware-software coordination in round one.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Requirements, why storage was dropped, dual-gripper concept |
| 2-3 | Overall plan, chassis and lift design changes |
| 3-4 | Three gripper generations and their failures |
| 4 | Embedded control: PID, limit switches, turntable modes, CAN IDs |
| 5 | Path search program, software flow and wiring diagrams |
| 6 | Motor choices, robot dimensions, PID values |
| 7 | Problems, fixes and match result |
| 7-8 | Personal reflections from members |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
