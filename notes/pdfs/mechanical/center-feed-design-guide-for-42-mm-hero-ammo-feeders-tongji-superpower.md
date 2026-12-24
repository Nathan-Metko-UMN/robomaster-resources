# Center-feed design guide for 42 mm hero ammo feeders (Tongji SuperPower, 2026)

<!-- source: https://bbs.robomaster.com/article/1892264 -->
<!-- section: mechanical/feeder -->
<!-- about: Tongji's guide to designing a jam-resistant center-feed ammo feeder for 42 mm hero robots, based on 6-claw and 10-claw versions. -->

A 42-page mechanical design guide from Tongji's SuperPower team, dated June 2026, on center-feed ammo feeders for hero robots. It draws on their 6-claw and 10-claw feeder wheels. The authors say it is based on test experience, not strict theory, and some points are not fully verified.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f4967243959643b0999fb55c584e2cc01781698829973/TJSP%E5%A4%A7%E5%BC%B9%E4%B8%B8%E4%B8%AD%E5%BF%83%E4%BE%9B%E5%BC%B9%E8%AE%BE%E8%AE%A1%E6%8C%87%E5%8D%97.pdf) · [Forum post](https://bbs.robomaster.com/article/1892264) · 42 pages · SuperPower, Tongji University · 2026

## Key points

- Why center feed: a tangential feeder pushes the heavy magazine to one side. Center feed lets the magazine surround the robot's middle, which suits swerve chassis and serial-leg wheel-legged heroes that spin badly with an off-center mass.
- The projectile path sketch decides over 80% of performance, by their estimate. They use three tangent arcs through the turn; a straight line into a tight arc raises the pressure angle and jams.
- Going from 6 to 10 claws gave a larger turn radius and fewer jams. Their 6-claw feeder ran well with new white and GEN2 projectiles but always seized with old white ones. It was also untested with a friction wheel gimbal's hard stop, so the 2025 hero used a proven tangential feeder to cut risk.
- The worst jam spot is where the turn meets the lift entrance: squeezed projectiles hop off the base plate and lock in a 3D triangle. Bearings above the path stop this; the key one at the entrance is placed for a 43 mm projectile.
- Projectiles should touch bearings, not printed walls or plate edges. Several bearing rows tolerate tilted projectiles better but add weight and cost. A bearing on the inside of the turn caused jams and was removed.
- Other jam fixes: extend the inlet guide outward, flare the lift entrance slightly to absorb build errors, use a continuous ring wall instead of spaced posts, and shim the T-type support bearings to adjust height.
- The 6-claw fork had two mounting points and could crack at the tip. The 10-claw fork has three, which fixed the cracking.
- Gears are module 2. They skip the usual coprime tooth counts so the ratio stays a whole number; otherwise error builds up with each shot and the code must compensate.
- The motor changed from a 3508 with stock gearbox to a DM4310, mainly for its absolute encoder. The higher torque also made feeding respond faster and feel less stiff.
- Test with the full path attached: slip ring mount, slip ring, gimbal ammo chain and hard stop. The weight of projectiles above can jam a feeder that runs well alone.
- PTFE tape on the base plate cut path resistance a lot. Use fiberglass or carbon fiber plate and dense prints, since flexing parts or too many cutouts create new jam points.
- Open issues: the 10-claw version has more bearings than it needs, chain resistance could be lower, and cable routing below the slip ring needs work. Netting is suggested as a light way to shape the magazine.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Survey of other teams' center feeders, with claw counts and lessons |
| 6-7 | Why center feed, matching chassis types, and why it was not used in 2025 |
| 8-9 | Pressure angle and gear ratio choices |
| 10-14 | Base plate: feeder diameter, projectile path sketch, inlet, cutouts |
| 15-17 | Lift path and entrance bearing |
| 17-27 | Core printed part: bearing layout, clearances, stiffness, inside of the turn |
| 27-32 | Top printed part: top bearings, 3D triangle jam, diverter bearing |
| 33-36 | Rotating parts: bearing ring, internal and external gear rings, forks |
| 36-37 | T-type bearing support and shim adjustment |
| 37-39 | Slip ring mount, drop slopes, slider, ring wall |
| 40-42 | Testing, PTFE tape, motor, materials, jam troubleshooting, future work |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
