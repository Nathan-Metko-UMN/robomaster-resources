# DynamicX (Guangdong University of Technology) Engineer Robot Technical Report, RM2022

<!-- source: https://bbs.robomaster.com/article/9121 -->
<!-- section: mechanical/engineer -->
<!-- about: Technical report on DynamicX's 2022 engineer robot: six-axis suction arm, swerve chassis, custom boards and ROS-based rm-controls software. -->

66-page technical report by DynamicX, Guangdong University of Technology, on its 2022 engineer: a suction-cup arm on a swerve chassis, run by ROS software on an Intel NUC. Ore, exchange and size limits follow the 2022 rules, so check them against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/05/155652n5ovc5cjazp63a6p.attach/%E5%B9%BF%E4%B8%9C%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6DynamicX%E6%9C%BA%E5%99%A8%E4%BA%BA%E9%98%9F-%E5%B7%A5%E7%A8%8B%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9121) · 66 pages · DynamicX, Guangdong University of Technology · 2022

## Key points

- Robot data: 31.2 kg with referee system, 590 x 590 x 595 mm folded, 918 x 995 x 995 mm extended, center of mass 216 mm high, 4.76 m/s and 16.2 rad/s top speeds. It stores 2 ores.
- The arm has three sliding joints (lift, fore-aft, sideways) and three rotary end joints, chosen so one mechanism could serve the six-degree-of-freedom exchange station at the 2022 national finals. The three end axes meet at one point.
- Suction beat claws for mid-air ore catches: contact happens near the full 1000 mm height and needs no grip timing. Two 50 mm silicone cups sit on springs to lengthen contact; two carbon fiber plates stop the held ore from tipping.
- The lift uses chain drive with M3508 motors regeared to 1:51 (8.05 N m continuous). Constant-force springs cancel the arm weight so it hovers unpowered. Fore-aft and sideways stages use gear and rack for double stroke.
- Admitted weak points: the fore-aft stage is heavy, its gears wear, gear-rack backlash upsets calibration, and chains loosen with use. The 1:51 regeared M3508 joints also have large static play.
- Swerve was picked over mecanum for traction on bumpy road and because engineers had no chassis power limit. Main beams are thin aluminum square tubes joined by 2 mm carbon plates and rivet nuts, since printed nut inserts wore out.
- Fixes logged: carbon and plastic tube lift was too flexible, so aluminum tube and linear rails; lead screw loosened, so chain; tape-measure rescue card sagged, so rack and rail; ore jammed in the bin, so bearings and PTFE tape.
- Custom boards: a 24 V to 19 V NUC supply using LM3150 (97.8% efficient at 6 A), a relay switch for arm power, a BTS443P solenoid valve driver, and USB-to-CAN on STM32F072. An earlier LM25116 supply made the NUC freeze below 23 V.
- The team's rm-controls software has no embedded controller: ros-control runs on the PC at 1 kHz over SocketCAN with a PREEMPT_RT kernel. The same binary runs in Gazebo and on the robot, so code is tested before parts are built.
- Arm motion uses MoveIt with an IKFast solver that takes microseconds. The engineer_middleware package plays YAML-defined step sequences for arm, gimbal, chassis and suction, so the operator triggers whole pickup routines.
- Ore vision (rm_stone) uses color thresholds, contour corners and solvePnP to get ore pose. The team says its robustness is still poor and thresholds need retuning for each lighting condition.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Requirements, size-limit conflicts, arm reach, swerve and suction reasoning |
| 8-9 | Review of Northeastern University and Harbin Engineering University engineers |
| 11-13 | Robot, arm link and joint parameters; motor list |
| 14-19 | Arm joints, suction cups and gimbal |
| 19-22 | Chassis, rescue mechanisms, bumper frame, wheel modules, ore bin |
| 23-24 | Manufacturing choices |
| 25-28 | Hardware diagram and custom boards |
| 29-38 | rm-controls: simulation, real-time kernel, USB-to-CAN, packages |
| 38-43 | Controllers, soft limits, automated testing |
| 43-49 | Engineer software: MoveIt, step sequences, YAML example, photo sequences |
| 50-52 | Ore detection |
| 53-57 | Custom operator UI and its config file |
| 58-62 | rqt debugging screens |
| 64-65 | Version history and problem-fix log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
