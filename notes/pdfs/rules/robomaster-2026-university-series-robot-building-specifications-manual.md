# RoboMaster 2026 University Series Robot Building Specifications Manual V1.4.0 (RMOC)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809871 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2026 build and inspection rules: size, weight, power, redesign limits and referee system mounting for every RMUC and RMUL robot. -->

Official 2026 build and inspection rules from the RoboMaster Organizing Committee for RMUC and RMUL robots, V1.4.0 (change log date 2026-03-20). It covers limits per robot type, redesign rules and referee system mounting. Items marked S1 to S193 are mandatory; the rest is advice.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/2e43720d34ee4928a6e795445c6842931774267015799/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.4.0%EF%BC%8820260323%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809871) · 108 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Size and weight without referee system: hero 35 kg, 800 mm cube stowed, 1200 mm cube extended. Infantry and sentry 25 kg, 600 mm stowed, 800 mm extended. Engineer 35 kg, 600 mm stowed, then 1200x1200x1100 mm or a 1500 mm sphere. Ground robots are capped at 300 Wh and 30 V.
- Drone: 13 kg, 900 Wh, 52 V, at most 1700x1700x800 mm extended. It needs full propeller guards that survive a 1.2 m/s wall impact and a 20 N push, a rigid safety pole, and a video showing at least 10 s of flight.
- Dart: 0.35 kg without the trigger device, 250x250x150 mm, 4 Wh, 8.4 V, thrust-to-weight below 1. Launcher: 25 kg, 1000x600x1000 mm, 4 darts, pitch 25 to 45 degrees. Compressed air may not push the dart directly, and above 25 m/s the launch may go undetected.
- Supercapacitors: only hero, infantry and sentry, one bank each, 2000 J nominal and 2200 J measured at most. The management module sits between the bank and the team-made power control board, with a 15 A limit on its XT30 ports. These three robots need the module even without a bank.
- Batteries on robots and the dart launcher must be DJI-made or dry cells; other makers' lithium packs are allowed only on darts, radar, custom controllers and custom clients. Compressed gas is limited to 20 MPa stored and 0.8 MPa working, in bottles rated for at least 30 MPa.
- Copying another team's robot requires 1 full redesign condition or 3 partial ones, with a change note submitted. Changing wheel type or suspension type counts as full; over 10% change in wheelbase or track counts as partial; swapping carbon fiber for fiberglass plate counts as nothing.
- Third-party finished modules such as arms, chassis, gimbals and supercapacitor control boards are banned. General market products are allowed if publicly sold before the registration deadline, not aimed at RoboMaster, and priced at 5000 RMB or less.
- Armor plates: fixed rigidly on the official type A bracket, facing 75 degrees from vertical, with at most 2.5 degrees of change at 60 N. Lower edges stay within 400 mm of the ground and 100 mm of each other. Hero, infantry and sentry need clear angles of 105 (bottom), 120 (top) and 145 (sides) degrees.
- Wiring: all chassis drive power must pass through the power management module (22 to 26 V input). Chassis boards must be separate from gimbal and shooter boards, joined only by signal wires of 24 AWG or thinner carrying 50 mA at most. Shooter motors must stop when the Ammo-Booster port is cut.
- The 17 mm shooter must reach at least 10 Hz and exceed 20 m/s for the glow-charging check; RMUL robots do not install the charging device. Speed module: no easily magnetized material within a 50 mm diameter, and no motors or other magnetic parts within 100 mm, or its magnetometer is disturbed.
- Remotes must be 2.4 GHz and from the listed DJI, FlySky and WFLY models; most other wireless devices are banned. Any operating system on board must be open source, such as Linux or an RTOS. Lasers on robots must be Class I; the radar station's laser emitter may be Class II but under 1 mW.
- RMUL differences: no positioning module, and the engineer carries only the main control module, power management module and video link transmitter. Wireless charging (120 W limit) and custom clients are for RMUC only.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Change log, V1.0.0 to V1.4.0 |
| 13-15 | Batteries, supercapacitor and compressed gas limits |
| 15-19 | Remotes, wireless and laser rules |
| 20-21 | Appearance, logos and sponsor areas |
| 21-25 | Custom controller, custom client, wireless charging |
| 26-28 | 17 mm glow-charging device, materials, operating systems |
| 28-33 | Redesign rules and third-party module rules |
| 34-38 | Hero, engineer and infantry limits |
| 38-42 | Drone and sentry limits |
| 43-51 | Dart system and radar station |
| 52-55 | Referee module swap times and modules per robot |
| 56-68 | Main control, power management and light bar modules |
| 69-78 | Armor plate mounting and clear angles |
| 79-87 | Speed module mounting, 17 mm and 42 mm |
| 88-96 | Field interaction, video link and positioning modules |
| 96-107 | Supercapacitor module, laser detection module, drawings, stickers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
