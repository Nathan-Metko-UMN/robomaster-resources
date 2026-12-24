# RoboMaster 2025 University Series Robot Building Specification Manual V1.2.0 (DJI RMOC)

<!-- source: https://bbs.robomaster.com/wiki/8337157/714992 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2025 robot building rules: size, weight and power limits for each robot, plus referee system mounting and wiring requirements. -->

DJI's official 2025 build and inspection rules (S1 to S171) for every robot type, plus referee system mounting. V1.2.0, dated 2025-04-03, applies to RMUC 2025; RMUL 2025 uses V1.1.0. It is a past-season manual, so check the current one before you design.

[Chinese PDF](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/RoboMaster%202025%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.2.0%20%2820250403%29.pdf) · [Forum post](https://bbs.robomaster.com/wiki/8337157/714992) · 103 pages · RoboMaster Organizing Committee (DJI) · 2025

## Key points

- Weight limits exclude the referee system but include batteries: hero and engineer 35 kg, infantry and sentry 25 kg, drone 13 kg. The referee parts add about 4.21 kg on a hero, 3.25 kg on infantry, 3.47 kg on a sentry and 3.04 kg on an RMUC engineer.
- Start size to maximum extended size in mm: hero 800 cube to 1200 cube; engineer 600 cube to 1200x1200x1100; infantry 600x600x500 to 800 cube; sentry 700 cube to 800 cube. The drone may reach 1700x1700x800, not counting its vertical guard rod.
- Ground robots are capped at 300 Wh and 30 V, the drone at 900 Wh and 52 V. Competition robots and the dart launcher may use DJI batteries or dry cells from established makers; other lithium packs are allowed only on darts, radar and custom controllers.
- Only hero, infantry and sentry may carry a supercapacitor, one bank each, up to 2000 J nominal and 2200 J measured. The management module sits between bank and power control board, takes 15 A continuous and 30 A peak, and is required even with no bank fitted.
- Chassis power wiring must stay separate from gimbal and shooter power. Boards on the Chassis output may link to other boards only with 24 AWG or thinner wire, for communication, at 50 mA total or less. Shooter motors and valves must lose power when the Ammo-Booster output is cut.
- Armor plates sit at 75 degrees, within 5 degrees of the chassis axes, lower edge 60 to 400 mm above ground. A 60 N upward push may tilt a plate by at most 2.5 degrees. Keep 105 degrees clear below and 145 degrees clear on the other sides; one engineer plate gets an exception.
- Muzzle speed module: no easily magnetized material within a 50 mm diameter sphere around its logo, and no magnetic parts such as friction wheel motors within 100 mm diameter, apart from the video link and industrial camera bodies. Barrels inside it cannot be iron or any other easily magnetized material.
- RMUC 17 mm shooters need the UV projectile charger, at least 10 Hz fire rate and over 20 m/s. For homemade UV boards the manual suggests 390-410 nm 2835 LEDs, at least 1.5 W, on an aluminum or copper base, baked 2 hours at 120 C before soldering.
- Wireless charging is RMUC only: 80 W maximum transfer, 100-148.5 kHz, 30 mm maximum range, and a protocol match before any power flows. Transmitters go on the engineer or in the supply zone; receivers go on hero, infantry or sentry.
- Darts: 0.35 kg without the 0.02 kg trigger, 250x250x150 mm, 4 Wh, 8.4 V, one propeller at most. The launcher holds 4 darts at 25 to 45 degrees pitch and weighs up to 25 kg. Above 25 m/s the referee system may miss a dart; below 4 V on the trigger a hit may not register.
- A robot based on another team's design needs one major redesign (such as a new wheel type or suspension) or three minor ones (such as wheelbase changed by over 10%). Swapping carbon fiber for fiberglass, or an air cylinder for an electric actuator, does not count.
- The drone needs full propeller guards that hold up to a 20 N push and block 42 mm projectiles, must survive a 1.2 m/s wall impact, and needs a rigid top rod with a safety rope. Teams bring a video of at least 10 seconds of flight to inspection.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Change log for V1.0.0, V1.1.0 and V1.2.0 |
| 12 | Which rules RMUL robots may skip |
| 13-17 | Batteries, supercapacitor energy, compressed air, remotes, lasers |
| 18-21 | Stickers, appearance, shooter and custom controller rules |
| 21-26 | UV projectile charger and wireless charging |
| 26-28 | Redesign rules for open-source and purchased robots |
| 29-33 | Hero, engineer and infantry limits |
| 33-38 | Drone and sentry limits |
| 38-43 | Dart, dart launcher and dart trigger |
| 43-46 | Radar station limits and mounting |
| 47-55 | Module swap times, module count per robot, main control module |
| 56-61 | Power management module ports and wiring |
| 62-74 | Light bar and armor plate mounting |
| 75-83 | 17 mm and 42 mm muzzle speed module mounting |
| 83-93 | Field interaction, video link and positioning modules |
| 94-102 | Supercapacitor module wiring, adapter drawing, armor stickers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
