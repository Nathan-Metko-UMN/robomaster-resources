# Damiao DM-J8009P-2EC V1.1 geared motor manual, V1.0 (September 2026)

<!-- source: https://github.com/dmBots/DM-J8009P-2EC -->
<!-- section: parts/motors -->
<!-- about: Manual for Damiao's DM-J8009P-2EC V1.1 joint motor (20 Nm rated, 40 Nm peak, 9:1), with ratings, wiring, control modes and CAN frame formats. -->

Manufacturer manual by Damiao Technology (Shenzhen) for the DM-J8009P-2EC V1.1, a 9:1 geared joint motor with built-in driver and crossed roller output bearing. First edition, dated 2026-09-10. Covers ratings, wiring, control modes and CAN frames.

[Chinese PDF](https://raw.githubusercontent.com/dmBots/DM-J8009P-2EC/master/manual/DM-J8009P-2EC%20V1.1%20%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6%20V1.0%202026-09-10.pdf) · [Repo](https://github.com/dmBots/DM-J8009P-2EC) · 11 pages · Damiao Technology (manufacturer)

## Key points

- Ratings: 24 V nominal (24-48 V supported), 20 Nm rated and 40 Nm peak torque, 20 A rated and 40 A peak phase current. Rated speed is 100 rpm at 24 V or 200 rpm at 48 V; no-load maximum is 168 or 335 rpm.
- Size: 98 mm outer diameter, 61.7 mm high, about 950 g. 21 pole pairs, 0.145 ohm phase resistance, 80 uH phase inductance.
- The P version has a crossed roller output bearing; the plain DM-J8009-2EC uses a thin-wall deep groove ball bearing.
- Two 16-bit magnetic encoders give the absolute output position within one turn, so it survives power loss. After power-up the reported position lies between -pi and pi rad.
- Connections: XT30 for power, 2-pin GH1.25 for CAN (1 Mbps default), 3-pin GH1.25 for UART at 921600 bps. The UART port is for setup and firmware updates with Damiao's PC tool.
- Four modes with separate command IDs: MIT (CAN ID), position-speed (0x100+ID), speed (0x200+ID), force-position hybrid (0x300+ID). Hybrid mode adds a current cap to position-speed control.
- The motor sends feedback only when it receives a frame matching its ID. Feedback goes to the Master ID (default 0) and holds position, speed, torque, error code, and MOSFET and winding temperatures.
- MIT mode: never set Kd to 0 during position control, or the motor can oscillate or run away. Kp range is 0-500, Kd 0-5. Position, speed and torque ranges in your code must match the motor's settings, or commands are scaled wrongly.
- A mode change over CAN is lost at power-off unless you send the save command; a change over UART is stored and resets the motor. Set the baud rate before assembly, since changing it over CAN fails with several devices on the bus.
- Protection disables the motor. The driver trips at 120 C; suggested limits are 100 C for the winding, 52 V, and 0.98 of peak current. Supply must stay at or above 15 V, and a CAN timeout also disables it.
- LED: solid green is enabled, solid red is disabled (the power-up default), flashing red is a fault. Error codes: 8 overvoltage, 9 undervoltage, A overcurrent, B MOSFET hot, C winding hot, D communication lost, E overload.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Safety notes and main features |
| 5 | Full ratings table and protection limits |
| 6 | Box contents, connectors, mounting dimensions |
| 7 | LED states, fault codes, MIT and position-speed modes |
| 8 | Speed and hybrid modes, mode switching, CAN basics |
| 9 | Baud rate changes and feedback frame |
| 10 | MIT command frame and float/integer conversion code |
| 11 | Position-speed, speed and hybrid command frames |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
