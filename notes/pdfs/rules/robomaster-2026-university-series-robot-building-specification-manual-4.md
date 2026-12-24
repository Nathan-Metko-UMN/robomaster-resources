# RoboMaster 2026 University Series Robot Building Specification Manual V1.2.0 (30 Dec 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2026 RMUC and RMUL robot build rules: size, weight, power, redesign and referee module mounting limits, version 1.2.0. -->

Official build and inspection rules from the RoboMaster Organizing Committee for the 2026 season, covering RMUC and RMUL robots. It sets size, weight, power, wireless, laser and design-reuse limits, and how each referee module must be mounted. Check for a newer version before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/e1239c109067453cb6cf3e16bfefc89e1767087230332/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.2.0%EF%BC%8820251230%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 107 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Clauses marked S1 to S190 are mandatory: breaking one can mean refused entry, forced rework or disqualification. Unmarked clauses are advice, but the team bears any resulting loss. Items that do not exist in RMUL are waived there.
- Weight limits include batteries but not referee parts: hero and engineer 35 kg, infantry and sentry 25 kg, drone 13 kg, dart launcher 25 kg, dart 0.35 kg without its trigger device. Referee parts add 4.21 kg on a hero and 3.25 kg on infantry or sentry.
- Stowed / expanded limits in mm: infantry and sentry 600 cube / 800 cube; hero 800 cube / 1200 cube; engineer 600 cube / 1200x1200x1100, or staying inside a sphere 1500 mm in diameter; drone 1400x1400x1100 / 1700x1700x800.
- Ground robots are limited to 300 Wh and 30 V, drones to 900 Wh and 52 V. Lithium packs on robots and the dart launcher must be DJI-made; other makers' lithium is allowed for darts, radar, custom controllers and custom clients.
- Only hero, infantry and sentry may carry a supercapacitor module, one each, at most 2000 J nominal (half C times U squared, using rated voltage) and 2200 J measured. The management module is required even without capacitors, and its XT30 ports are limited to 15 A.
- Power wiring: Chassis-port boards may link to boards on other ports only by 24 AWG or thinner signal wire carrying 50 mA or less in total. Shooter motors, feeder and valves must lose power when the Ammo-Booster port is cut.
- Each armor plate's face normal is 75 degrees from straight down and points along a chassis axis within 5 degrees. A 60 N upward push may tilt it at most 2.5 degrees. Lower edges stay off the ground, no higher than 400 mm, and within 100 mm of each other. Bumpers are required.
- Copying another school's robot requires at least 1 major redesign (such as wheel type, suspension type or gimbal layout) or 3 minor ones (such as over 10% wheelbase change). Swapping carbon fiber for fiberglass or changing cutouts does not count.
- Third-party finished modules such as arms, gimbals, shooters or supercapacitor control boards are banned. General-market products are exempt if publicly sold before the registration deadline, not made for RoboMaster, and at most 5000 RMB each.
- Drones need full propeller guards that survive a 1.2 m/s wall impact and a 20 N push, a rigid top pole for the safety rope, over 1500 mm of upward-facing red/blue light strip, a remote with emergency motor stop, and a video of at least 10 s of flight.
- The 17 mm shooter must reach at least 10 Hz and over 20 m/s. Keep easily magnetized material out of a 50 mm diameter sphere around the speed module logo, and magnetic parts such as friction wheel motors out of a 100 mm one.
- Onboard computers on robots, custom controllers and custom clients must run an open-source operating system such as Linux or an RTOS; Windows and macOS are banned. Remotes are limited to DT7, FlySky i6X and WFLY ET08, ET08A, ET16 and ET16S.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Change log for V1.0.0 to V1.2.0 |
| 13-15 | Batteries, supercapacitors, compressed gas |
| 16-19 | Remotes, radio bands, lasers |
| 19-21 | Armor stickers, appearance, shooter basics |
| 22-25 | Custom controller, custom client, wireless charging |
| 25-28 | 17 mm projectile UV charging device, operating system rule |
| 28-33 | Redesign rules and third-party module ban |
| 34-38 | Hero, engineer and infantry limits |
| 38-43 | Drone and sentry limits |
| 43-51 | Dart system and radar station |
| 52-60 | Referee modules per robot, main controller module |
| 61-68 | Power management wiring and light strip module |
| 69-78 | Armor plate mounting |
| 79-87 | Speed module mounting |
| 87-97 | Field interaction, video link and positioning modules |
| 97-106 | Supercapacitor and laser modules, drawings, stickers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
