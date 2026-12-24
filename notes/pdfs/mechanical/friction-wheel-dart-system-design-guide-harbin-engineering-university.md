# Friction-Wheel Dart System Design Guide, Harbin Engineering University, RM2025

<!-- source: https://bbs.robomaster.com/wiki/4571/715236 -->
<!-- section: mechanical/dart -->
<!-- about: Guide to unguided friction-wheel darts: launch and flight models, causes of spread, launcher and dart design, print quality control and match-day tuning. -->

A 78-page guide from Harbin Engineering University's Chuangmeng Zhiyi team, dated May 2025, on unguided friction-wheel darts and their launcher. It is based on the 2022-2024 system that hit the base in 2024. No CAD is released, and some aiming advice predates the ban on visible lasers.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8ed4105b79c94dea8197dd422473f5ae1747286243614/%E6%91%A9%E6%93%A6%E8%BD%AE%E9%A3%9E%E9%95%96%E7%B3%BB%E7%BB%9F%E8%AE%BE%E8%AE%A1%E6%8C%87%E5%8D%97--%E4%BB%8E%E7%90%86%E8%AE%BA%E5%88%B0%E5%AE%9E%E6%88%98.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4571/715236) · 78 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2025

## Key points

- Muzzle speed dominates spread. In simulation at base range, 0.05 m/s of error moves the impact about 6 cm vertically and 0.4 m/s moves it nearly half a metre. Yaw rate at exit is the next most important variable.
- Two wheel stages are used: the first accelerates, the second only settles the speed. Example settings are 6300 and 4200 rpm. In the team's tests this beat both a single stage and two stages that each add speed, though the raw test data was lost.
- The team moved from a high arc (17 m/s, 39 deg, 2.10 s flight) to a low one (19 m/s, 26 deg, 1.61 s). On the low arc, raising the impact by one armor plate needs about 1.3 plates of aim change, against about 4 on the high arc.
- Side play before the wheels becomes yaw rate at exit. Four-sided bearing rails replaced aluminum square tube and cut play to within 0.4 mm. Checks: the dart slides freely at 30 deg elevation, and at most one or two sheets of A4 fit in the gap.
- An air cylinder pusher at about 5 m/s made muzzle speed drift as the gas ran down. A lead screw driven by a 2006 motor replaced it, feeding the dart slowly so that the wheels draw it in. Two darts in 15 s is enough.
- Wheel eccentricity of 0.5 mm strongly disturbs exit yaw, and errors on the second stage hurt more. Put the most concentric wheels and best motors there. A 3D-printed centering disc with a transition fit aligns each wheel to its motor.
- Going from 25 to 38 C raised the impact by about 0.7-0.8 m with almost no change in spread. Simulation points to the friction coefficient, not stiffness. The team keeps wheels at venue temperature and runs them only while firing.
- Straight X-shaped tails are preferred. Spiral tails gave slightly larger spread under launcher disturbance and hide which axis is at fault, but they help when darts roll in flight because of poor build consistency.
- PETG is the main dart material because it prints consistently, though a body lasts only about 5-10 shots. TPU 95A bodies hardly break, but one batch varied by up to 10 g and rolled differently from dart to dart.
- Consistency routine: same slicer file, filament and printer; weigh bodies and pair light ones with heavy electronics modules to stay within 0.6 g either way; keep the seam orientation fixed; fire each new dart 4-5 times before use.
- The dart electronics module has no loose wires, since a trailing cable changes muzzle speed. Version 3.0 uses a printed hinged case that clamps the board without screws, a magnetic switch, a pull-pin master switch and a central air duct.
- Tuning order: test one dart until 16 m spread is under two small armor plates, match the wheel speeds from rpm plots, refine to over 80% hits at 26 m, then work on consistency between darts.

## Where to look

| Pages | Topic |
|---|---|
| 8-15 | Friction wheel math and finite element models, two-stage speed setting |
| 15-18 | Muzzle speed, pitch and yaw choices, high and low arcs |
| 18-29 | Sources of spread: weight, position, feed speed, wheel speed, eccentricity |
| 30-33 | Temperature effects and three ways to manage them |
| 33-44 | Dart aerodynamics, stability margin, tail types, roll coupling |
| 45-46 | Table of design targets and how each is met |
| 46-53 | Magazine, pusher and bearing rail design, with rail assembly checks |
| 53-56 | Friction wheel mounting and alignment |
| 56-57 | Yaw and pitch mechanism, checking flex with a laser |
| 58-65 | Dart electronics module, three versions |
| 65-69 | Dart body design: straight tail, spiral tail, TPU |
| 70-71 | Printing, weighing and assembly quality control |
| 71-72 | Launcher tuning procedure |
| 72-75 | Venue temperature, two-person spotting, worked aim correction |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
