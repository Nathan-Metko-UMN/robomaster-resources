# DreamChaser (Beijing Institute of Technology) RM2024 mecanum infantry, mechanical design notes

<!-- source: https://bbs.robomaster.com/article/555578 -->
<!-- section: mechanical/infantry -->
<!-- about: Design notes for a 2024 mecanum infantry with a 560-round semi-bottom feed gimbal, covering suspension, shooter, gravity compensation and part failures. -->

Mechanical write-up of the 2024-season mecanum infantry with a semi-bottom ammo feed gimbal, by team DreamChaser of Beijing Institute of Technology, published February 2025. It covers chassis, gimbal, shooter and what broke between versions. Ammo and terrain rules changed after 2024.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/0e590a49157e40258e9f6f1e45e8139a/%E3%80%90RM2024-%E9%BA%A6%E8%BD%AE%E6%AD%A5%E5%85%B5%E5%BC%80%E6%BA%90%E3%80%91%E5%8C%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E8%BF%BD%E6%A2%A6%E6%88%98%E9%98%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/555578) · 27 pages · DreamChaser, Beijing Institute of Technology · 2024

## Key points

- Why semi-bottom feed: with the magazine between the pitch and yaw axes, pitch balance no longer shifts as ammo is used. The team says top-feed gimbals above 300 rounds tend to overheat the pitch motor (such as a 6020) and hurt auto-aim. Yaw inertia is still higher than with full bottom feed.
- Gimbal version 2: 560 rounds, 3.7 kg empty with a 1.3 kg pitch section, 25 degrees down and 45 degrees up, about 16 Hz fire rate. Version 3 holds 640 rounds but failed inspection because the onboard computer sat too close to the UWB module, which has to be moved.
- Chassis: the spec table, labelled 2023, lists 580 x 420 x 178 mm, 348 mm wheelbase, 295 mm track width and 15 kg. The 2024 update cut weight from 16.2 to 15 kg and wheelbase to 295 mm, a 1:1 ratio. Power use barely changed from about 1.18:1, but ramp jump attitude improved.
- Linked suspension pairs diagonal wheels and allows 45 mm of front-to-rear wheel height difference, with no failures in 2024. Moving the linkage under the chassis added so much play that the function was nearly lost, so matches used the top-mounted version.
- Parts that broke: 1 mm wall carbon tube swing-arm shafts cracked after 100+ ramp jumps; 1.5 mm fixed it. In the wheel hub, 2 mm carbon keys delaminated in 1-2 months, steel keys led to sheared bolts in a week, and 3 mm carbon lasted 3 months. The 2024 one-piece hub with a press-fit D-bore never loosened.
- Yaw bearing: the XRU2512 crossed roller bearing (130 yuan) was strong but heavy and bulky. The 2024 robot uses a thin RAU8008 (350 yuan) in CNC clamps, so the 6020 motor carries torque only. Deep groove ball bearings, replaced regularly, are the budget option.
- Guide wheels: printed parts between carbon plates snapped under side loads, so the front ones became sheet metal held by two bolts for fast swaps. Keep them inside the side bumper outline, with the center of gravity well behind them; the team used a 35 degree approach angle.
- Ammo path: rounds pass through the pitch axis, using one bearing and two 6061 aluminum parts with a 0.5 mm gap to the yaw section. A 17.5 mm inner diameter with MR63 bearings fed most smoothly. Above about 16 Hz, jams rise, mostly between the ammo divider and the stop step.
- Shooter: two friction wheels, dual U-bearing pre-positioning and no barrel. At 30 m/s it groups within one small armor plate at 12 m. The cheap, light snail motors cannot start with a projectile pressed against the wheels, which cost them in 2023 regionals, so the gap was enlarged.
- Gravity compensation: a zero-free-length spring balances pitch at every angle if spring rate x arm OA x arm OB equals the gravity moment and the arms are perpendicular when the pitch center of gravity is level with the axis. Use springs under 1 N/mm; 3 N/mm was hard to fit and tune.
- Ramp jumps: too slow an exit tips the robot forward in the air, while too fast makes a nose-down landing hit harder and flip it. On a 17 degree ramp the center of gravity should sit just ahead of the rear wheels, but low and central is the best overall compromise.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Goals and requirements |
| 7-8 | Chassis specs and frame |
| 8-9 | Linked adaptive suspension and its revisions |
| 9-10 | Custom mecanum wheel hub and key failures |
| 10-11 | Yaw bearing options |
| 11-13 | Guide wheel types, placement and approach angle |
| 13 | Bumpers and body armor |
| 14 | Ramp jump in three phases |
| 15 | Wheelbase and weight changes |
| 16-17 | Gimbal specs and frame |
| 17-18 | Pitch axis that passes projectiles |
| 18-19 | Feeder wheel and ammo path |
| 19-21 | Shooter, snail motors, pre-positioning, no barrel |
| 21-23 | Gravity compensation: theory, spring choice, tuning |
| 23-24 | Differences between the three gimbal versions |
| 26 | Links to the open-source designs they built on |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
