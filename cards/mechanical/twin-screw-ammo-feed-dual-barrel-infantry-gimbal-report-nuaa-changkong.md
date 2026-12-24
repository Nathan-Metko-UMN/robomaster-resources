# Twin-Screw Ammo Feed Dual-Barrel Infantry Gimbal Report, NUAA Changkong Yufeng, RM2022

<!-- source: https://bbs.robomaster.com/article/9261 -->
<!-- section: mechanical/feeder -->
<!-- about: How an RM2022 team fed a dual-barrel infantry gimbal with two printed screws and one 2006 motor, including five design versions and their jam fixes. -->

Open-source design report from the Nanjing University of Aeronautics and Astronautics team on its RM2022 dual-barrel 17 mm infantry gimbal. Two screws driven by one 2006 motor replace the usual pair of feeder wheels. Check current rules on barrels and barrel heat before copying the layout.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202301/18/163519nu6g1dnm3nkb66hu.attach/%E5%8F%8C%E8%9E%BA%E6%9D%86%E4%BE%9B%E5%BC%B9%E5%8F%8C%E7%AE%A1%E6%AD%A5%E5%85%B5%E4%BA%91%E5%8F%B0%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9261) · 8 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2022

## Key points

- Main goal was weight. Two shooters and two speed-measuring modules could not be avoided, so the team lightened the barrels and dropped one of the two 2006 feed motors, since feeding needs little torque or precision.
- Layout: two side-by-side parallel barrels, each with its own vertical friction wheel pair. Barrel spacing was cut to 4.6 cm to limit the spread between barrels. Stacked barrels were rejected for high center of gravity, limited pitch range and harder feeding.
- Alternatives compared: angled barrels group well only near their set focus distance, and a three-friction-wheel layout is lighter and alternates barrels for cooling. Four wheels allow single or double fire but add weight and bulk.
- One 2006 motor drives both screws by timing belt. Its 500 rpm no-load speed was too slow for the 20 Hz target, so 1:2 pulleys were added. The screws and magazine frame, printed in hollow PLA, weigh under 200 g in total.
- Screw sizing for 17 mm projectiles: 6 mm core shaft and 10 mm thread depth, so the blade reaches about 1.5 mm past the projectile center. Limits on both sides of the feed path stop projectiles from hopping and jamming.
- Versions 1 to 3 failed in different ways. A fully filled Archimedes screw jammed at the outlet, a sunken screw starved when about 200 or more projectiles bridged above it, and a bottom feed path still jammed and had high drag.
- Version 4 fixed starvation: projectiles are pushed along the left and right sides of the screws while the exposed upper part stirs the magazine. The screws have opposite threads and turn in opposite directions. Jams were reduced, but it was only barely usable at low speed with good motor protection and strong screws.
- Version 5, made after the regional, fixed most jams with a set of bearings placed at right angles at the feed inlet. The idea is that a jam needs balanced forces from static surfaces, so one rolling surface breaks it. The screws could then run at full speed.
- Screw material: well-printed PLA with solid walls and full blade support worked best. Printed aluminum was hard to keep concentric and dragged on the walls. Standard resin was accurate but too weak.
- Weak points the team admits: barrel parallelism depends on assembly accuracy because of a carbon fiber shim, and the screw shaft support plate on aluminum posts wobbles in use. Poor concentricity of gears and pulleys shortens service life.
- Integration lessons: the camera cable rubbed on the friction wheels during pitch motion until a guard plate was added. The team also advises several video link mounting positions so the operator's view can be tuned.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Barrel layouts and friction wheel options compared |
| 2-3 | Twin-screw concept, drive ratio and screw dimensions |
| 4-5 | Gimbal details: cable guard, video link mount, barrel shim, shaft support |
| 5-6 | Screw feed versions 1 to 3 and why they failed |
| 6-7 | Version 4 (starvation fix) and version 5 (bearing anti-jam) |
| 7-8 | Screw materials, gear and pulley fixing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
