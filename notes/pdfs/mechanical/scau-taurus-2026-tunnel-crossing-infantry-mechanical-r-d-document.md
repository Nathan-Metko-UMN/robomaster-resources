# SCAU Taurus 2026 tunnel-crossing infantry: mechanical R&D document

<!-- source: https://bbs.robomaster.com/article/1970152 -->
<!-- section: mechanical/infantry -->
<!-- about: How Taurus built two 2026 infantry robots that fold to about 245 mm to pass the tunnel, with gimbal, chassis, wheel and yaw-axis details. -->

A 38-page mechanical design write-up by Taurus (South China Agricultural University) on two RMUC 2026 omni-wheel infantry robots that fold under the 250 mm tunnel: the regional version in full, and the national-finals version mainly for its big-yaw axis. The shooter is not covered.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/006c0dffafe344bca4f05994fddd30641789836626341/%E5%8D%8E%E5%86%9C%E8%BF%87%E6%B4%9E%E6%AD%A5%E5%85%B5%E7%A0%94%E5%8F%91%E6%96%87%E6%A1%A3%20.pdf) · [Forum post](https://bbs.robomaster.com/article/1970152) · 38 pages · Taurus, South China Agricultural University · 2026

## Key points

- Why a tunnel robot: 2026 rules cut barrel heat and cooling sharply, so the tunnel's 50 defense buff and 2 minutes of double cooling became valuable. Low armor plates are also harder to hit up close. The project started on March 20, after other schools showed tunnel robots at the University League.
- The regional robot weighs 17.85 kg, folds to 590 x 590 x 245 mm, carries 650+ projectiles and pitches from -12 to +35 degrees. The team aimed for 240 mm on paper to leave assembly margin under the 250 mm limit.
- The gimbal uses two pitch stages. A DM4310 folds the big pitch through a four-bar linkage that reaches dead center when raised, so the motor need not hold torque. The folding stage adds under 500 g. The team warns that this gimbal's strength needs work.
- Omni wheels beat swerve here because level 1 chassis power is only 45 W and total energy is 20,000 J, and steering motors use part of that. Rubber rollers gripped clearly better than dusty polyurethane ones. They chose 155 mm wheels over 120 mm to keep spinning speed.
- Magazine walls are solid 1 mm carbon fiber backed by PLA-Tough printed parts, which spread projectile hits better than thicker plate with cutouts. The MG4005 feeder wheel sits off-center toward the armor plate so the last 100 or so projectiles still feed while spinning.
- Suspension lesson: 3 mm screws used as shock absorber pivots bent under impact. The team removed the spherical bearings and fitted grade 12.9 M5 bolts. Omni wheel damage is uncommon, but it tends to occur at the narrow carbon rib between two adjacent roller mounts.
- The finals robot moved to big and small yaw axes, with a design shared by infantry (21.07 kg) and sentry (21.37 kg). Pitch grew to -20 to +60 degrees. The magazine, main controller and computer sit on the big yaw. This keeps small-yaw inertia low and stops spinning from upsetting the ammo feed.
- To keep the big yaw low, they nested a small slip ring inside a larger one, 31.4 mm tall in total versus 40.1 mm for a standard 24-wire 2 A unit. The slip ring set cost about 180 yuan and the axis parts about 100 yuan.
- The big yaw runs on a crossed roller bearing with a 70 mm bore, 8 mm wide because the 5 mm version carries half the load. They drew the outer housing bore at 85.98 mm for a press fit, with a chamfer to help insertion, since any play shakes the gimbal when spinning.
- The DM4310P yaw drive called for a belt about 12 mm wide, which did not fit. They used a thicker belt and checked wear often, so treat this as a known compromise.
- The big yaw comes off by removing the belt, the wiring and 8 screws, in under 10 minutes. Before a 9 a.m. match, this let them replace a dead sentry computer. The team says an emergency job can go from teardown to match-ready in 15 minutes.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Why the team chose a tunnel-crossing robot under 2026 rules |
| 4-6 | Low gimbal options: lifting, double pitch, roll-axis folding, non-folding |
| 7-10 | Chassis comparison: swerve, omni, mecanum, wheel-legged |
| 11-13 | Ranked requirements and final design choices |
| 14-18 | Regional robot specs and step-by-step dead-center linkage design |
| 19-22 | Regional chassis: magazine, wiring bay, yaw belt tension, feeder wheel, aluminum frame |
| 23-25 | Omni wheel failures, wheel mounting and suspension bolts |
| 26-28 | Regional robot problems, finals fixes and finals specs |
| 28-31 | Big-yaw drive comparison, current needs and nested slip ring |
| 31-34 | Crossed roller bearing mount, fits, thread depth, belt width, fillets |
| 35-37 | Big-yaw quick release steps and match-day example |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
