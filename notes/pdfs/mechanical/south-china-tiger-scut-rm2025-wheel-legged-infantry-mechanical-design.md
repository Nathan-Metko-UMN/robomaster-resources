# South China Tiger (SCUT) RM2025 wheel-legged infantry: mechanical design report

<!-- source: https://bbs.robomaster.com/article/803656 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Mechanical design report for South China Tiger's RM2025 serial-leg wheel-legged infantry, with hip joint, chain drive, gooseneck feed, test results and inspection checklists. -->

45-page mechanical report by South China Tiger, South China University of Technology, on its RM2025 serial-leg wheel-legged infantry. It covers the hip joint, legs, chassis frame, gimbal, gooseneck ammo feed, gravity compensation and tests.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4b98a797b4e441ba9e05ec568eb1a0481756096877340/RM2025-%E5%8D%8E%E5%8D%97%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E5%8D%8E%E5%8D%97%E8%99%8E-%E8%BD%AE%E8%B6%B3%E6%AD%A5%E5%85%B5%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%9C%BA%E6%A2%B0%E7%BB%93%E6%9E%84%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/803656) · 45 pages · South China Tiger, South China University of Technology · 2025

## Key points

- Final robot: 540 mm long, 582.85 mm wide, 25.5 kg actual weight, gimbal pitch from -30 to +50 degrees, magazine of 650+ projectiles. The leg layout follows Shanghai Jiao Tong University's 2024 design, with a 215 mm thigh and 254 mm shank.
- Hip joint: two pairs of headset bearings (the bicycle steering type) separate thigh and shank rotation, preloaded by a large bolt and nut with an M30x1.5 fine thread. The team says it needs no retightening within a BO5 match. The shank locks to its sprocket with dog-clutch style teeth to save radial space.
- Leg drive uses single-speed bicycle chain on 3 mm 6061 aluminum sprockets, pre-tensioned by 0.2-0.3 of a link. Wedge tensioners adjust 0-0.4 link and never needed resetting during the national finals. Sprockets deformed somewhat but kept working.
- Jumping fell short: the target was 35 cm or more, but the best result was about 32 cm. The gas spring force calculation gave odd values, so they bought springs from 15 to 30 kgf in 1 kgf steps and picked by testing, then ran out of time.
- Chassis frame: double carbon fiber plates plus double guide-wheel plates flex to absorb impacts before they reach the aluminum square tubes. Tubes are reinforced with PETG inserts (25% infill, 4 walls, 3D honeycomb) and 2 mm fiberglass.
- Electronics sit at the outer edges and the chassis bottom, clear of the gimbal's sweep, so flipping the robot exposes all wiring. The team says even the hardest module to service can be replaced within an hour.
- Two cameras: one for auto-aim, parallel to the barrel, and one for the power rune, tilted 13 degrees down to see the whole rune at maximum elevation. Balancing pitch with the computer and motor took too much room, so they added Guangdong University of Technology's zero-free-length compression spring design.
- Gooseneck feed: passage is 18 mm wide and 17.3 mm deep, lined with small bearings and PTFE tape. The sliding joint must pass a projectile at every pitch angle; clearance diameter runs from 17.5 to 19 mm. The report gives a step-by-step method for drawing it.
- Feed tests at 25 Hz were mostly smooth, but with only 100-200 projectiles left it jammed and reversed 1-2 times. With 600+ loaded, the real feed rate drops 2-3 Hz below the commanded rate.
- Double shots at 1 Hz came from an unset feeder wheel start position. After adjusting it, 1500 shots produced no doubles, so the team says to set it before every match.
- Shooter choices: flat friction wheels, because concave wheels had little test time, and a trigger-type soft single-shot stop, chosen over a U-groove bearing to match the sentry. The team found that hard stops gave worse spread.
- Strength test rule: repetitions = expected uses per round x all possible rounds in the event x a safety factor of 2, reduced to 1.4-1.5 if the test load is too high.

## Where to look

| Pages | Topic |
|---|---|
| 4-8 | Requirements table with priorities |
| 8-11 | Chassis, gimbal, shooter and machining options compared |
| 12-16 | Hip joint side plate and shaft stack, with load simulations |
| 17-18 | Chain drive and wedge tensioner analysis |
| 18-19 | Leg lengths and gas spring selection |
| 19-21 | Chassis frame, impact absorption, electronics placement |
| 22-25 | Yaw axis and gimbal frame, with simulations |
| 25-28 | Shooter head, dual cameras, plate strength |
| 28-31 | Feeder wheel, gooseneck feed and sliding joint design steps |
| 31-32 | Gravity compensation |
| 32-34 | Protective covers and wiring space |
| 34-38 | Chassis, feed and cover tests |
| 39-40 | Development timeline |
| 40-41 | Pre-match and between-round inspection checklists |
| 42-45 | Chassis and feed rate test data |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
