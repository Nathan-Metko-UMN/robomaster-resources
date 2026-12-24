# RoboMaster 2027 Robot Build Specification, V1.0.0 (RoboMaster Organizing Committee)

<!-- source: https://github.com/Cxy-UwU/rm-2027-rules -->
<!-- section: rules/robot-spec -->
<!-- about: Official 2027 RoboMaster robot build rules: size, weight, power and design-reuse limits for every robot, plus referee system mounting. -->

The organizer's official 2027 build and inspection rules for RMUC and RMUL robots, first released 15 October 2026 as V1.0.0. Items numbered S1 to S160 are mandatory; the rest is advice. Some details are marked as coming later, so check for a newer version.

[Chinese PDF](https://raw.githubusercontent.com/Cxy-UwU/rm-2027-rules/main/public/pdfs/spec_2027.pdf) · [Repo](https://github.com/Cxy-UwU/rm-2027-rules) · 91 pages · RoboMaster Organizing Committee (DJI) · 2027

## Key points

- Heavy robot: grabs energy units and carries a removable 42 mm shooter. Limits: 36 kg without the shooter, 41 kg with it, 600 mm cube stowed, 1200 x 1200 x 1100 mm extended (or an alternative reach box). Shooter: 6 kg, 400 mm cube stowed, 140 V, no battery, mounted only during the seven-minute match.
- Infantry and sentry share the same limits: 28 kg with battery and referee system, 600 mm cube stowed, 800 mm cube extended, 300 Wh, 30 V, one 17 mm shooter. The sentry may have one remote, for debugging only.
- Drones are small, fully automatic and unarmed: 4 Wh, 0.249 kg at most, up to 4 per hangar. Allowed cube side in mm is (0.3225 - mass in kg) / 0.001225, so 141 mm at 0.15 kg or less and about 60 mm at 0.249 kg.
- Drone propellers need a full enclosure with holes under 17 mm that survives 500 mm drops on its bottom, side and top. One remote must be able to stop all drones at once, and losing its signal must stop the propellers. The hangar is 300 x 300 x 200 mm stowed and 600 x 300 x 400 mm extended.
- Supercapacitors: one module per ground robot, 2000 J nominal and 2200 J measured at most. A referee system management module sits between the capacitors and the team's power control board, with a 15 A limit on its XT30 ports. Heavy, infantry and sentry robots must fit it even without capacitors.
- 17 mm shooters need a UV charging device for fluorescent projectiles (not in RMUL). Homemade boards must use 390-410 nm LEDs. The shooter must reach at least 10 Hz and exceed 20 m/s; the brightness test is still to be published.
- Darts: 0.3915 kg, 250 x 250 x 150 mm, 4 Wh, 8.4 V, one propeller at most, thrust-to-weight below 1. The launcher is limited to 25 kg, 1000 x 600 x 1000 mm and 25-45 degrees of pitch. Pushing darts directly with compressed air is banned.
- Armor plates: the line normal to each plate is 75 degrees from vertical, with one plate per chassis axis within 5 degrees. Lower edges stay at or below 400 mm and within 100 mm of each other. A 60 N upward push may change the plate angle by at most 2.5 degrees. Official supports are required and may not be modified.
- Reusing another team's design needs at least 1 major redesign or 3 minor ones. Swapping carbon fiber for fiberglass, changing cutouts, or only swapping motors on a drone or dart launcher does not count. Dart, launcher, hangar and drone are each judged separately.
- Third-party modules are banned unless they are general market products: up to 5000 RMB per module or 8000 RMB per complete system. Onboard computers may instead qualify at up to 160 TOPS (INT8 sparse) and 25 GHz summed core clock. Robot computers that use an operating system need an open-source one, not Windows.
- Wiring: chassis boards must be separate from gimbal and shooter power. Links between them may only carry communication, on 24 AWG or thinner wire, with 50 mA total at most. Shooter motors must lose power when the Ammo-Booster output is cut.
- Magnets: around the speed module logo, no easily magnetized material within a 50 mm diameter and no magnetic parts such as friction wheel motors within a 100 mm diameter, with listed exceptions. The positioning module needs 100 mm clear of magnets and motors, and 150 mm from the video link.

## Where to look

| Pages | Topic |
|---|---|
| 11-13 | Batteries, supercapacitor limits, compressed gas |
| 13-16 | Remotes, wireless limits, lasers and displays |
| 16-18 | Appearance, colors, logos, shooter basics, custom client |
| 19-21 | UV charging device for 17 mm fluorescent projectiles |
| 21-24 | Rules for reusing open-source or existing robot designs |
| 24-26 | Third-party module ban, price and computing limits |
| 27-30 | Heavy robot and removable 42 mm shooter |
| 30-32 | Infantry and sentry limits |
| 32-36 | Drones and hangar |
| 36-42 | Darts and dart launcher |
| 42-44 | Radar station |
| 45-53 | Referee system overview, module counts, main control module |
| 54-61 | Power management module, wiring rules, light bar |
| 61-68 | Armor plate mounting |
| 69-77 | 17 mm and 42 mm speed modules, barrels, magnetic limits |
| 78-87 | Field interaction, video link, positioning, supercapacitor modules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
