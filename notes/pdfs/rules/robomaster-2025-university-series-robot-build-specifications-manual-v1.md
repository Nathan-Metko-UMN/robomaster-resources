# RoboMaster 2025 University Series Robot Build Specifications Manual V1.1.0 (RMOC)

<!-- source: https://bbs.robomaster.com/wiki/8337157/555609 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2025 robot build rules: size, weight, power and battery limits for every robot type, plus how to mount each referee system module. -->

Official 2025 build and inspection rulebook from the RoboMaster Organizing Committee, V1.1.0 effective 2024-12-25, covering RMUC and RMUL. It has 172 numbered rules (S1-S172). It applies to the 2025 season only, so check the current manual before designing to these limits.

[Chinese PDF](https://terra-1-g.djicdn.com/b2a076471c6c4b72b574a977334d3e05/RoboMaster%202025%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.1.0%EF%BC%8820241025%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/8337157/555609) · 102 pages · RoboMaster Organizing Committee (DJI) · 2025

## Key points

- Ground robot limits (start size / max extended, mm; weight without referee system): hero 800x800x800 / 1200 cube, 35 kg; engineer 600x600x600 / 1200x1200x1100, 35 kg; infantry 600x600x500 / 800 cube, 25 kg; sentry 700 cube / 800 cube, 25 kg. All are capped at 300 Wh and 30 V.
- Drone: 13 kg, 1700x1700x800 mm (height excludes the tether rod), 900 Wh, 52 V, one 17 mm shooter. It needs full propeller guards that hold up to a 20 N push and a 1.2 m/s wall impact, a rigid top tether rod, a remote emergency motor stop, and a video showing at least 10 s of flight.
- Dart: 0.35 kg plus a 20 g trigger device, 250x250x150 mm, 4 Wh, 8.4 V, one propeller at most, thrust-to-weight below 1. The launcher holds 4 darts, weighs up to 25 kg and pitches 25-45 degrees. Pushing darts directly with compressed air is banned.
- RMUL waives several RMUC rules: no positioning module, no 17 mm UV charging device, no speed-module magnetic interference limit, and the sentry need not shoot. An RMUL engineer carries only the main controller, power management and video link modules.
- Supercapacitors are allowed only on hero, infantry and sentry, one bank each, at most 2000 J rated and 2200 J measured. The capacitor management module is mandatory on those robots even with no bank fitted; its XT30 ports take 15 A continuous and 30 A peak.
- Robots must run on DJI batteries or dry cells from established makers. Third-party lithium packs are allowed only on darts, the radar station and custom controllers. Compressed gas is limited to 20 MPa stored and 0.8 MPa working pressure, with certificates ready to show.
- Chassis power wiring must be isolated: a board fed by the Chassis port may not connect to any other power management output. Links to other boards may only carry communication, on 24 AWG or thinner wire with at most 50 mA total.
- Armor plates mount on the official type A bracket, with the hit face normal 75 degrees from vertical. Lower edges sit 60-400 mm above ground and differ by at most 100 mm. A 60 N upward push may change the plate angle by no more than 2.5 degrees.
- Armor must stay unobstructed within 105 degrees at the lower edge and 145 degrees at the top and sides. On the engineer, one of the four plates may be partly blocked beyond 150 mm above it or 170 mm to its sides.
- Speed modules go at the end of the shooter, and barrels inside them cannot be steel or other magnetizable material. Keep magnetizable parts outside a 50 mm diameter sphere centered on the logo, and magnetic parts such as friction wheel motors outside a 100 mm diameter sphere.
- Wireless charging is new in V1.1.0 and RMUC only: 80 W maximum, 100-148.5 kHz, 30 mm range, and a protocol handshake before power flows. Transmitters go on the engineer or in the supply zone; receivers go on hero, infantry or sentry.
- Reusing another team's robot design requires at least 1 major redesign (such as a new wheel type) or 3 minor ones (such as a wheelbase change over 10%). Swapping carbon fiber for fiberglass or changing cover shapes does not count. Third-party finished modules are banned, except drone flight systems.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Change log for V1.1.0 |
| 12 | Rules waived for RMUL |
| 13-14 | Batteries, supercapacitor and compressed gas limits |
| 15-16 | Control links and approved remotes |
| 17-19 | Optics, stickers, appearance and shooter rules |
| 19-21 | Custom controller |
| 21-25 | 17 mm UV charging device and wireless charging |
| 25-28 | Redesign rules for open-source and finished robots |
| 28-32 | Hero, engineer and infantry limits |
| 32-38 | Drone and sentry limits |
| 38-46 | Dart system and radar station |
| 47-51 | Referee module swap times and modules per robot |
| 51-64 | Main controller, power management and light bar mounting |
| 65-74 | Armor plate mounting and keep-clear angles |
| 75-83 | Speed module mounting and magnetic limits |
| 83-96 | RFID, video link, positioning and capacitor modules; adapter drawing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
