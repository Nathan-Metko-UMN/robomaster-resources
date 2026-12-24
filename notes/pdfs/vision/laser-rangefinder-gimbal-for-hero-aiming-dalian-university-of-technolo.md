# Laser rangefinder gimbal for hero aiming, Dalian University of Technology Ling BUG, RM2021

<!-- source: https://bbs.robomaster.com/article/8416 -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Laser rangefinder gimbal that hangs under the hero's muzzle speed module, with a drag-based solver for barrel pitch angle. -->

Short open-source note by the Ling BUG embedded control group (August 2021) on a small laser rangefinder gimbal for the hero. It measures target distance and solves the barrel pitch angle, as a substitute for auto-aim. It dates from the 2021 season, so check muzzle speeds and mounting against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/23/184439sr6o83nf7fsmmzfr.attach/%E6%BF%80%E5%85%89%E4%BA%91%E5%8F%B0%E5%BC%80%E6%BA%90%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8416) · 11 pages · Ling BUG, Dalian University of Technology · 2021

## Key points

- Why it exists: 2021 heroes mostly fired at fixed targets from medium and long range, where the team judged that distance alone is enough for accurate hits. Its vision group was too short-staffed to tune auto-aim for the hero.
- Ballistic model: projectile motion with air drag proportional to speed (f = -kv). Pitch angle depends on muzzle speed, horizontal and vertical distance, and drag coefficient k, which can be changed to suit each projectile. Distances are measured from the midpoint between the two friction wheels.
- The trajectory equation cannot be solved directly for pitch. The solver guesses an angle, computes the height at the target distance, compares it with the real height and repeats until the error is acceptable. Flight time then follows from the same equations.
- The author compared Newton's method, gradient descent and bisection, and found bisection with well-chosen end points especially efficient on the microcontroller. No timing or error figures are given.
- Several arcs can hit the same point. The team prefers the one with the shortest flight time to reduce disturbance, and reminds readers to check the normal speed at impact: 8 m/s for large and 12 m/s for small projectiles.
- Mechanics: the unit hangs under the muzzle speed module, using the mounting holes meant for its red-dot laser. A servo in the base adds a separate pitch axis for the sensor, and a thrust bearing joins base and bracket.
- Base and bracket are 3D-printed in fiber-filled nylon. An opening in front of the sensor keeps the laser bright and limits reflection and refraction errors. The bracket was also designed with projectile hits in mind.
- Code: L1_SYN_ANGEL drives the servo and Angel_approx solves the angle, with floating-point work mostly in arm_math. You must fill the L1_Data struct yourself and write the laser sensor communication, which is not included.
- Gaps: no hit-rate or range test results, and the text names no sensor or servo model. CAD and code are said to be on the RoboMaster forum, with code also on GitHub. The team limits use to exchange between RoboMaster teams, not commercial use.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Why the team built it |
| 4-5 | Drag model and trajectory equations |
| 6 | Trajectory properties and the bisection solver |
| 7-8 | Gimbal mechanical design and renders |
| 9 | Code structure and main functions |
| 10 | References on drag and ballistics |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
