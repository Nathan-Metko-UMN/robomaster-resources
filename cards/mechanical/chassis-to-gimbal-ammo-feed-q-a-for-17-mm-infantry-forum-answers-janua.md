# Chassis-to-gimbal ammo feed Q&A for 17 mm infantry: forum answers (January 2019)

<!-- source: https://bbs.robomaster.com/article/5321 -->
<!-- section: mechanical/feeder -->
<!-- about: Q&A on feeding 17 mm projectiles from the chassis through the yaw axis: elbow and bearing sizes, limit switch firing logic, jams and 3D printing tips. -->

A forum compilation of questions and answers on 17 mm infantry robots that store ammo in the chassis and push it up through the yaw axis. The answers appear to come from an engineer on the official robot. It dates from January 2019, so check rules and motor choices against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201901/12/180007lnnhj0nq24nybjy0.attach/%E7%96%91%E9%9A%BE%E8%A7%A3%E7%AD%94.pdf) · [Forum post](https://bbs.robomaster.com/article/5321) · 8 pages · 2019

## Key points

- Three feed lines are compared. A corrugated hose is simple, but its uneven resistance disturbs gimbal control, tight bends jam, and its length changes as the gimbal moves.
- An open rigid tube has few elbows and low drag, but it is a long cantilever. It can jam at the open gap at large pitch angles, sometimes badly enough to bend the tube.
- The closed rigid line uses 90 degree elbows with a 15 mm centerline radius. Six elbows in series still passed projectiles well in testing.
- Each elbow holds 5 bearings (2 mm bore, 5 mm outside diameter, 2.5 mm thick). They stick out 0.5 mm into an 18 mm bore, so 17 mm projectiles roll instead of rubbing on the wall.
- For single shots, a limit switch sits just before the friction wheels. The feeder fills the line until a projectile holds the switch down; each fire command then advances the line by one projectile.
- Switch position is a trade-off. Close to the friction wheels gives a fast response but risks accidental shots from vibration or impact; farther away is safer but slower. Teams must tune it themselves.
- The feeder needs more torque than a gimbal-mounted one because the line is long and full. Keep the line short. With low drag, about 40 projectiles and 6 elbows still feed smoothly.
- On a two-axis gimbal, a closed rigid line needs at least 5 elbows to match the freedom of movement of a top-fed gimbal.
- Early versions aimed to cut gimbal mass. The pitch motor stayed in place and became a larger share of that mass, and the yaw axis shook when the robot accelerated or braked.
- With a 6020 hollow-shaft motor, choose either feeding through the shaft or 360 degree rotation. A coaxial slip ring below the tube can give both, but it makes the gimbal taller.
- 3D-printed lines work if shielded, for example with sheet metal. Run the print lines along the tube and smooth the surface with a finishing agent. Cut lightening holes only in CNC parts, not printed ones.
- Do not use the feed tube as a structural arm; add a separate part to carry load and hold the bearing. Cameras and the main controller can serve as the rear counterweight on the gimbal.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Three feed line types, elbow and bearing dimensions |
| 2-3 | Limit switch logic for single shots and feeder torque |
| 3-4 | Why chassis feed was tried, and key design cautions |
| 4-5 | 6020 hollow shaft, slip ring, low-cost machining |
| 5 | Ammo held in the line at match start, jams at high fire rate |
| 6 | Line length, bend radius, number of elbows, print finishing |
| 7 | 360 degree gimbal, magazine space, pitch balance |
| 8 | Tube as support arm, weight reduction, link to original post with images |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
