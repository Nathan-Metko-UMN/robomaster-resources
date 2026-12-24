# Hello World (Zhejiang University) 2026 gooseneck infantry gimbal report

<!-- source: https://bbs.robomaster.com/article/1937989 -->
<!-- section: mechanical/gimbal -->
<!-- about: Zhejiang University's 2026 infantry gimbal report, with detailed numbers for the gooseneck ammo feed, shooter, axes, wiring and repairs. -->

A 45-page open-source technical report by Zhejiang University's Hello World team on the shared infantry gimbal for its 2026 omni wheel-legged and serial-leg balancing infantry. It covers axes, ammo feed, shooter, wiring, design priorities and repair. The design builds on Shanghai Jiao Tong University's 2025 release.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/238b775f71df4c689cce30e2fa1f6b621788488518182/RM2026-%E6%AD%A5%E5%85%B5%E9%80%9A%E7%94%A8%E9%B9%85%E9%A2%88%E4%BA%91%E5%8F%B0%E5%BC%80%E6%BA%90%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-%E6%B5%99%E6%B1%9F%E5%A4%A7%E5%AD%A6Hello%20World%E6%88%98%E9%98%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/1937989) · 45 pages · Hello World, Zhejiang University · 2026

## Key points

- Headline figures: 5.77 kg measured, pitch -25 to +35 deg, 20 Hz normal and 25 Hz maximum fire rate. No jams in 1000 rounds at either rate, but empty feeds were 5 per 100 at 20 Hz and 18 per 100 at 25 Hz.
- Reported spread (horizontal x vertical) is 44 x 62 mm at 3 m, 80 x 66 mm at 5 m, 114 x 94 mm at 8 m and 178 x 126 mm at 10 m. The 8 m group fits inside a 140 x 125 mm small armor plate.
- Yaw uses an RAU4005 crossed roller bearing clamped on four faces, with a 0.2 mm gap left between the clamping parts so the bearing takes all the force. The timing belt is 1:1 (36T HTD-5M) so the motor encoder gives one unique yaw position.
- Pitch uses paired flange bearings on shoulder bolts. Keep only 0.1-0.2 mm between the two bearings, using thin shims; an early version with about 0.5 mm turned stiffly and later broke bearing flanges.
- The feeder is a single-layer, 10-tooth side-exit wheel with a one-piece machined fork. An MG4005E-i10v3 motor replaced the M2006, whose gearbox developed play after about two days and which lacks the dual absolute encoders.
- Feed path numbers: 17.5-18 mm clearance for 16.8 mm projectiles, 24 mm corner radius (at least 17 mm advised), and small bearings standing 0.2-0.5 mm proud of the carbon fiber plate with 0.2-0.3 mm between them.
- To draw the gooseneck joint, fit a spline slot for the guide pin at the lowest, middle and highest pitch angles. The team allowed 1 deg extra travel per side and found that slightly too little. The moving guides are 304 stainless steel.
- The shooter has two friction wheels with steel hubs and 45A polyurethane, set 73.20 mm apart for the national finals. The wheels soften in summer, so check hardness in summer conditions and test spread at venue temperature.
- The single-shot stop is two V624ZZ bearings 28.80 mm apart. The author admits bearing play makes centering inconsistent, and suggests about 1 mm of free travel before the friction wheels, though this is untested.
- A two-cluster pattern on the target usually means projectiles are touching the barrel or speed module. Rollovers can bend the long barrel front, so the team moved toward a shortened barrel with the speed module on an adapter plate.
- Camera dropouts came from the onboard computer's loose USB-A port; sometimes a single shot caused one. The fix is a printed PLA clamp with foam tape over the plug, plus a cable tied down at the right length.
- Known weak spots: the 12 mm square carbon tube holding the positioning module snaps at its clamp after repeated falls, the onboard computer mount is awkward to service, and the yaw motor is hard to replace.
- Most hard jams came from debris in the feed path, such as zip ties, screws, hot glue or stuck projectiles. The feeder and corner section come off together after unplugging the motor and removing four M3 screws.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Performance table: weight, pitch range, fire rate, capacity, inertia, spread |
| 5-7 | Yaw bearing clamping and timing belt drive |
| 7-10 | Pitch bearings, shoulder bolts, shims and parallelogram linkage |
| 12-16 | Magazine, feeder wheel, motor choice and housing material |
| 16-21 | Corner section, gooseneck joint drawing method and cross-section transitions |
| 21-24 | Empty feeds, double shots, jams, single-shot stop and friction wheels |
| 25-26 | Projectile lighting module and barrel |
| 26-28 | Spread testing and how to read the patterns |
| 28-30 | Gimbal head, onboard computer mount, positioning bracket and crossbeam |
| 31-34 | Wiring layout, slip ring, camera cable and connector protection |
| 34-39 | Design priorities, load cases, weight reduction and gravity compensation |
| 39-41 | Quick-release modules and design tips |
| 41-44 | Inspection checklist, loose axes, jams and common failures |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
