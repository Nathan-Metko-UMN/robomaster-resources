# Robocon Legged Robot Beginner Guide V1.0, MTI team, Fujian University of Technology (Oct 2025)

<!-- source: https://github.com/Hh9-git/WUST_RoboCon2026 -->
<!-- section: learning/robotics-courses -->
<!-- about: Robocon quadruped primer covering leg design, joint motor choice, batteries, CAN and RS485, LiDAR and control, with 2025 prices and admitted mistakes. -->

A 56-page primer on quadrupeds for China's ROBOCON horse race, not RoboMaster, by a member of MTI at Fujian University of Technology after the 2025 season. The motor, battery, bus and LiDAR advice carries over to wheel-legged and sentry robots. Prices and stock are from 2025.

[Chinese PDF](https://raw.githubusercontent.com/Hh9-git/WUST_RoboCon2026/main/RC_Source_2026/Lain-RC%E8%B6%B3%E5%BC%8F%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%89%AB%E7%9B%B2V1.0.pdf) · [Repo](https://github.com/Hh9-git/WUST_RoboCon2026) · 56 pages · MTI, Fujian University of Technology

## Key points

- Leg choice: a coaxial five-bar parallel leg with position control is the usual Robocon answer. It needs less motor torque than a serial leg and is simple to control. For serial legs the author prefers a reduction gear plus parallelogram linkage, with the knee motor moved up to cut leg inertia.
- Motor sizing: fix the leg dimensions first, compute knee torque from ground force times lever arm with two legs in support (trot), then add about 50% margin. Use the torque-speed curve to pick a reduction ratio that keeps the motor in its 65-75% efficiency range.
- Admitted mistake: their serial leg with Unitree motors and a timing belt had too long a lever arm. The robot could barely stand, and the rear legs folded once it started walking.
- Joint motors: a table compares 14 options. Rated torque / price: RobStride RS02 6 N·m / 629 yuan, Unitree GO-M8010-6 3.7 N·m / 490 yuan, Damiao J8006 8 N·m / 800 yuan, J8009 20 N·m / 1080 yuan. Makers define ratings differently, so the author trusts the curves more.
- Known motor problems: the Unitree GO-M8010-6 has nylon gears that developed play within 3 months, and may enter factory mode at power-up. RS01/RS02 output is held by a circlip, so axial load is a risk. The M3508 set-screw output shaft suits joints poorly.
- Mechanical lessons: fit a hard stop at the leg's travel limits, or the linkage or belt can lock up. Do not let screws carry shear at the motor output; use an adapter that fits the pin holes. Round carbon tubes in printed clamps twisted until two 5 mm fiberglass plates locked them.
- Batteries: the DJI TB48S gives 25 A continuous and 140 A peak but is discontinued. The author advises against the Matrice 4D pack for legged robots because its 85 A short-circuit limit and motor back-EMF can damage its MOSFETs. Soft LiPo packs need an external fuse or DC breaker.
- LiDAR: the Livox MID360 (2599 yuan with education discount) is the first choice, and FAST-LIO plus move_base covers most cases. The Unitree L2 costs 1799 yuan, but the author saw heavy drift with its official Point-LIO and trouble on ROS2 Humble.
- Buses: the author prefers CAN to RS485 because a faulty CAN node shuts itself off, while one bad RS485 node can block the whole bus. CAN always needs termination resistors. On RS485, leave them out for short or slow links.
- Control: beginners should start with position control, i.e. leg inverse kinematics plus a foot path; C code for both is printed. The 2025 sprint winner used it. Among MPC frameworks the author prefers legged_control, but advises teams against model-based control except for research and points to reinforcement learning.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Robocon legged race history, common designs and weaknesses |
| 3-14 | Kinematics, Jacobians and statics (many equations did not survive text extraction) |
| 15-21 | Leg dynamics: Lagrange and Newton-Euler |
| 21-24 | Gaits and foot trajectory planning |
| 24-27 | Leg mechanisms: five-bar, direct drive, belt, linkage, ball screw |
| 27-29 | Position control with C code; VMC links |
| 29-31 | MPC frameworks and reinforcement learning |
| 31-35 | ArUco, AprilTag, depth cameras, LiDAR choice, SLAM and navigation |
| 35-37 | Mechanical lessons: bearings, tubes, hard stops, foot materials |
| 37-40 | Battery choice and circuit protection |
| 41-42 | Actuator types and joint motor sizing |
| 42-48 | Motor table, torque-speed curves and opinions by brand |
| 48-50 | Servos and DIY motor drivers (SimpleFOC, ODrive, VESC) |
| 50-52 | CAN versus RS485 and termination resistors |
| 52-55 | Onboard computer and embedded controller wiring, USB-CAN, EtherCAT |
| 55-56 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
