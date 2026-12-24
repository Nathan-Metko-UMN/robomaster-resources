# DynamicX (Guangdong University of Technology) RM2021 Engineer Robot Technical Report

<!-- source: https://bbs.robomaster.com/article/8488 -->
<!-- section: mechanical/engineer -->
<!-- about: RM2021 engineer robot report from DynamicX: 5-axis arm, electric gripper, custom FOC driver, ROS-based rm-controls software, and the problems found in testing. -->

Full technical report by DynamicX on its RMUC 2021 engineer: a 5-axis arm robot running the ROS-based rm-controls software. It covers mechanics, a custom motor driver, code, vision, UI and test failures. Size limits, ore and rescue rules are those of 2021 and have changed since.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/29/163849f2mpkjn915pu8z8c.attach/%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/8488) · 76 pages · DynamicX, Guangdong University of Technology · 2021

## Key points

- Robot data: 26.4 kg with referee system, 485 x 596 x 590 mm folded and 980 x 596 x 980 mm extended, center of mass 216 mm high, 2.5 m/s driving speed. One arm does most jobs because the 2021 start size was only 600 mm per side.
- Arm joints 1 to 3 use timing belts; joints 4 and 5 are driven directly by M3508 motors with changed gearboxes. Listed torques are 20, 60, 30, 18.5 and 13 N m. Joint 2 uses two in-house motors with a 1:3 belt, sized to lift a 2.25 kg barrier block.
- The gripper is electric because the new team lacked pneumatics experience. A M3508 without gearbox drives a double-sided lead screw through 3:1 gears. Measured grip force needed was 26.6 N; screw lead went from 6 to 8 mm after tests showed spare torque.
- Reach was the hardest problem: the arm could not pass 400 mm beyond the body, yet needed that reach at the large resource island. A brake cable from joint 2 slides out a plate on the chassis as the arm extends. The team asked the rule officials before building it.
- The front-heavy robot tipped and drifted sideways on mecanum wheels. Equal springs and then stiff-front springs both disappointed. The fix was a rigid adjustable link between front and rear wheel modules, batteries at the back and anti-tip rollers. The cost is little damping on rough ground.
- Other failures: a M2006 differential wrist overheated and could not lift barrier blocks; the gripper motor overheated until two fans were added; poor screw and slider parallelism caused high friction; a 1 mm aluminum mast with one rail was too flexible, so it got 2 mm tube and two rails.
- rm-controls runs on an Intel NUC with no separate embedded controller, using ros-control at 1 kHz and USB-to-CAN adapters. The same binary runs in Gazebo and on the robot. A swerve robot was fully tuned in under a day after assembly.
- Arm motion uses MoveIt with an IKFast solver that takes a few microseconds per solution. A middleware layer runs named step sequences from YAML files that combine arm, gripper and chassis moves. A full barrier-block grasp example is printed.
- The team wrote its own FOC motor driver after finding the MIT Mini Cheetah design unstable. It uses a GD32F103 and EG2133 on a 5 x 5 cm board for 20 to 28 V. The current sensing range works out to only +/-6 A, although the stated design goal is 0 to 20 A.
- The 19 V NUC supply first used an LM25116, which collapsed under heavy load below 23 V battery voltage. An LM3150 at about 190 kHz fixed this, with 97.8% measured efficiency at 6 A. The team admits its ore-detection vision code was not robust.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Rule analysis, requirements, suspension and gripper choices |
| 8-10 | Robot dimensions, arm link and joint data, motor list |
| 11-16 | Arm joints and gripper design |
| 16-18 | Camera mast and gimbal |
| 18-20 | Chassis, suspension, ore and ammo storage |
| 21-24 | Machining methods, board mounting, finite element checks |
| 25-35 | Custom FOC motor driver: parts, theory, hardware |
| 36-44 | rm-controls: ROS control, simulation, real-time kernel, USB-to-CAN, packages |
| 44-48 | Controllers, soft limits, chassis power and barrel heat limiting |
| 49-53 | Engineer software: MoveIt, IKFast, step sequences |
| 54-56 | Ore detection algorithm and code files |
| 57-60 | Custom operator UI and its YAML settings |
| 61-64 | rqt debugging screens |
| 65-69 | Problems found in testing and fixes |
| 70-72 | Swerve module concept for the engineer |
| 72-75 | 19 V NUC power supply design |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
