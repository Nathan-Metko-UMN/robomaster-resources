# Omni-Wheel Center-Feed Infantry Mechanical Design, Shenyang Ligong University Ambition, RM2025

<!-- source: https://bbs.robomaster.com/article/715920 -->
<!-- section: mechanical/infantry -->
<!-- about: Mechanical design notes for a 17.6 kg low-cost omni-wheel infantry with center feed, capacity for over 650 projectiles and a feeder wheel revised to stop jams. -->

A 15-page mechanical design write-up from June 2025 by team Ambition (Shenyang Ligong University) for its RM2025 omni-wheel infantry with center ammo feed. It was built on a tight budget to replace a mecanum infantry in use since the 2023 season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/c100d9800422437a983d742915cf9ece1749118466361/RM2025-%E5%85%A8%E5%90%91%E4%B8%AD%E4%BE%9B%E6%AD%A5%E5%85%B5%E6%9C%BA%E6%A2%B0%E6%96%B9%E6%A1%88%20%E6%B2%88%E9%98%B3%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%20Ambition.pdf) · [Forum post](https://bbs.robomaster.com/article/715920) · 15 pages · Ambition, Shenyang Ligong University · 2025

## Key points

- Size and mass: 523 x 499 x 440 mm, 17.6 kg, 530 mm bumper circle. Pitch travel is 30° up and 30° down; approach and departure angles are 37°. The team says it can spin inside the low tunnel.
- Frame: 15 x 15 x 2 mm aluminum square tube sandwiched between 3 mm (top) and 4 mm (bottom) fiberglass plates with through-bolts. To save money, the POM bumper was replaced by 3D-printed parts between 5 mm fiberglass plates, covered with 3M foam tape.
- Drive: 3508 motors with bought XROLL 268/17 gearboxes. They cost more than other teams' open-source designs but are compact and need no coupling. Swap the soft stock screws for grade 12.9, and replace the plastic dust cover, which projectiles can shatter.
- Suspension: independent parallelogram double wishbones with 72 mm arms and 90 mm shocks. Vibration can unscrew the shock's center shaft until the suspension comes apart, so use threadlocker. The author suggests trying oil thicker than the stock 800 cSt.
- Omni wheel plates should be carbon fiber: the author says fiberglass ones break after a failed ramp jump. Fiberglass is used for the other plates. Lower unsprung mass and wheel inertia are added benefits.
- Suspension mounts use mortise-and-tenon plates plus through-bolts, with M4 x 15 aluminum standoffs inside printed fillers in the tubes. This avoids custom machined parts, but the press fit is very hard to assemble if machining accuracy is poor.
- Yaw: the 6020 motor sits 10 mm below the frame to cut height without shrinking the ammo bay, on a custom tray that carries the load. Plates and aluminum bar connectors cost less than a one-piece machined part but are bulkier and harder to service.
- Pitch: a geared 3508 hangs on the side of the gimbal because it is smaller and much lighter than a 6020, which lowers yaw inertia. The mini PC rides on the pitch axis and nearly balances it.
- Feeder wheel version 1, used at RMUL, had 8 teeth with 3 x 8 x 3 mm bearings. Projectiles failed to drop in at high speed, and the 3 mm screws joining the 2006 motor to the printed teeth bent into an S shape after repeated stalls.
- Feeder wheel version 2 has 7 teeth with 4 x 12 x 4 mm bearings and a D-shaft 2006 with a jaw-type coupling. Openings in the bottom wall eject loose screws and nuts, with about 90% success in tests. The team reports no jams since.
- Ammo: center feed holds over 650 projectiles, chosen because RMUC dropped physical resupply. The feed path holds 22 projectiles, is lined with miniature bearings, and has a side section of carbon tube (18 mm inside, 20 mm outside).

## Where to look

| Pages | Topic |
|---|---|
| 3 | Goals, dimensions and mass |
| 4 | Frame, bumper and guide rollers |
| 5-6 | Wheel drive, gearbox problems and dust cover |
| 6-7 | Suspension, shocks and carbon fiber wheel plates |
| 7-8 | Suspension-to-frame joints |
| 9 | Yaw axis |
| 10-11 | Pitch axis, wiring and bearing retention |
| 11-13 | Feeder wheel versions 1 and 2 |
| 13-14 | Ammo feed path and muzzle speed module placement |
| 15 | Gimbal feel and links to reference designs |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
