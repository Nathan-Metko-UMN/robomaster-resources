# Master's thesis: obstacle-avoiding trajectories and control for a 6-DOF arm (XIOPM, CAS, 2019)

<!-- source: https://github.com/WRtidE/Robot_Arm_1.0 -->
<!-- section: embedded/engineer-control -->
<!-- about: 2019 Chinese master's thesis on a 6-DOF arm: kinematics, dynamics, obstacle-avoiding trajectories and adaptive fuzzy tracking control, useful background for engineer arms. -->

A June 2019 master's thesis from the Xi'an Institute of Optics and Precision Mechanics, Chinese Academy of Sciences, on a self-built industrial 6-DOF arm. It is not a RoboMaster document, but it sits in a robot arm repository and its math applies to engineer arms. Planning and tracking were tested only in simulation.

[Chinese PDF](https://raw.githubusercontent.com/WRtidE/Robot_Arm_1.0/main/doc/%E5%85%AD%E8%87%AA%E7%94%B1%E5%BA%A6%E6%9C%BA%E6%A2%B0%E8%87%82%E9%81%BF%E9%9A%9C%E8%BD%A8%E8%BF%B9%E8%A7%84%E5%88%92%E5%8F%8A%E6%8E%A7%E5%88%B6%E7%AE%97%E6%B3%95%E7%A0%94%E7%A9%B6_%E9%A9%AC%E5%AE%87%E8%B1%AA.pdf) · [Repo](https://github.com/WRtidE/Robot_Arm_1.0) · 90 pages · Not a RoboMaster team: Xi'an Institute of Optics and Precision Mechanics, Chinese Academy of Sciences

## Key points

- Joints 4 to 6 have axes that meet at one point, so inverse kinematics has a closed-form solution. The thesis derives it step by step from a D-H model and checks it by feeding four solutions back through forward kinematics; the end positions agree to about 0.01 cm.
- Arm size for comparison: horizontal reach 120.3 cm, height range -15 to 159.8 cm from the base center, link masses from 25 kg at the base to 2 kg plus payload at the tip. The workspace was mapped with 10,000 random joint samples in MATLAB.
- Hardware: a PC talks over Ethernet to a Turbo PMAC2 Clipper motion card, which sends pulse and direction signals to Copley ACJ-55-18 drives (Maxon Epos2 50/5 on joint 2). Joints 1 to 3 use brushed Maxon RE motors with planetary plus worm gearing; joint 6 is a Harmonic FHA-8C.
- Joint 1 tuning results: the current loop settles in about 2.5 ms with almost no overshoot, and the speed loop in about 15 ms with 4.7% overshoot. A locating-pin test put single-joint repeatability better than 0.04 mm; accuracy with several joints moving was not measured.
- Planning idea: a fifth-order polynomial has only one solution for given start and end states, so it cannot bend around an obstacle. Adding a sixth-order term gives one free coefficient per joint, which changes the path while speed and acceleration stay continuous.
- Collision check: links are treated as cylinders of 5 cm radius and obstacles as spheres. A path is safe if every link centerline stays farther from the sphere center than the two radii added together, checked at 50 points along a 5 s move.
- A genetic algorithm (population 200, crossover 0.8, coefficients limited to -500 to 500) picks the six coefficients to cut total joint rotation and tip travel. Planning through a midpoint instead made the arm stop there, and avoiding that stop would mean optimizing 18 values.
- The planner is far too slow for live use: MATLAB runs took 54, 44 and 31 minutes for the three obstacle cases. The author suggests rewriting it in C or using a faster optimizer. It handles only static, known obstacles and does not check torque limits.
- The tracking controller combines backstepping, a fuzzy model of the unknown dynamics and online adaptation. In a two-joint simulation, peak joint 1 position error was 0.3016 rad with plain backstepping, 0.0488 rad with adaptive backstepping and 0.00003746 rad with the new controller.
- The author admits that the new controller was never run on the real arm, that feedback error was ignored, and that tasks with contact force at the tip are not covered. Treat the tracking numbers as a best case.

## Where to look

| Pages | Topic |
|---|---|
| 14-19 | Survey of obstacle avoidance and tracking control methods, with pros and cons |
| 21-27 | Electronics layout, motor and drive selection, loop tuning, pulse counts per joint |
| 27-33 | D-H model, parameter table and forward kinematics |
| 33-36 | Closed-form inverse kinematics and check |
| 36-38 | Joint limits and workspace simulation |
| 38-40 | Fifth-order joint trajectories and the MATLAB GUI toolbox |
| 41-45 | Lagrange dynamics, link masses and centers of mass |
| 46-53 | Sixth-order planner: collision check, polynomial, genetic algorithm |
| 54-64 | Planner simulations: one small obstacle, one large, two obstacles |
| 65-74 | Adaptive fuzzy backstepping controller and stability proof |
| 75-79 | Controller simulations and error comparison |
| 80-81 | Conclusions, limits and future work |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
