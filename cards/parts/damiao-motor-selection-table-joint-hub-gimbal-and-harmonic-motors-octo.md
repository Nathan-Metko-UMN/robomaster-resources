# Damiao motor selection table: joint, hub, gimbal and harmonic motors, October 2026

<!-- source: https://github.com/dmBots/dmBot -->
<!-- section: parts/motors -->
<!-- about: Damiao's October 2026 spec table for its joint, hub, gimbal, harmonic and direct drive motors, with torque, weight, electrical constants and default CAN ranges. -->

Two-page spec table from the motor maker Shenzhen Damiao Technology, data dated 2026-10-28. It compares the company's motor modules by torque, speed, size, weight, voltage, current, electrical constants and default CAN ranges. It is a vendor datasheet, not a RoboMaster rules document.

[Chinese PDF](https://raw.githubusercontent.com/dmBots/dmBot/master/2026%E5%B9%B4-%E8%BE%BE%E5%A6%99%E7%A7%91%E6%8A%80-%E4%BA%A7%E5%93%81%E9%80%89%E5%9E%8B%E8%A1%A8-2026-10-28.pdf) · [Repo](https://github.com/dmBots/dmBot) · 2 pages

## Key points

- Model names decode simply: DM-J joint motor, S separate motor, H hub motor, G hollow gimbal motor, JH harmonic joint motor, D direct drive. For J motors the digits give stator diameter plus reduction ratio, and 2EC means two encoders with CAN.
- Small joints: J4310 V1.1 gives 3 Nm rated and 7 Nm peak at about 306 g. V1.2 has the same size and weight but gives 3.5 and 12.5 Nm, and its drive current limit doubles from about 10 A to 20.5 A.
- J4340 uses a 40:1 ratio at about 362 g. The original is 9 Nm rated and 27 Nm peak; V1.1 is 12 and 40 Nm. No-load speed is only 52.5 to 56 rpm at 24 V, and about double at 48 V.
- Large joints: J8009P is 20 Nm rated and 40 Nm peak at about 950 to 963 g. J10010L is 40 and 120 Nm at about 1375 g. J10422P is 100 and 400 Nm at about 2700 g and is listed for 48 V only.
- High torque for the weight: J6248P (48:1) gives 30 Nm rated and 97 Nm peak at about 660 g, but its rated speed is only 40 rpm. J8520P (20:1) gives 50 and 176 Nm at about 1392 g, with a rated speed of 120 rpm.
- Hollow gimbal motors have a 1:1 ratio: G6220 is 1.3 Nm rated at about 494 g, with 2.7 Nm peak at 24 V or 4.9 Nm in the 48 V version. G8518 is 1.9 Nm rated and 8.78 Nm peak at about 831 g.
- Hub motors: H6215 is 1 Nm rated and 2 Nm peak at about 360 g. H65 is 6 Nm rated and 21.5 Nm peak at about 3150 g. H3510 is a 116 g unit with 0.1 Nm rated torque.
- Separate geared motors: S3519 (about 19.2:1) gives 3.5 Nm rated at 395 rpm and about 396 g. S2325 (25:1) gives 1.35 Nm at 380 rpm and about 172 g. Both use Hall incremental encoders.
- Harmonic joints come in 51:1 (40 rpm rated) and 101:1 (20 rpm rated). They run from JH11-51 at 3.2 Nm rated, 7.8 Nm peak and about 345 g, up to JH20-101 at 50 Nm rated, 102 Nm peak and about 1434 g.
- Each model lists default PMAX (rad), VMAX (rad/s) and TMAX (Nm), normally the scaling ranges for CAN messages. They differ by version: VMAX is 8 for J4340 and 10 for J4340 V1.1. Phase resistance, inductance, flux linkage, rotor inertia and torque constant are also given, useful for simulation.
- Check the supply range before choosing: most 24 V versions are listed for 15 to 32 V (J3507 only to 30 V), and their 48 V versions for 15 to 52 V. J8520P and J10422P need 20 to 65 V. All models support CAN and CAN FD; only D5730-1EE also lists EtherCAT.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Joint motors (DM-J), from J3507 to J10422P |
| 1 | Separate geared motors (DM-S3519, DM-S2325) |
| 1 | Small hub motors (DM-H6215, DM-H3510) |
| 2 | Large hub motors (DM-H65, DM-H55) |
| 2 | Hollow gimbal motors (DM-G6220, DM-G8518) |
| 2 | Harmonic joint motors (DM-JH11 to JH20) |
| 2 | Direct drive motors (DM-D5730) and data date |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
