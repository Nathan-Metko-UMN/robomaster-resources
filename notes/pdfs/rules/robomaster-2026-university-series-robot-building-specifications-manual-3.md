# RoboMaster 2026 University Series Robot Building Specifications Manual V1.3.0 (9 Feb 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809872 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2026 rulebook for RMUC and RMUL robots: size, weight, power and laser limits, redesign rules, and how to mount every referee system module. -->

The official build and inspection rulebook from the RoboMaster Organizing Committee for the 2026 RMUC and RMUL. It sets size, weight, power, laser and radio limits for every robot and says how to mount each referee system module. Check for a version newer than V1.3.0 before you build.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0af874e7e10a4f9eb7c3c4872e47f03b1770636018010/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.3.0%EF%BC%8820260209%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809872) · 108 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Clauses marked S1 to S193 are mandatory: breaking one can mean refusal, forced rework or disqualification. Unmarked clauses are advice, but the team carries any resulting damage or malfunction. Clauses tied to robots, props or rules that RMUL lacks do not bind RMUL robots.
- Weight limits include the battery but not the referee system: hero 35 kg, engineer 35 kg, infantry 25 kg, sentry 25 kg, drone 13 kg, dart launcher 25 kg. A dart may weigh 0.35 kg without its trigger device.
- Stowed / extended limits in mm: hero 800 cube / 1200 cube; infantry and sentry 600 cube / 800 cube; drone 1400x1400x1100 / 1700x1700x800, guard rod excluded. Engineer stows in a 600 cube and extends within either 1200x1200x1100 or a sphere 1500 mm in diameter.
- Ground robots are capped at 300 Wh and 30 V, drones at 900 Wh and 52 V. Robots and the dart launcher may use only DJI batteries or dry cells from qualified makers; other makers' lithium packs are allowed only on items such as darts, radar and custom controllers.
- Only hero, infantry and sentry may carry a supercapacitor module, one each, at most 2000 J nominal and 2200 J measured. These robots need the management module even with no supercapacitor fitted; its XT30 ports are limited to 15 A.
- Chassis power wiring must stay separate from gimbal and shooter boards. Links between them may only carry communication, on 24 AWG or thinner wire with 50 mA total at most. Shooter motors must lose power when the Ammo-Booster port switches off.
- Each armor plate is tilted so that its normal is 75 degrees from vertical, and it faces a chassis axis within 5 degrees. Lower edges stay at most 400 mm above ground and within 100 mm of each other in height. A 60 N upward push may tilt a plate by no more than 2.5 degrees.
- Drones need full propeller guards that survive a 1.2 m/s wall impact and a 20 N push and stop a 42 mm projectile. They also need a rigid top rod with a safety rope, a remote emergency motor stop, and video proof of a flight of at least 10 s.
- Third-party finished modules such as arms, chassis, gimbals and shooters are banned. General market products are exempt if publicly sold, not made for RoboMaster and priced at 5000 yuan or less. Drone flight systems and radar computers are also exempt.
- Reusing another school's design requires at least 1 major redesign (such as a new wheel type or gimbal layout) or 3 minor ones (such as track width changed by over 10%). Swapping carbon fiber for fiberglass or changing cutouts does not count.
- Allowed remotes: DT7, FlySky i6X, WFLY ET08, ET08A, ET16 and ET16S. Onboard computers must run an open-source system such as Linux or an RTOS, not Windows or macOS. The laser emitter goes only on the radar station: one unit, under 1 mW, 730 nm or shorter.
- In RMUL, robots skip the positioning module and the 17 mm fluorescent charging device, and the engineer needs only the main control, power management and video link modules. Custom clients and wireless charging are for RMUC only.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Change log for V1.0.0 to V1.3.0 |
| 13-15 | Batteries, supercapacitor energy limits, compressed air |
| 15-19 | Remotes, radio bands, lasers, visual features |
| 19-21 | Appearance, team colors, sponsor areas, shooter basics |
| 22-25 | Custom controller, custom client, wireless charging |
| 25-28 | 17 mm fluorescent charging device, operating system rule |
| 28-33 | Redesign rules and third-party module limits |
| 33-38 | Hero, engineer and infantry limits |
| 38-43 | Drone and sentry limits |
| 44-51 | Dart system and radar station |
| 52-61 | Module swap times, module counts per robot, main control module |
| 62-69 | Power management wiring and light bar module |
| 70-79 | Armor plate mounting and no-block zones |
| 80-88 | 17 mm and 42 mm speed modules, magnetic interference |
| 88-96 | Field interaction, video link and positioning modules |
| 96-107 | Supercapacitor management, laser detection, armor stickers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
