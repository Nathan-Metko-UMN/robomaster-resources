# HKUST ENTERPRIZE Serial-Leg Balancing Infantry, Mechanical Design (RM2025)

<!-- source: https://bbs.robomaster.com/article/764738 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: HKUST ENTERPRIZE's 2025 serial-leg balancing infantry: chassis, legs, gooseneck gimbal, shooter and center feed, with part choices and known faults. -->

Mechanical write-up of the serial-leg, wheel-legged balancing infantry built by HKUST's ENTERPRIZE team for the 2025 season. Covers the chassis, legs, gooseneck gimbal, shooter and center ammo feed, with known faults and suggested fixes.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/780260709d1a4467bcf6c8dacdb5c5f21754978028227/%E9%A6%99%E6%B8%AF%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%E4%B8%B2%E8%81%94%E8%85%BF%E6%AD%A5%E5%85%B5%E6%9C%BA%E6%A2%B0%E5%BC%80%E6%BA%90%E6%96%B9%E6%A1%88.pdf) · [Forum post](https://bbs.robomaster.com/article/764738) · 19 pages · ENTERPRIZE, Hong Kong University of Science and Technology (HKUST) · 2025

## Key points

- Why serial legs: 2025 added 20 cm highway steps and a double step, which did not suit the team's older five-bar parallel legs. Infantry count also fell from 3 to 2, so each robot needed to carry more ammo.
- Design goals: self-righting from any fall, 80% ramp jump success, over 800 projectiles, climbing two steps in a row, and over 60% auto-aim hits while spinning. These are targets; the document gives no measured results for most of them.
- Core specs: 24.1 kg total (gimbal 3.1 kg, chassis 21 kg). Hip motors are LK 8016E-i36, wheel motors are 3508 with a homemade 3542/238 gearbox, and yaw and pitch both use DM4310.
- Frame: two 30x35 mm aluminum main beams plus four cross tubes, joined by CNC inserts. The power management module sits 16 mm from the RFID module; foil shielding behind the RFID kept scanning stable in tests.
- Hip shaft: two F6809 flanged bearings instead of a crossed roller bearing, for load, low drag and cost. Screw clamping can make them bind, so the team suggests same-size angular contact bearings. Use 7075 tube with 2 mm wall; holes in 6061 deform.
- Legs: 12 mm fiberglass plates, 800 mm maximum extension, 300 N undamped gas springs. A hard stop is essential, or the leg can pull the gas spring apart. A second version adds wire channels and polyurethane bumpers, but the robot competed with version one.
- Wheels: CNC polyurethane (80A) had poor concentricity, and electric skateboard tires were heavy and wore quickly. The team settled on 116 mm hexroll rubber-coated wheels at 60A.
- Gimbal: belt-driven yaw on an RA5008 crossed roller bearing, and no gravity compensation on pitch. Use F686 or larger pitch flange bearings. The 0.8 mm sheet steel cover costs about 30 yuan; 0.5 mm bent in hard impacts.
- Shooter: 60 mm friction wheels with 55A polyurethane, 73.4 mm center distance. Two U-groove bearings guide the projectile until it touches the wheels. A metal-printed part (about 55 yuan) keeps the speed-measuring module concentric.
- Center feed: a stable 25 Hz, based on open designs from Central South University and Guangdong University of Technology. Changes include three preloaded projectile layers, CNC gears, 1 mm stainless sheet, and one spare slot in the 9-slot feeder wheel to prevent jams.
- Admitted weak points: the chassis was never iterated because of time and cost, the central hip CNC part is heavy, and XT30 connectors clash with a CNC part in the released drawings. The team recommends a one-piece C-shaped chain tensioner and bicycle headset bearings.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule changes, reasons for serial legs, design goals |
| 4 | Core specs and motors |
| 5-6 | Frame, hip shaft and bearings |
| 6 | Chain tensioning |
| 7-8 | Leg structure, gas springs, version two changes |
| 8 | Wheels, gearbox, light bar and UWB placement |
| 9-11 | Gooseneck gimbal, yaw and pitch drives |
| 11-13 | Covers, wiring and slip ring |
| 13 | Gooseneck ammo path |
| 13-14 | Shooter and speed-measuring module |
| 15 | Center ammo feed |
| 18 | References to related open-source designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
