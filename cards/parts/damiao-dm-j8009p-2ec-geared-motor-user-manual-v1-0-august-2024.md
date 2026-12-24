# Damiao DM-J8009P-2EC geared motor user manual V1.0 (August 2024)

<!-- source: https://github.com/da-zhexue/wheelleg_dm -->
<!-- section: parts/motors -->
<!-- about: Manual for the Damiao DM-J8009P-2EC 9:1 geared motor (20 N·m rated, 40 N·m peak): wiring, CAN frames, control modes, fault codes and limits. -->

Manufacturer manual by Damiao Technology, dated 2024-08-26, for a 9:1 geared motor with built-in driver and crossed roller output bearing. This copy sits in a repository of unfinished wheel-legged robot code. It covers wiring, CAN frames, control modes, fault codes and ratings.

[Chinese PDF](https://raw.githubusercontent.com/da-zhexue/wheelleg_dm/main/Module/motor/DAMIAO/DM8009P/DM-J8009P-2EC%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6V1.0.pdf) · [Repo](https://github.com/da-zhexue/wheelleg_dm) · 8 pages · Damiao Technology (manufacturer)

## Key points

- Ratings: 20 N·m rated and 40 N·m peak torque, 20 A rated and 50 A peak current, 100 rpm rated speed. No-load speed is 160 rpm at 24 V and 320 rpm at 48 V.
- Size and electrical data: 98 mm outer diameter, 61.7 mm high, about 930 g, 21 pole pairs, 80 uH phase inductance, 0.145 ohm phase resistance.
- The P version has a crossed roller output bearing. The plain DM-J8009-2EC uses a thin-wall deep groove ball bearing instead.
- Two 14-bit magnetic encoders give absolute output shaft position within one turn, and it survives a power loss. Turns beyond one are not covered by that claim.
- Connectors: XT30 for power (24 V nominal, 24-48 V supported), 2-pin GH1.25 for CAN, 3-pin GH1.25 for the debug UART at 921600 bps. The cables are in the box.
- CAN uses standard frames at a fixed 1 Mbps. Command IDs are the motor ID for MIT mode, 0x100 + ID for position-speed mode and 0x200 + ID for speed mode; the last two take little-endian floats in rad and rad/s.
- MIT mode packs position (16 bit), speed, Kp, Kd and feedforward torque (12 bit each) into 8 bytes. Kp spans 0-500 and Kd 0-5; the position, speed and torque ranges are set in the debug assistant, so firmware scaling must match them.
- In MIT mode, never set Kd to 0 while controlling position: the motor can oscillate or run away. Kp = 0 with nonzero Kd gives speed control, and both at 0 gives pure torque control.
- Feedback has the same layout in every mode: position, speed, torque, MOSFET and winding temperature, plus an error code. Its frame ID is the Master ID, 0 by default.
- Error codes: 8 overvoltage, 9 undervoltage, A overcurrent, B MOSFET overheating, C winding overheating, D communication lost, E overload. Solid green means enabled, solid red disabled, flashing red a fault.
- Protection trips disable the motor. The driver limit is 120 °C; suggested settings are at most 100 °C winding, 52 V and 39 A, with supply no lower than 15 V. A CAN command timeout also disables it.
- For speed mode auto-tuning, the damping factor must be a positive number, usually 2 to 10, with 4.0 recommended. Too low causes overshoot and oscillation; too high slows the rise.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and feature list |
| 3 | Box contents, connectors and wiring |
| 4 | Status light, fault codes, MIT mode |
| 4-5 | Position-speed and speed modes, damping factor |
| 6 | Feedback frame and MIT command frame |
| 7 | Position-speed and speed command frames, debug assistant setup |
| 8 | Full ratings, dimensions, encoder and protection limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
