# USTC RoboWalker 2025 drone: mechanical design report

<!-- source: https://bbs.robomaster.com/article/803750 -->
<!-- section: mechanical/drone -->
<!-- about: Design report for USTC RoboWalker's 13 kg 2025 RMUC drone, covering frame, propeller guard, gimbal, shooter, power, match results and known faults. -->

Open-source report by the RoboWalker team (University of Science and Technology of China) on its 2025 RMUC drone, dated August 2025. It covers frame, propeller guard, gimbal, shooter, power and a frank review. It relies on 2025 weight, ammo and muzzle speed limits, so check the current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0bb2091ab3ec498db56094a85830a6fa1756114315397/%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A%20%E4%B8%AD%E5%9B%BD%E7%A7%91%E5%AD%A6%E6%8A%80%E6%9C%AF%E5%A4%A7%E5%AD%A6RoboWalker%E6%88%98%E9%98%9F2025%E8%B5%9B%E5%AD%A3%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%2020250825.pdf) · [Forum post](https://bbs.robomaster.com/article/803750) · 21 pages · RoboWalker, University of Science and Technology of China (USTC) · 2025

## Key points

- Results: the drone averaged 1368.2 damage and 2 kills per round at its regional (first in the Central region), then 1703.6 damage (second) and 1.5 kills (third) at nationals. Best case, it reached its outpost firing position in about 5 s and destroyed the outpost about 12 s after that.
- The 2025 rules drove the design: total weight with referee system cut from 15.84 to 13.84 kg, no refill during a round, 1500 projectiles maximum, and muzzle speed cut from 30 to 25 m/s.
- Layout: X4 quadrotor, 1696 x 1696 x 640 mm, with EOLO 7210 120KV motors and 28-inch propellers. It weighs 13.0 kg with four Matrice 4D batteries (over 7 min of flight) or 13.75 kg with six (over 14 min).
- They chose 28-inch over the 30-inch maximum. The extra gap to the guard lets the net be looser and the guard lighter, and closely spaced rotors hurt hover efficiency.
- Arms are 30 x 20 mm octagonal tubes with 1 mm walls, because the shape sets its own rotation angle in the clamp. Sintered nylon clamps set 5° of upward arm angle for stability and gimbal clearance; a 3° motor tilt adds yaw control.
- The one-piece propeller guard was strong but too flexible, and its low resonant frequency disturbed flight. Tensioned UHMWPE-type cords tied to the skid landing gear stiffened it for little weight. The cord stretches with use, so one end is held by an adjustable zip tie.
- A crash in the regional semifinal broke the guard frame in three places. Bolted splints with epoxy-type AB glue fixed it before the final, and the repaired tubes lasted through nationals. Resin-printed splints creep under load, so they advise another material.
- The two-axis gimbal uses a GM6020 on yaw and a DM4310 on pitch, covering ±45° yaw and -48° to +12° pitch. A planned three-axis gimbal was not finished in time; self-stabilizing software on two axes proved good enough for the operator.
- The shooter has no single-shot stop or centering feature, yet hit a small armor plate at 12 m about 80-90% of the time in static ground tests. The authors guess that drag in the resin-printed feed path evens out projectile entry, but did not verify it.
- Power: the 48 V supply is stepped down to 24 V for the gimbal and, through an isolated converter, to 15 V for the onboard computer and DJI Guidance. Do not actively brake the friction wheels: the 24 V module cannot absorb reverse current, and the voltage spike may damage other devices.
- Admitted faults: with no single-shot stop, ammo was wasted and sometimes ran out late in matches, and the power rune could not be attempted. The level-mounted camera lost distant targets, long-range impacts were hard to see, and yaw had no hard stop.
- Outlook: under the same 1700 mm limit and Matrice 4D batteries, they think 12 kg without the referee system can cover every function, including the power rune and long-range base attack. About 11 kg is possible with basic functions and less crash resistance.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Key specs and match results |
| 4 | 2025 rule changes and design goals |
| 5-6 | Sizing choices; requirements versus results |
| 7 | Parts list, weight budget, gimbal clearance |
| 8-9 | Body plates, arm tube comparison, clamps |
| 10 | Landing gear choice: skid or post |
| 11-12 | Magazine and custom battery mounts |
| 13-14 | Propeller guard, tension cords, crash repair |
| 15 | Gimbal, ammo feed path, camera placement |
| 16 | Shooter and accuracy test |
| 17 | Auto-aim camera mount |
| 18 | Power supply and step-down modules |
| 19 | Match review and planned fixes |
| 20 | Weight targets for a future drone |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
