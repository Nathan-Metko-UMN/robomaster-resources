# RoboMaster 2026 University Series Robot Building Specifications Manual V1.0.0 (21 Oct 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2026 build rules for RMUC and RMUL robots: size, weight, power, shooter, drone, dart and radar limits, plus referee system mounting. -->

The organizing committee's official build and inspection rules for all 2026 RMUC and RMUL robots, plus how to mount every referee system module. This is the first release, V1.0.0; some items are still marked as pending, so check for a later version before freezing a design.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/57e95b804bd0428da573a67932c7f1831761039232691/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.0.0%EF%BC%8820251021%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 103 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Rules numbered S1 to S185 are mandatory, and breaking one can mean rework or disqualification. Unnumbered items are advice. RMUL robots skip the positioning module, the 17 mm fluorescent charging device and the magnetic interference limit on the speed module.
- Weight limits include the battery but not the referee system: hero and engineer 35 kg, infantry, sentry and dart launcher 25 kg, drone 13 kg. The referee system adds about 4.21 kg on a hero, 3.25 kg on infantry or sentry and 3.04 kg on an RMUC engineer.
- Stowed and extended size cubes: infantry and sentry 600 and 800 mm, hero 800 and 1200 mm. The engineer stows in 600 mm and extends to 1200 x 1200 x 1100 mm, or stays inside a 1500 mm sphere centered 480 mm from the support plane. Drone: 1400 x 1400 x 1100 stowed, 1700 x 1700 x 800 extended, pole excluded.
- Ground robots are limited to 300 Wh and 30 V, the drone to 900 Wh and 52 V. Robots must use DJI batteries or dry cells from a proper manufacturer; other lithium packs are allowed only on darts, radar, custom controllers and custom clients.
- Only hero, infantry and sentry may carry a supercapacitor bank, one each, at most 2000 J nominal and 2200 J measured. Other capacitance on chassis power is capped at 10 mF. All three need the supercapacitor management module even with no bank fitted; its XT30 ports are limited to 15 A.
- Power wiring: everything on the Chassis output must lose power when that port is cut, and friction wheel and feeder motors must die with the Ammo-Booster port. Boards on the chassis supply may link to other boards only by signal wires of 24 AWG or thinner, 50 mA total at most.
- Four armor plates face front, back, left and right within 5 degrees, face normal 75 degrees from vertical, lower edge at most 400 mm up. A 60 N upward push may tilt a plate by 2.5 degrees at most. Keep clear 105 degrees below, 120 above and 145 at each side; an engineer may partly block one plate.
- A 17 mm shooter must reach at least 10 Hz and exceed 20 m/s for the fluorescent charging check. Homemade UV boards need 390-410 nm LEDs covering the projectile next in line, with no obvious light leak. The brightness test was still to be published.
- Keep easily magnetized parts out of a 50 mm diameter sphere around the speed module logo, and magnetic parts such as friction wheel motors out of a 100 mm one. The positioning module needs 100 mm from strong magnets or motors and 150 mm from the video link.
- Drones need full propeller guards that survive a 1.2 m/s wall impact and 20 N pushes and stop a 42 mm projectile. They also need a rigid top pole with a ring for the safety rope, a 50 mm drop test, over 1500 mm of upward-facing light strip and a video of a flight of at least 10 s.
- Darts: 0.35 kg without the trigger device, 250 x 250 x 150 mm, 4 Wh, 8.4 V, thrust below weight and one propeller at most. The launcher holds 4 darts, pitches 25-45 degrees and may not push darts directly with compressed air. A video of a launch beyond 5 m is required.
- Copied or open-source robots need at least 1 major redesign (such as wheel type or gimbal layout) or 3 minor ones, plus a change document. Swapping carbon fiber for fiberglass does not count. Third-party finished modules are banned, except drone flight systems.

## Where to look

| Pages | Topic |
|---|---|
| 11 | Mandatory versus advisory rules, RMUL exemptions |
| 12-14 | Batteries, supercapacitor limits, compressed air |
| 14-17 | Remote controllers, radio limits, lasers |
| 18-19 | Appearance, stickers, sponsor areas, shooter basics |
| 20-22 | Custom controller and custom client |
| 22-25 | 17 mm fluorescent charging device, wireless charging |
| 26-29 | Redesign rules for copied and open-source robots |
| 29-34 | Hero, engineer and infantry limits |
| 34-39 | Drone and sentry limits |
| 39-47 | Dart system and radar station |
| 48-56 | Referee module list per robot, main control module |
| 57-64 | Power management module wiring, light bar |
| 65-74 | Armor plate mounting and clear zones |
| 75-83 | Speed module mounting and magnetic limits |
| 83-92 | Field interaction, video link and positioning modules |
| 93-97 | Supercapacitor and laser detection modules, 17 mm adapter drawing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
