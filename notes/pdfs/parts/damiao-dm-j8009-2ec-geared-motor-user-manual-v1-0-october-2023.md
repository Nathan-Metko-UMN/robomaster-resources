# DAMIAO DM-J8009-2EC geared motor user manual V1.0 (October 2023)

<!-- source: https://github.com/jeffrey070318/infantry_balance_test -->
<!-- section: parts/motors -->
<!-- about: Manual for the DAMIAO DM-J8009-2EC 9:1 geared motor (20 N·m rated, 40 N·m peak), with CAN frame formats, control modes, fault codes and protection limits. -->

Manufacturer manual, dated 2023-10-15, for DAMIAO's DM-J8009-2EC, a 9:1 geared motor with a built-in driver. The copy sits in a public balancing infantry test repository. It covers wiring, control modes, CAN frames, fault codes and ratings.

[Chinese PDF](https://raw.githubusercontent.com/jeffrey070318/infantry_balance_test/main/%E9%87%8D%E8%A6%81%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/DM-J8009-2EC%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6V1.0.pdf) · [Repo](https://github.com/jeffrey070318/infantry_balance_test) · 8 pages

## Key points

- Ratings: 20 N·m continuous and 40 N·m peak, at 20 A rated and 50 A peak current. The motor weighs about 896 g, with a 98 mm outer diameter and 61.7 mm height.
- Speed depends on supply voltage. At 24 V it is rated for 100 rpm (160 rpm no-load); at 48 V this doubles to 200 rpm (320 rpm no-load).
- Two 14-bit magnetic encoders give absolute output shaft position within one turn, so that position survives a power cut. Motor constants: 21 pole pairs, 61 uH phase inductance, 0.09 ohm phase resistance.
- Connections: XT30 for power, a 2-pin GH1.25 for CAN at 1 Mbps, and a 3-pin GH1.25 for the setup UART at 921600 baud. Parameters and firmware updates go through DAMIAO's PC debugging tool.
- MIT mode packs position (16 bits) and velocity, Kp, Kd and feedforward torque (12 bits each) into one 8-byte frame sent to the motor's CAN ID. Kp spans 0 to 500 and Kd 0 to 5; the other ranges are set in the PC tool.
- In MIT mode, zero Kp with nonzero Kd gives speed control, and zero for both gives pure torque control. Never set Kd to 0 while controlling position: the manual warns of oscillation or loss of control.
- Position-speed mode uses ID 0x100 + CAN ID and speed mode uses 0x200 + CAN ID. Both take little-endian floats in rad and rad/s. In position-speed mode, the speed value is the cruise limit of a trapezoidal profile.
- For automatic speed-loop tuning, the damping factor must be positive, usually 2 to 10, with 4.0 recommended. Too low causes oscillation and overshoot; too high slows the rise time.
- Feedback has the same layout in every mode: motor ID plus fault code, position, speed, torque, MOSFET temperature and winding temperature. Its frame ID (Master ID) defaults to 0 and is set in the PC tool.
- Fault codes: 8 overvoltage, 9 undervoltage, A overcurrent, B MOSFET overheating, C winding overheating, D lost communication, E overload. Steady green means enabled, steady red disabled, flashing red a fault.
- The motor disables itself on a fault. The driver trips at 120 °C; suggested upper settings are 100 °C for the windings, 52 V and 39 A. The supply must be at least 15 V, and missing CAN commands also trigger a disable.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and feature list |
| 3 | Box contents, connectors, mounting |
| 4 | LED states, fault codes, MIT mode |
| 5 | Position-speed and speed modes, damping factor |
| 6 | Feedback frame and MIT control frame |
| 7 | Position-speed and speed frames, PC tool setup |
| 8 | Ratings, motor constants, protection limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
