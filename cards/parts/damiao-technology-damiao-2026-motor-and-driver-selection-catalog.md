# Damiao Technology (DAMIAO) 2026 motor and driver selection catalog

<!-- source: https://github.com/dmBots/dmBot -->
<!-- section: parts/motors -->
<!-- about: Damiao's 2026 catalog with torque, speed, size and weight for its joint, gimbal, hub and harmonic motors, plus drivers, a controller board and an IMU. -->

Manufacturer catalog from Shenzhen Damiao Technology covering its 2026 joint, gimbal, hub, harmonic and direct-drive motors, plus drivers, CAN adapters, an STM32H7 board, a Jetson carrier and an IMU. It is a vendor document, not a team report, and gives no prices.

[Chinese PDF](https://raw.githubusercontent.com/dmBots/dmBot/master/2026-%E8%BE%BE%E5%A6%99%E7%A7%91%E6%8A%80-%E4%BA%A7%E5%93%81%E9%80%89%E5%9E%8B%E6%89%8B%E5%86%8C-2026-10-28.pdf) · [Repo](https://github.com/dmBots/dmBot) · 65 pages · Damiao Technology (vendor) · 2026

## Key points

- Compact joints: DM-J4310-2EC V1.2 is rated 3.5 Nm, peaks at 12.5 Nm, uses 10:1 reduction and weighs about 306 g. The older V1.1 has the same size and mass but only 3 Nm rated and 7 Nm peak, so check the version when ordering.
- Slower, stronger joint in the same 57 mm diameter: DM-J4340-2EC V1.1 gives 12 Nm rated and 40 Nm peak at 40:1, about 362 g. No-load speed is 56 rpm on the 24 V version and 112 rpm on the 48 V version; the pre-V1.1 model is 9 Nm rated and 27 Nm peak.
- Larger joints: DM-J8009-2EC is 20 Nm rated, 40 Nm peak, 9:1, about 896 g. DM-J10010L-2EC is 40 Nm rated, 120 Nm peak, about 1375 g; the full DM-J10010-2EC peaks at 150 Nm and weighs about 1485 g.
- High torque: DM-J6248P-2EC gives 30 Nm rated and 97 Nm peak from 660 g at 48:1. DM-J8520P-2EC gives 50 Nm rated and 176 Nm peak from 1392 g. DM-J10422P-2EC reaches 100 Nm rated and 400 Nm peak at about 2700 g. The last two are listed for 48 V only.
- Separate-driver gearmotors: DM-S3519-1EC is 3.5 Nm rated, 7.8 Nm peak, 395 rpm rated, about 19.2:1, 396 g. DM-S2325-1EC is 1.35 Nm rated, 5 Nm peak, 25:1, about 172 g.
- Hollow-shaft gimbal motors have no reduction: DM-G6220 is 1.3 Nm rated and 493.5 g, with peak torque of 2.7 Nm in the 24 V version or 4.9 Nm in the 48 V version. DM-G8518 is 1.9 Nm rated, 8.78 Nm peak and 831 g.
- Hub motors: DM-H6215 is 1 Nm rated, 2 Nm peak, 360 g, with a built-in driver. DM-H55 (3.5 Nm rated, 9 Nm peak, 2100 g) and DM-H65 (6 Nm rated, 21.5 Nm peak, 3150 g) need an external driver. Harmonic joints run from 3.2 Nm rated (JH11, 51:1) to 50 Nm (JH20, 101:1).
- Reading part numbers: J is joint, S separate driver, H hub, G hollow gimbal, D direct drive, JH harmonic joint. Suffix P means crossed roller output bearing, no letter means deep-groove ball bearing, L is Lite, M is Max; 2E means dual encoder with single-turn absolute output position.
- Control options described are MIT mode, position-speed, speed, combined force-position, and the cyclic synchronous position, speed and torque modes. The vendor also lists automatic pole-pair, phase-order and motor-parameter identification, plus motor and driver temperature protection.
- DM-MC-Board02 controller: STM32H723VGT6, 12-24 V input, 3 CAN FD ports, 2 RS485 ports, SBUS, 4 PWM, onboard BMI088 IMU and two switchable power outputs at 5 A continuous each. It measures 56 x 40 mm and weighs 19.5 g.
- DM-IMU-L1 is a heated BMI088 module with onboard EKF, output over USB, RS485 or CAN at 100-1000 Hz, about 11.5 g. Listed one-hour static drift after calibration is 0.02 deg roll and 0.064 deg pitch but 12.686 deg yaw, so do not rely on its yaw alone.
- Some entries need checking with the vendor: the selection table prints the J8009P V1.1 335 rpm speed as a 24 V figure, while its own page says 48 V. J6216L and J6216P share torque, size and mass, yet list very different currents.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Selection table comparing all motors |
| 7 | Control modes and auto-tuning features |
| 8 | Part number naming rules |
| 9-24 | Small joint motors: J3507, J4310, J4340 |
| 25-32 | Mid and large joints: J6006, J6248P, J8006, J8009, J10010 |
| 33-37 | High-torque and newer joints: J10422P, J8520P, J6216, J4310M |
| 38-39 | Separate-driver gearmotors: S3519, S2325 |
| 40-42 | Hollow gimbal motors: G6220, G8518 |
| 43-48 | Hub motors, with H65 and H55 performance curves |
| 49-56 | Harmonic joint motors: JH11 to JH20 |
| 57-58 | Direct-drive D5730, CAN and EtherCAT versions |
| 59 | Standalone motor drivers DM40 to DM100 |
| 60 | USB-CAN and CAN FD adapters, debug software |
| 61 | STM32H723 controller board |
| 62 | Jetson Orin NX carrier board |
| 63-64 | IMU module |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
