# RoboMaster 2026 University Series Robot Building Specification Manual V1.4.1 (21 April 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2026 rulebook for building and inspecting RMUC and RMUL robots: size, weight, power, redesign rules and referee system mounting. -->

DJI's official build and inspection rulebook for 2026 RMUC and RMUL robots, by the RoboMaster Organizing Committee. Items marked S1 to S192 are mandatory; failing one can bar a robot. Other items are advice. First issued October 2025; this is V1.4.1. Check for later versions and your own event's rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/36eeb3f9ce2b4d0caf551a58151d4cd21776999563305/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.4.1%EF%BC%8820260421%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 107 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Weight limits exclude the referee system; size limits include it. Hero: 35 kg, 800 mm cube stowed, 1200 mm cube extended. Infantry and sentry: 25 kg, 600 mm stowed, 800 mm extended. Engineer: 35 kg, 600 mm stowed, then either 1200x1200x1100 mm or a 1500 mm diameter sphere test.
- Ground robots are limited to 300 Wh and 30 V. Robots and the dart launcher may use only DJI batteries or dry cells from proper manufacturers; other makers' lithium packs are allowed only on darts, radar, custom controllers and custom clients.
- Only hero, infantry and sentry may carry a supercapacitor module, one each, at most 2000 J nominal and 2200 J measured. The management module's XT30 ports are limited to 15 A, and these three robots must fit that module even without a supercapacitor.
- Chassis power may not bypass the power management module (22-26 V input). Boards fed from its Chassis port must stay separate from gimbal and shooter power; links between them are signal only, 24 AWG or thinner and 50 mA or less. Shooter motors must lose power when the Ammo-Booster port is cut.
- Armor plates lean back 15 degrees (face normal 75 degrees from straight up), one per chassis axis direction within 5 degrees. A 60 N upward push may tilt a plate 2.5 degrees at most. Lower edges stay within 400 mm of the ground and 100 mm of each other. Bumpers must keep plates off walls.
- Muzzle speed module: no easily magnetized material within a 50 mm diameter sphere around its logo, and no magnetic parts such as friction wheel motors within 100 mm diameter (video link and industrial camera bodies excepted). Its aiming sight must stay on, and barrels cannot be transparent or magnetizable.
- Drone: 13 kg, 900 Wh, 52 V, 1700x1700x800 mm extended. Needs full propeller guards that survive a 1.2 m/s wall impact and a 20 N push, a rigid top pole plus safety rope, a 50 mm drop test, a remote with emergency propeller stop, and a video showing at least 10 s of flight.
- Dart: 0.35 kg without the trigger device, 250x250x150 mm, 4 Wh, 8.4 V, one propeller at most, thrust below weight. Launcher: 25 kg, 1000x600x1000 mm, 4 darts, pitch 25-45 degrees, no direct compressed-air launch. A video of a shot beyond 5 m is required.
- Reusing another school's or an open-source design requires at least 1 major redesign (wheel type, suspension type, gimbal layout) or 3 minor ones (over 10% track or wheelbase change, new motor reduction ratio). Swapping carbon fiber for fiberglass or changing cover shapes does not count.
- Third-party finished modules such as arms, chassis, gimbals, shooters and supercapacitor control boards are banned. General-market products are allowed if publicly sold before the registration deadline, not made for RoboMaster, and priced at 5000 RMB or less. Drone flight systems and radar computers are exempt.
- Onboard computers running an operating system need an open-source one such as Linux or an RTOS, not Windows or macOS. Robots may carry no radio gear beyond the listed remotes, referee system, wireless charger and radar receiver. Only the radar may carry a targeting laser: one, under 1 mW, 730 nm or shorter.
- RMUL differences: no positioning module, no 17 mm fluorescent charging device, no wireless charging and no custom client. The RMUL engineer needs only the main controller, power management and video link modules.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Change log, V1.0.0 to V1.4.1 |
| 13-15 | Batteries, supercapacitor limits, compressed gas |
| 15-19 | Remote controls, radio limits, lasers and lights |
| 19-21 | Stickers, appearance, sponsor logos, shooter basics |
| 21-25 | Custom controller, custom client, wireless charging |
| 26-28 | 17 mm fluorescent projectile charging device |
| 28-33 | Redesign rules and third-party module limits |
| 34-38 | Hero, engineer and infantry limits |
| 38-42 | Drone and sentry limits |
| 43-51 | Dart system and radar station |
| 52-60 | Module swap times, modules per robot, main controller |
| 61-66 | Power management module ports and wiring rules |
| 66-78 | Light bar and armor plate mounting, blocked-view zones |
| 79-87 | Muzzle speed module and barrel dimensions |
| 88-95 | Field interaction, video link and positioning modules |
| 95-107 | Supercapacitor and laser modules, adapter drawing, stickers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
