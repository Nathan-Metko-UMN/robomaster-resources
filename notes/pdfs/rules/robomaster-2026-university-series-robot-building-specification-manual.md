# RoboMaster 2026 University Series Robot Building Specification Manual V1.3.0 (RMUC and RMUL)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2026 RMUC and RMUL robot building rules: size, weight, power and battery limits, redesign rules, and referee system mounting requirements. -->

Official build and inspection rulebook from the RoboMaster Organizing Committee (DJI) for the 2026 season, V1.3.0 dated 9 Feb 2026. It sets limits for every robot type and shows how to mount each referee system module. Applies to RMUC and RMUL; check for a later version.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/715e2519e5384666a5d13edda17c6b831770696773838/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.3.0%EF%BC%8820260209%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 108 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Rules numbered S1 to S193 are mandatory: breaking one can mean a required fix, refusal at inspection or disqualification. Unnumbered items are advice, but the team carries any resulting malfunction or repair cost. RMUL does not use the positioning module, custom client, wireless charging or fluorescent charging device.
- Ground robot limits, weight without referee system: hero 35 kg, 800 mm cube stowed, 1200 mm cube extended; infantry and sentry 25 kg, 600 mm stowed, 800 mm extended. Each may carry 300 Wh at up to 30 V.
- Engineer: 35 kg, 600 mm cube stowed, no shooter. Extended, it must fit either 1200 x 1200 x 1100 mm or a 1500 mm diameter sphere whose center is 480 mm from the plane the robot stands on.
- Drone: 13 kg, 900 Wh, 52 V, 1700 x 1700 x 800 mm extended, not counting the safety pole. It needs full propeller guards that survive a 1.2 m/s wall hit and a 20 N push, a rigid top safety pole, red/blue light strips over 1500 mm long, and a video of a 10 s flight.
- Dart: 0.35 kg without the 39.5 g trigger device, 250 x 250 x 150 mm, at most one propeller, thrust below weight. Launcher: 25 kg, 4 darts, pitch 25-45 degrees; compressed air may not push the dart directly. Bring a video of a launch beyond 5 m.
- Only hero, infantry and sentry may use a supercapacitor module, one each, at most 2000 J nominal and 2200 J measured. The management module's XT30 ports are limited to 15 A, and these robots must fit the module even without capacitors.
- Batteries on robots and the dart launcher must be DJI-made or dry cells; other makers' lithium packs are allowed only on darts, radar, custom controllers and custom clients. Gas bottles: 20 MPa stored at most, 0.8 MPa working.
- Reusing another team's design requires 1 major redesign (such as wheel type or gimbal drive) or 3 minor ones (such as over 10% wheelbase change). Swapping carbon fiber for fiberglass or changing cutouts does not count.
- Third-party finished modules such as arms, chassis, gimbals and shooters are banned. General-market products are exempt if publicly sold before the entry deadline, priced at 5000 RMB or less and not aimed at RoboMaster. Drone flight systems are also exempt.
- Armor plates sit at 75 degrees, one per chassis axis within 5 degrees, lower edge no higher than 400 mm. The face may tilt no more than 2.5 degrees under a 60 N upward push. Hero, infantry and sentry need clear zones of 105 (bottom), 120 (top) and 145 (sides) degrees.
- Chassis power must all pass through the power management module, on boards separate from gimbal and shooter power. Links between them are signal only: 24 AWG or thinner, 50 mA total at most. Shooter motors must lose power when the Ammo-Booster port is cut.
- Around the speed module logo, keep easily magnetized parts out of a 50 mm diameter sphere and magnets such as motors out of a 100 mm one (video link and industrial camera bodies are exempt from the larger). The positioning module needs 100 mm from magnetic parts and 150 mm from the video link.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Change log for V1.0.0 to V1.3.0 |
| 13-15 | Batteries, supercapacitor limits, compressed gas |
| 15-19 | Remote controls, radio limits, lasers and lights |
| 19-21 | Appearance, school logos, sponsor areas, shooter basics |
| 22-25 | Custom controller, custom client, wireless charging |
| 25-28 | 17 mm fluorescent projectile charging device |
| 28-33 | Redesign rules and third-party module limits |
| 33-38 | Size definitions; hero, engineer and infantry limits |
| 38-43 | Drone and sentry limits |
| 44-51 | Dart system and radar station |
| 52-61 | Referee system overview, module counts, main control module |
| 62-69 | Power management wiring and light bar |
| 70-79 | Armor plate mounting and clear zones |
| 80-90 | Speed modules and field interaction module |
| 91-98 | Video link, positioning, supercapacitor management module |
| 99-107 | Laser detection module, adapter drawing, armor stickers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
