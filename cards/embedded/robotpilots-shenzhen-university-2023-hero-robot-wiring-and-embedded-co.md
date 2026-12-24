# RobotPilots (Shenzhen University) 2023 hero robot: wiring and embedded control season summary

<!-- source: https://github.com/WilliamGwok/RP_HERO -->
<!-- section: embedded/robot-code -->
<!-- about: Wiring and control lessons from a 2023 mecanum hero robot, including a relay fix for inspection, muzzle speed tips and jam handling. -->

A 13-page handover note by the embedded control author of a 2023 hero robot with a mecanum chassis and two friction wheels. It covers power wiring, code structure and tuning lessons, and links the commented code (robotpilotsEC/2023_GJW on GitHub). It reflects 2023 rules, so check the current season.

[Chinese PDF](https://raw.githubusercontent.com/WilliamGwok/RP_HERO/main/2023%E5%B9%B4%E8%8B%B1%E9%9B%84%E8%B5%9B%E5%AD%A3%E6%80%BB%E7%BB%93.pdf) · [Repo](https://github.com/WilliamGwok/RP_HERO) · 13 pages · RobotPilots, Shenzhen University · 2023

## Key points

- Inspection trap: the gimbal runs straight from the battery through a relay that chassis power switches. If the relay coil is fed from the chassis distribution board, leftover supercapacitor voltage holds it closed after a kill, and the robot fails inspection.
- Their fix: split the power management module's Chassis output in two. One branch goes directly to the relay control input, the other to the supercapacitor control board, so the gimbal loses power as soon as the referee system cuts the chassis.
- Motors: four RM3508 (1:19) on the chassis, two GM6020 for yaw and pitch, an RM3508 feeder wheel, an RM2006 that drives the green rubber limit wheel, and two RM3508 friction wheels.
- Both main controllers run from the MiniPC output, which stays live when the robot is killed. This skips gyro initialization after a revive, but the code must then re-initialize the whole robot itself.
- Reliability tips: cut the 5 V wire in the serial cable between the upper controller and the onboard computer, never fold the camera cable, glue and lock its connectors, and check all wiring before every match.
- Muzzle speed: the author wants each projectile to stop at the same spot in the limit wheel, and runs that wheel by speed plus time instead of position, so exit speed repeats. These are observations from limited testing.
- Friction wheel coating is named as the biggest influence on muzzle speed. Motor temperature gives a rough hint of its state, and motor current helps count shots and detect stalls. The author says the test data is far from sufficient.
- Admitted risk: for a higher fire rate, the robot ran at the 2023 national finals with no jam handling. The author says 2024 must have it. Code for it was written: it uses the count of fired projectiles to tell a jam from a normal feed stop.
- Initialization: keep the chassis still while the gimbal resets, so the hero does not tip over beside a step. Add a timeout so a stuck or disconnected gimbal still leaves the chassis drivable.
- Chassis: length and width differ, so the rotation term in the mecanum math is not the same as on the infantry. If the supercapacitor is always on, cap normal driving speed, using the top speed measured with little or no supercapacitor use.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Power layout, chassis and gimbal supply |
| 4 | Relay wiring and the supercapacitor inspection problem |
| 5-6 | Shooter motors and their power path |
| 6-7 | Onboard computer and controller power, cable reliability |
| 8-9 | Code folders, tasks and motor structures |
| 10 | Chassis and gimbal control, safe initialization |
| 11 | Muzzle speed stability: feeder, limit and friction wheels |
| 12 | Fire rate, jam handling, vision and board-to-board links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
