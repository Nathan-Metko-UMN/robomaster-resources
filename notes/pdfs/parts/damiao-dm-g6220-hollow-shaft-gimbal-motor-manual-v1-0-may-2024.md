# Damiao DM-G6220 hollow-shaft gimbal motor manual V1.0 (May 2024)

<!-- source: https://github.com/dmBots/agv -->
<!-- section: parts/motors -->
<!-- about: Manual for the Damiao DM-G6220 hollow gimbal motor: 24 V ratings, connectors, control modes, CAN frame layouts and protection limits. -->

Manufacturer's manual for the DM-G6220, a hollow direct-drive gimbal motor with built-in driver from Damiao Technology in Shenzhen. V1.0 is dated 2024-05-21. It covers wiring, control modes, CAN frame layouts, limits and ratings.

[Chinese PDF](https://raw.githubusercontent.com/dmBots/agv/master/%E7%A1%AC%E4%BB%B6/model/Four%20wheels%20and%20four%20turns%20SP1.0/3.Model/1.solidworks2022/%E7%94%B5%E6%9C%BA/DM-G6220%E4%B8%AD%E7%A9%BA%E4%BA%91%E5%8F%B0%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6V1.0.pdf) · [Repo](https://github.com/dmBots/agv) · 8 pages

## Key points

- Ratings at 24 V: 1.3 Nm rated and 2.7 Nm peak torque, 2.3 A rated and 5.3 A peak current, 110 rpm rated and 300 rpm no-load speed.
- Direct drive (1:1) with 14 pole pairs, 3.5 ohm phase resistance, 2900 uH phase inductance and a magnetic encoder. It is 68 mm in diameter, 41.5 mm tall and about 493.5 g; the hollow center lets cables pass through.
- Connectors: XT30 for power, GH1.25 2-pin for CAN and GH1.25 3-pin for the debug UART. CAN runs at a fixed 1 Mbps with standard frames; the UART runs at 921600 bps.
- Three control modes: MIT, position-speed (three cascaded loops) and speed. MIT mode with Kp = 0 and nonzero Kd holds a speed; with both gains at 0 it outputs the commanded torque.
- Never set Kd to 0 when controlling position in MIT mode: the manual warns of oscillation or loss of control. Kp range is 0-500 and Kd range is 0-5.
- Command IDs depend on the mode: CAN ID for MIT, 0x100 + ID for position-speed, 0x200 + ID for speed. The last two take little-endian floats in rad and rad/s.
- All modes share one feedback frame, sent on the Master ID (default 0). It carries 16-bit position, 12-bit speed and torque, driver and winding temperatures, and a fault code for problems such as overheating or lost communication.
- Position, speed and torque are scaled linearly to integers. The MIT command ranges are set in the debug assistant, so firmware must use the same limits to decode values correctly.
- For automatic speed-loop tuning, the damping factor must be positive. The usual range is 2-10 and 4 is recommended: too low causes overshoot and speed oscillation, too high slows the rise.
- The motor leaves its enabled state on a fault. Driver overheat trips at 120 C; suggested maximum settings are 100 C winding, 32 V and 9.8 A. Supply must be at least 15 V, and a CAN command timeout also disables it.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and features |
| 3 | Box contents, connectors and wiring |
| 4 | Mounting dimensions and MIT mode |
| 5 | Position-speed and speed modes, CAN basics |
| 6 | Feedback frame, fault codes, MIT command frame |
| 7 | Gain ranges, other command frames, debug assistant setup |
| 8 | Ratings, size, encoder and protection limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
