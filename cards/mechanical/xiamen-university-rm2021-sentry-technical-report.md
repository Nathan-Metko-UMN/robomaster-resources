# Xiamen University RM2021 Sentry Technical Report

<!-- source: https://github.com/ASR-Crash/XMU-RM-Technology-Management -->
<!-- section: mechanical/sentry -->
<!-- about: Xiamen University's short report on its RM2021 rail sentry: twin-barrel lower gimbal, dual-motor chassis, patrol logic and pitch control fixes. -->

Short 8-page report by Xiamen University's sentry group on its rail-mounted RM2021 sentry: requirements, structure, control logic, wiring and cost. It is old: this robot runs on the hanging sentry rail, and later seasons moved the sentry to the ground.

[Chinese PDF](https://raw.githubusercontent.com/ASR-Crash/XMU-RM-Technology-Management/master/docs/TechnicalReports/%E5%8E%A6%E9%97%A8%E5%A4%A7%E5%AD%A6%20RM2021%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%20%E5%93%A8%E5%85%B5.pdf) · [Repo](https://github.com/ASR-Crash/XMU-RM-Technology-Management) · 8 pages · Xiamen University · 2021

## Key points

- Layout: one gimbal below the chassis with coaxial twin barrels. Independent barrels could split targets or cover air defense, but the team judged them too hard to build and too uncertain in a match. Twin barrels double short-burst fire on one target.
- Rule limits behind the choice: barrel heat is counted separately for the two shooters, and both lose power once they have fired 500 projectiles in total.
- Design targets: hit enemies between the outpost and the sentry rail, hit enemies on the ring-shaped high ground, and stop sneak attacks on the base.
- Chassis: screw nuts along the middle of the rail keep the drive wheels off the centerline. Two motors drive symmetrically placed wheels so the off-center torques cancel, and small rollers on the rail sides keep it straight.
- Gimbal: the pitch motor tripped its overheat protection early on, and switching to two motors fixed the torque shortage. There was no room for a counterweight. The magazine took the most time, because it had to clear the armor plates.
- Shooter: friction wheels stand vertically, mirrored left and right, instead of lying flat. Side guards keep stray small projectiles out of the wheels.
- Patrol logic: touch the limit switch at each end to measure the rail, then sweep the central 95% and slow near the ends. Speed is checked every 1 s; repeated zero readings count as stuck, so it rocks back and forth until free, then re-measures.
- Gimbal control: plain PID shook badly and needed a large I term. The team set I and D to zero and fitted the error with a quadratic function. Sensitivity is lowered for small left-right moves so aiming from the NUC settles. Friction wheels use incremental PID.
- Wiring: the NUC connects to the main controller by serial port, and the limit switches also go to the main controller. Chassis and gimbal share CAN1; the shooter has CAN2 to itself. The vision section is only a heading, with no text.
- Build and cost: early prototypes used self-machined fiberglass plate, aluminum tube and 3D-printed parts; carbon fiber plate came only once the design was proven. Mortise-and-tenon joints speed repair, and a simple cart carries the robot.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Requirements, twin-barrel decision, chassis drive |
| 3 | Chassis top view, pitch motor fix, magazine |
| 4-5 | Vertical friction wheels and guards |
| 5 | Patrol logic and gimbal control |
| 6 | Wiring, structure, maintenance access |
| 7-8 | Finishing, plate parts pictures, cost control |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
