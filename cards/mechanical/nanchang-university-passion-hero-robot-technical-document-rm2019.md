# Nanchang University Passion hero robot technical document, RM2019

<!-- source: https://bbs.robomaster.com/article/6376 -->
<!-- section: mechanical/hero -->
<!-- about: RM2019 hero design notes from Nanchang University: belt-fed 42 mm magazine, fork indexer jam fixes, automatic 17 mm turret, stress checks and known faults. -->

Short mechanical write-up of the 2019 season hero by team Passion, Nanchang University: 42 mm magazine and feed, 42 mm and 17 mm shooters, stress checks and open problems. It says CAD files and videos come with it. The design follows the 2019 rules, so check it against the current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/21/155902spunt565u3tuuwct.attach/%E5%8D%97%E6%98%8C%E5%A4%A7%E5%AD%A6Passion%E6%88%98%E9%98%9F%E8%8B%B1%E9%9B%84%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%8A%80%E6%9C%AF%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/6376) · 13 pages · Passion, Nanchang University · 2019

## Key points

- Concept: a pneumatic long-range lob-shot hero was rejected for low efficiency and hard sealing. The team built a friction wheel 42 mm shooter with a vertical fork indexer, a belt-driven feed, a self-patrolling 17 mm turret and a four-wheel chassis with trailing-arm, non-independent suspension.
- 42 mm magazine: sized around an expected 25-60 projectiles per match. A circulating belt feed was chosen over tilted and spiral feeder wheels for steady flow and a lower center of gravity; small cups on a timing belt scoop projectiles like a water wheel.
- The magazine is 3 mm fiberglass plate with many cutouts, which save weight and let stray 17 mm projectiles fall out before they jam the feed. A drafted block above the cups stirs the pile and lets only one projectile into each cup.
- Testing mistake: feed jams were only checked with the robot standing still. In driver practice, acceleration threw projectiles past the left outlet and jammed them at the right one; with the match close, the team only added a jam-reversal routine in software.
- The large magazine hits the supply station, so the hero cannot drive fully in, which slows reloading. The 17 mm magazine got a servo-driven drawer-style lid that extends into the station to collect projectiles.
- 17 mm turret: mounted separately at the robot's highest point and fully automatic, to guard the flanks and reduce the operator's workload. Ammo feeds from below to keep the gimbal light; a 6020 motor replaced the earlier slewing bearing and pulley, and the path has at least four bends.
- Vertical fork indexer: chosen over a limit switch or vertical friction wheels because it cuts firing delay and preloads several projectiles. It jammed in two ways: a tooth meeting a projectile at the inlet, and short teeth pushing projectiles into the wall of the bend.
- Fork design rules: room for one projectile between teeth, push along the tangent of the bend, and teeth clear of the barrel path when firing. The final part is a one-piece 3D print with 5 chamfered, sanded, hook-tipped teeth on an aluminum flange fixed directly to the motor.
- Static tests showed continuous fire at normal match angles and shooting at about 60 degrees. No muzzle speed, spread or fire rate figures are given.
- Stress checks: the gimbal support peaks at about 11.5 MPa and 0.074 mm; the Q235 steel axle (32.1 kg robot, 3 N·m motor) at about 39.4 MPa at its D-shaped end. Recheck the first: its 8.57 N load uses 3π rad/s, but the stated 3 r/s is 6π rad/s, or about 34 N.
- Admitted problems: large spread that makes long lob shots poor, a spring hose that squeezes projectiles at extreme pitch and yaw so the feed cannot be kept full, wheel bearing seats that are hard to align, and a robot that is heavy with a high center of gravity.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Overall concept and main modules |
| 4-5 | 42 mm magazine and circulating feed, jam found in driving |
| 6-7 | 17 mm turret, bottom feed and drawer-style lid |
| 8-10 | 42 mm shooter, fork indexer jams and design rules |
| 11-12 | Stress analysis of gimbal support and wheel axle |
| 13 | Known problems and designer's remarks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
