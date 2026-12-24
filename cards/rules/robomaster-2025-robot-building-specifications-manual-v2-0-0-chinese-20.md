# RoboMaster 2025 Robot Building Specifications Manual, V2.0.0 (Chinese, 20 June 2025)

<!-- source: https://github.com/SUT-DTS/DJI-database -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2025 RoboMaster build rules: size, weight and power limits per robot, redesign rules, and referee system mounting requirements. -->

Official build and inspection rules (S1-S169) from the RoboMaster Organizing Committee for the 2025 season. V2.0.0 applies to RMUC 2025; RMUL 2025 uses V1.1.0. It covers 2025 only, so check the current season's manual before designing.

[Chinese PDF](https://raw.githubusercontent.com/SUT-DTS/DJI-database/main/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/2025/%E9%80%9A%E7%94%A8%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E4%B8%8E%E5%A2%9E%E8%A1%A5/RoboMaster%202025%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV2.0.0%EF%BC%8820250620%EF%BC%89.pdf) · [Repo](https://github.com/SUT-DTS/DJI-database) · 102 pages · RoboMaster Organizing Committee (DJI) · 2025

## Key points

- Weight limits include batteries but exclude the referee system: hero and engineer 35 kg, infantry and sentry 25 kg, drone 13 kg, dart launcher 25 kg. Referee parts add about 4.21 kg on a hero, 3.25 kg on infantry and 3.47 kg on a sentry.
- Start size / fully extended size in mm: hero 800x800x800 / 1200x1200x1200; engineer 600x600x600 / 1200x1200x1100; infantry 600x600x500 / 800x800x800; sentry 700x700x700 / 800x800x800. The drone may reach 1700x1700x800.
- Ground robots are limited to 300 Wh and 30 V, drones to 900 Wh and 52 V. Robots must use DJI batteries or dry cells; other makers' lithium packs are allowed only on darts, radar and custom controllers.
- Only hero, infantry and sentry may carry a supercapacitor, one bank each, at most 2000 J nominal and 2200 J measured. These robots need the management module even without a bank. Its XT30 ports are limited to 15 A, and the bank must discharge below 1 V.
- Armor plates sit at 75 degrees, aligned to the chassis axes within 5 degrees, with lower edges 60-400 mm above ground. A 60 N upward push may change the angle by 2.5 degrees at most. Bumpers must keep plates from touching a flat wall.
- Around the muzzle speed module, a 50 mm diameter sphere must hold no easily magnetized material, and a 100 mm diameter sphere no magnetic parts such as friction wheel motors (cameras exempt). Magnetic angle error must stay within 2 degrees (RMUL exempt). Barrels inside the module cannot be iron.
- Chassis-power boards must be separate from gimbal and shooter power. Links between them are for communication only: 24 AWG or thinner wire and 50 mA total at most. Bypassing the power management module's monitoring is banned.
- Mount the positioning module level and rigid, with a clear 145 degree view upward, at least 150 mm from the video link module and 100 mm from motors or magnets. Magnets and adhesive mounting are banned.
- Drones need full propeller guards that survive a 1.2 m/s wall impact and a 20 N push, plus a rigid top pole for the safety rope. Inspection includes a 50 mm drop test, and teams must bring a video of at least 10 s of flight.
- Darts: 0.35 kg without the trigger device, 250x250x150 mm, thrust-to-weight below 1, at most one propeller. The launcher holds 4 darts at 25-45 degrees pitch. Pushing darts directly with compressed air is banned.
- A design based on another team's robot needs 1 major change (such as wheel type or gimbal layout) or 3 minor ones (such as a wheelbase change over 10%). Swapping fiberglass for carbon fiber does not count. Third-party finished modules are banned, except drone flight systems.
- V2.0.0 revised the rules on wireless devices, drone navigation lights, extended size, minor redesign, supercapacitor module mounting, armor height and positioning module spacing. It also removed the engineer's wireless charging transmitter.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Change log for V1.0.0 to V2.0.0 |
| 13 | Which rules RMUL robots may skip |
| 14-15 | Batteries, supercapacitor energy, compressed air |
| 16-18 | Controllers, radio limits, optical devices |
| 19-20 | Stickers, appearance, shooter basics |
| 21-26 | Custom controller, UV projectile charger, wireless charging |
| 26-29 | Redesign rules for open-source and finished robots |
| 29-38 | Hero, engineer, infantry, drone and sentry limits |
| 38-46 | Dart system and radar station |
| 47-55 | Referee module list, swap times, main control module |
| 56-61 | Power management module ports and wiring rules |
| 62-74 | Light bar and armor plate mounting |
| 75-83 | Muzzle speed modules, barrels, magnetic limits |
| 83-90 | Field interaction module and video link |
| 91-95 | Positioning and supercapacitor management modules |
| 96-101 | Adapter drawing and armor sticker drawings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
