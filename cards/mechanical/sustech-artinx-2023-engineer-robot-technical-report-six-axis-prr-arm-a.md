# SUSTech ARTINX 2023 engineer robot technical report: six-axis PRR arm and ore storage

<!-- source: https://bbs.robomaster.com/article/9417 -->
<!-- section: mechanical/engineer -->
<!-- about: SUSTech ARTINX's 120-page report on its 2023 engineer robot, covering the six-axis arm, ore storage, pneumatics, custom controller, vision, test data and failures. -->

Full technical report by team ARTINX on its RMUC 2023 engineer: mechanics, pneumatics, electronics, control, vision, tests and a post-season review. It is built around the 2023 ore, resource island and exchange station rules, which later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/05/202616h8wscvnoh84w8sbo.attach/南方科技大学%2BARTINX%2B技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9417) · 120 pages · ARTINX, Southern University of Science and Technology (SUSTech) · 2023

## Key points

- The arm has a vertical lift first, then two parallel rotary joints, then a three-axis spherical wrist. The frame carries the arm's weight instead of the joint motors, and the compact layout leaves room for ore storage. The team admits it needs stiff joints and links.
- The lift is a two-stage synchronous chain drive on paired linear rails. Joints 2 and 3 use Unitree joint motors with deep groove ball bearings, chosen over angular contact bearings only because space was tight.
- Picking ore from the side failed: the long arm flexed, the ore tilted and it locked itself in the island slot. An extra rotary joint on the suction cup allowed picking from directly above, which was far more reliable.
- Suction comes from a vacuum generator rather than a pump, to avoid vibration. Worn ore surfaces reduce grip, so the team raised its working vacuum after the regional. A vacuum gauge on the chassis lets the crew adjust supply pressure between rounds.
- Ore storage is a belt conveyor in a carbon fiber box holding 2 ores, with a third on the arm. Gaps are smaller than a projectile radius to prevent jams. A larger storage design was scrapped when a mid-season rule change cut the number of silver ores.
- The analytic inverse kinematics solves the wrist angles, then position, then corrects joint 4 for the rotation of joints 2 and 3. This works because those three axes are parallel. Random exchange station poses were used in simulation to check reach.
- The custom controller uses an off-the-shelf camera that tracks its own pose, so the operator moves all six axes by hand. Targets outside the workspace are projected to its edge to prevent jumps. In one test it averaged about 25 s per exchange, against about 34 s for manual control.
- Vision finds the exchange station from three corner-shaped light marks, fits minimum enclosing triangles, then solves the pose from the matched points. It ignores the fourth mark and was validated for poses up to level 3.
- Revival round and national finals results: about 39.67 s on average to collect 3 silver ores, including travel, and about 31.25 s per top-level exchange, including station movement. Dropped ores were blamed on operator error. The only total loss of ore picking came from a remote control fault.
- Admitted failures: the rescue claw jammed when retracted under load and was dropped just before the event, as was the rotating video link mount. The robot also tipped over once when turning sharply on a slope, due to its high center of gravity.
- The solenoid valve bank lost power on impacts. The team suspected the conductive carbon fiber and aluminum body, since armor plate and light bar mounts tied ground to the frame. It added insulation and a voltage regulator but never fully solved it.

## Where to look

| Pages | Topic |
|---|---|
| 4-9 | Strategy, survey of other teams' engineers, function list |
| 10-13 | Overall design and manufacturing methods |
| 14-20 | Arm layout choice and workspace simulation |
| 20-31 | Arm joints 1 to 6: drives, bearings, hard stops |
| 31-33 | Suction cup end effector |
| 33-35 | Ore storage conveyor |
| 35-40 | Mecanum chassis and suspension |
| 41-45 | Rescue claw and video link lift |
| 45-48 | Pneumatic system and vacuum settings |
| 48-54 | Wiring and valve control board |
| 54-62 | Firmware framework and communication |
| 63-80 | Motor sizing, kinematics, automation, custom controller |
| 80-83 | Filter comparison and motion planning |
| 83-92 | Exchange station vision |
| 93-112 | Test records |
| 113-119 | Version history, problem log, season review |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
