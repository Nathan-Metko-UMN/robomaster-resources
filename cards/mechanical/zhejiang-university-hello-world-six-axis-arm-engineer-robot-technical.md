# Zhejiang University Hello World: six-axis arm engineer robot technical report, RM2023

<!-- source: https://bbs.robomaster.com/article/9485 -->
<!-- section: mechanical/engineer -->
<!-- about: Report on a 29.8 kg engineer robot with a six-axis arm: joint design, motor sizing, vacuum gripper, ROS/MoveIt control, and why it never reached a match. -->

Technical report by Zhejiang University's Hello World team on an R&D engineer robot with an all-rotary six-axis arm for RMUC 2023. It never played a match: a gantry-plus-wrist robot competed instead. Ore, exchange and size rules are from 2023, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/21/230455yuwu1o22lwd1lna3.attach/%E6%B5%99%E6%B1%9F%E5%A4%A7%E5%AD%A6Hello%20World%E6%88%98%E9%98%9F%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9485) · 74 pages · Hello World, Zhejiang University · 2023

## Key points

- The robot weighs 29.8 kg with the referee system, starts at 599 x 599 x 590 mm and has its center of gravity 304 mm up. It combines a mecanum chassis, a two-ore magazine, a gimbal and the arm.
- Simulink runs at four extreme poses gave torque peaks of about 25 Nm at joints 2 and 3 and under 5 Nm at joints 4 and 5. The team chose Unitree A1 motors (33.5 Nm max) for joints 2-3, DM-J4310 (3 Nm rated, 7 Nm peak) for joints 4-6 and a GM6020 for joint 1.
- Joint 1 is belt driven on a crossed roller bearing. Joint 2's motor sits lower, behind a belt, to clear the magazine. Joint 4's motor is set back on a long shaft, which offsets some torque and eases servicing.
- A ducted fan could not hold ore reliably in the vertical direction because its added guard cut suction. Two 60 L/min vacuum pumps with a sponge suction cup replaced it. Ore took about 10 s to drop after pump-off, so a solenoid valve near the cup vents the line.
- The magazine turns ore with omni wheels, an idea taken from Nanjing University of Science and Technology's 2022 robot. The best gap between opposite wheels was 193-194 mm, set with shims, against 197 mm in the first model.
- An Intel NUC runs ROS, MoveIt and Gazebo. It drives the A1 motors over USB-RS485 and the CAN motors through a RoboMaster C board used as a serial relay. The team admits this costs some real-time performance and leaves the C board far more powerful than its job needs.
- Control is mostly PD plus a Newton-Euler model feedforward. Oscillation came from serial data piling up in the buffer; a lower message rate and higher baud rate were the fix.
- Admittance control with a three-axis force sensor at the arm tip was checked in simulation. It reduced stability, so the team raised virtual inertia and damping and kept it mainly to protect the arm.
- In tests the arm picked up gold and silver ore and reached at least level 4 exchange (national finals version). Unstable control kept it out of the regional, and lack of people stopped further work before the finals.
- The robot that played had 3 linear and 4 rotary axes. It took small resource island ore and did top-difficulty exchanges by hand, but slowly. Heavy end joints oscillated on stock M3508 motors until the reduction ratio was raised.
- Vision exchange was dropped: the solved pose was off by 1-2 cm, and the camera lost sight of the corner marks during insertion. Poor gimbal placement also hurt custom controller use and ground ore pickup.
- Also covered: a 24 V to 19 V, 5 A buck board using the TPS54540 (measured 18.89 V, but about 2 V peak ripple at 4 A), and a custom controller with an STM32F103C8T6, a three-axis potentiometer and an MPU6050.

## Where to look

| Pages | Topic |
|---|---|
| 6-12 | Review of five other teams' engineer robots |
| 13-16 | Functions, core parameters and motor list |
| 17-21 | Chassis, wheel modules, suspension and size layout |
| 22-25 | Ore magazine and gimbal |
| 25-35 | Arm design joint by joint, suction system, body shell |
| 36-41 | Power and communication diagrams, buck board |
| 41-44 | Custom controller hardware |
| 45-49 | Joint torque simulation, motor and computer choice |
| 50-58 | ROS, Gazebo, ros_control and MoveIt setup |
| 58-64 | PID changes, feedforward, visual servoing, admittance control |
| 65-69 | Test log, version history and problem fixes |
| 71 | References and links to other teams' releases |
| 72-74 | Review of the robot that competed and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
