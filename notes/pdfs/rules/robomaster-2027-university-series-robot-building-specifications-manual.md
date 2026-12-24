# RoboMaster 2027 University Series Robot Building Specifications Manual V1.0.0 (RMOC)

<!-- source: https://bbs.robomaster.com/wiki/20204847/1969149 -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2027 RMUC and RMUL build rulebook with size, weight and power limits per robot, redesign rules and referee module mounting requirements. -->

The organizing committee's official build and inspection rulebook for 2027 RMUC and RMUL robots, first released 15 October 2026. It sets limits per robot and referee module mounting rules. Items marked S1 to S160 are mandatory; the rest is advice. Check for a newer version, as some items are still pending.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fe96f58dd62543caa97436a233ec3aab1792048283121/RoboMaster%202027%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E7%B3%BB%E5%88%97%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%88%B6%E4%BD%9C%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.0.0%EF%BC%8820261015%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/1969149) · 91 pages · RoboMaster Organizing Committee (DJI) · 2027

## Key points

- A 'heavy robot' class covers both energy unit handling and 42 mm fire; no separate hero or engineer is listed. Limits: 36 kg without the detachable 42 mm shooter, 41 kg with it, 600 mm cube stowed, and 1200 x 1200 x 1100 mm extended or an alternative reach envelope.
- The detachable 42 mm shooter may weigh 6 kg, must fit a 400 mm cube when stowed, carries no battery and may run at up to 140 V. It can only be fitted during the seven-minute match, and its referee wiring must be electrically isolated from the robot.
- Infantry and sentry share the same limits: 28 kg with battery and referee system, 600 mm cube stowed, 800 mm cube extended, one 17 mm shooter, 300 Wh and 30 V. The sentry may have one remote, for debugging only.
- Drones are small, fully automatic and unarmed, with a remote only for emergency stop: 4 Wh, 0.249 kg at most, up to four per hangar. Allowed size shrinks with mass, from a 141 mm cube below 0.15 kg to 60 mm at 0.249 kg. Full propeller cages must block a 17 mm projectile and survive 500 mm drops.
- Supercapacitors: one bank per ground robot, at most 2000 J nominal and 2200 J measured. The referee system's management module sits between the bank and the team's own power control board, with a 15 A limit on its XT30 ports. Heavy, infantry and sentry robots need the module even without a bank.
- Dart: 0.3915 kg, 250 x 250 x 150 mm, 4 Wh, 8.4 V, at most one propeller, thrust-to-weight below 1. Launcher: 25 kg, 1000 x 600 x 1000 mm, pitch 25 to 45 degrees, four darts. Direct compressed-air launch is banned, and a video of a launch beyond 5 m is required.
- Copying another school's robot requires a redesign that meets one 'full' condition (such as a new wheel type or gimbal layout) or three 'partial' ones (such as key parameters changed by over 10%). Swapping fiberglass for carbon plate, or changing only servo or battery models, does not count.
- Ready-made modules are banned unless they are general-market products costing up to 5000 RMB per module or 8000 RMB per system. An onboard computer can qualify by price or by compute: at most 160 TOPS (sparse INT8) and 25 GHz summed base clock. Windows and macOS are not allowed on robots.
- Armor plates face the four chassis axes within 5 degrees, with the hit face leaning 15 degrees from vertical (its normal is 75 degrees from straight down). A 60 N upward push may tilt a plate by 2.5 degrees at most. Lower edges stay within 400 mm of the ground and 100 mm of each other. Bumpers must keep plates off walls.
- RMUC 17 mm shooters need an ultraviolet charging device for glowing projectiles, with no obvious light leakage; team-made boards must use 390 to 410 nm LEDs. The shooter must reach at least 10 Hz and over 20 m/s. RMUL robots need neither this device nor the positioning module.
- Speed module: keep easily magnetized material out of a 50 mm diameter around its logo and magnetic parts such as motors out of 100 mm. The barrel section inside it cannot be iron or other easily magnetized material. Magnetic parts may shift its angle reading by no more than 2 degrees in RMUC.
- Power wiring: chassis boards must be separate from gimbal and shooter supplies, linked only by signal wires of 24 AWG or thinner carrying 50 mA at most. Loads fed from a battery through a relay must still cut off with the matching referee output, or it counts as cheating.

## Where to look

| Pages | Topic |
|---|---|
| 11-13 | Batteries, supercapacitor limits, compressed gas |
| 13-16 | Remotes, wireless bands, lasers and displays |
| 16-18 | Appearance, edge rounding, logos and sponsor ads |
| 18-21 | Shooter rules, custom terminal, 17 mm charging device |
| 21-24 | Redesign rules for copied or open-source robots |
| 24-26 | Ready-made product limits and onboard computers |
| 27-30 | Heavy robot and detachable 42 mm shooter |
| 30-32 | Infantry and sentry limits |
| 32-36 | Drone and hangar |
| 36-42 | Dart, dart launcher and trigger device |
| 42-44 | Radar station |
| 45-53 | Referee modules per robot; main control module |
| 54-61 | Power management module wiring; light bar |
| 61-68 | Armor plate mounting and clear zones |
| 69-77 | 17 mm and 42 mm speed modules |
| 78-87 | Field interaction, video link, positioning, supercapacitor modules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
