# Dongguan University of Technology ACE: RM2025 dual-gimbal sentry technical document

<!-- source: https://bbs.robomaster.com/article/760698 -->
<!-- section: mechanical/sentry -->
<!-- about: Design notes for a 27.6 kg 2025 sentry with two small gimbals on a large yaw axis, swerve chassis, gooseneck feed and LQR gimbal control. -->

Design write-up by team ACE (Dongguan University of Technology) for its 2025 sentry: two small gimbals on one large yaw axis over a swerve chassis. Covers gimbal, ammo feed, shooter, chassis and embedded control. Dated July 2025, so check rule-driven choices against the current season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0b4f7e1b7bf34a0b88556bc0e9d8d2751752679631639/ACE%20RM2025%E5%93%A8%E5%85%B5%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/760698) · 24 pages · ACE, Dongguan University of Technology · 2025

## Key points

- Robot data: 27.6 kg, 540 x 540 x 540 mm, center of mass 190 mm high, 750 projectiles, pitch -30 to +45 degrees. The team claims 30 Hz fire at 15.4 +/- 0.1 m/s and 100% hits on a small armor plate at 5 m.
- Motors: 4 M3508 for drive, 4 GM6020 for steering, 2 GM6020 for small yaw, 1 DM4310 for large yaw, 2 DM4310 for pitch, 2 M2006 for the feeder wheels, and 4 M3508 rotors without gearboxes for the friction wheels.
- Gooseneck feed: the pitch axis sits only 80 mm above the yaw bearing and still allows 30 degrees down. MR52ZZ bearings line the path. The first version jammed at certain pitch angles where the path bent suddenly, so design the slider around the whole projectile chain.
- Shooter: 60 mm friction wheels, 55A coating, 73 mm center distance. An elastic U-groove stop and the barrel seat hold each projectile at three points, designed around 17.0, 16.8 and 16.6 mm projectiles. Two M4 reamed holes locate the seat and two M4 clearance holes fasten it.
- Small yaw is a direct-drive GM6020 with the ammo path through its hollow center. The first 3 mm fiberglass mount flexed on starts and stops and added unwanted roll. They changed to 4 mm carbon fiber plate with extra bracing.
- Chassis: a crossed-beam frame of 30 x 30 mm aluminum square tube with 2 mm walls, made to accept three different gimbals. The round outer guard of 4 and 5 mm fiberglass lets the robot rotate back on course if navigation is slightly off in the tunnel.
- The team compares swerve suspensions from three schools, then puts the suspension above the steering unit on linear rails. A common below-steering type lets the wheel center drift off the steering axis, which distorts spinning and complicates control.
- The wheel drive uses a self-designed gearbox with a 268:17 ratio, about 385 g, bolted directly to the wheel. The large yaw motor hangs under the frame and drives through a timing belt, so the gimbal starts 160 mm above the ground.
- Why two yaw stages: GM6020 torque falls as speed rises, so a single yaw responds poorly while the chassis spins. Large yaw cancels the spin and small yaw aims. When one head finds a target, large yaw offsets toward it so both heads can fire.
- Control: an H723VE board runs the large yaw and the state machine, and an F405RG runs each head. All loops use IMU angle and LQR. The small gimbals add feedforward to track moving targets, an integral term to remove static error, and gravity compensation based on the center of mass from the drawings.
- Muzzle speed drifts with room temperature and wheel heating. The code averages the last 10 shots, lowers friction wheel speed above 14 m/s and raises it below 13 m/s. These limits do not match the 15.4 m/s in the data table, and the document does not explain why.
- Jam detection reads torque current instead of speed because it reacts faster. With an M2006 and C610, output is capped at 9000, and feedback above 8800 counts as a jam and reverses the feeder wheel.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Robot data, motor list and performance |
| 6-7 | Gimbal structure and gooseneck ammo feed |
| 8-9 | Shooter, projectile centering and barrel seat |
| 10 | Small yaw design and the flexing mount |
| 11-12 | Chassis frame, strength formulas and round guard |
| 13-14 | Swerve suspension examples from other schools |
| 14-16 | Steering unit, wheel gearbox and suspension |
| 16 | Lowered large yaw axis |
| 17-19 | Reasons for two yaw stages and targeting strategy |
| 20-22 | Controller layout and gimbal state machine |
| 22-23 | LQR, PID and gravity compensation |
| 23 | Muzzle speed adjustment and jam detection |
| 24 | References to other teams' open-source sentries and infantry |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
