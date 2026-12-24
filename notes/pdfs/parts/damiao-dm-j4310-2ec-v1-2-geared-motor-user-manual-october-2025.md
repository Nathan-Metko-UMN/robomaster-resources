# DAMIAO DM-J4310-2EC V1.2 geared motor user manual (October 2025)

<!-- source: https://github.com/da-zhexue/wheelleg_dm -->
<!-- section: parts/motors -->
<!-- about: Manufacturer manual for the DAMIAO DM-J4310-2EC V1.2 geared motor: ratings, CAN frames, registers, fault codes, calibration and tuning. -->

Manufacturer manual, dated 2025-10-22, for the DAMIAO DM-J4310-2EC V1.2 geared motor with built-in driver. The file name marks it as a first draft. This copy sits in an unfinished wheel-legged robot code repository. It covers ratings, CAN protocol, registers, calibration, tuning and firmware updates.

[Chinese PDF](https://raw.githubusercontent.com/da-zhexue/wheelleg_dm/main/Module/motor/DAMIAO/DM4310/DM-J4310-2EC%20V1.2%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6%E5%88%9D%E7%A8%BF%E6%9C%80%E6%96%B0.pdf) · [Repo](https://github.com/da-zhexue/wheelleg_dm) · 43 pages · DAMIAO Technology (manufacturer)

## Key points

- Ratings at 24 V: 3.5 N·m and 120 rpm rated, 200 rpm no-load. Peak torque is 11 N·m at the default 0.8 overcurrent setting and 12.5 N·m at 0.98. The motor is 57 mm in diameter, 46 mm tall, about 300 g, with a 10:1 reduction ratio and 14 pole pairs.
- Two 16-bit magnetic encoders give the output shaft's absolute position within one turn, and it survives power loss.
- The driver is specified for 24-48 V, with limits of 20 V and 65 V. Avoid hot-plugging above 36 V. The advice on voltage protection is stricter: set overvoltage at 32 V or less and keep the supply at 15 V or more.
- There are four control modes: MIT, position-speed, speed, and hybrid force-position. Command frame IDs are the CAN ID plus 0x000, 0x100, 0x200 and 0x300 respectively. The default bus is standard-frame CAN at 1 Mbps.
- The motor only sends feedback when it receives a frame matching its ID. Feedback carries position (16 bit), speed and torque (12 bit each), MOSFET and winding temperatures, and an error code. Keep CAN IDs below 16 so they do not clash with the error bits.
- The last data byte selects the special command, with the other seven bytes 0xFF: 0xFC enable, 0xFD disable, 0xFE save zero position, 0xFB clear errors. The motor powers up disabled, so it must be enabled before it will move.
- In MIT mode, Kp ranges 0-500 and Kd 0-5. Never set Kd to 0 during position control, because the motor can oscillate or run away. With no load, even a small torque command spins it up to maximum speed.
- Register writes over CAN act at once but are lost at power-off unless saved. Saving works only while disabled, takes up to 30 ms, and the flash lasts about 10,000 writes, so do not save in a loop.
- Baud rates run from 125 kbps to 5 Mbps, and anything above 1 Mbps switches the motor to CAN FD replies that a CAN 2.0B controller cannot read. Changing the rate over CAN can fail with several devices on the bus, so set it beforehand.
- Red light flash codes: 3 output encoder calibration, 4 sensor, 5 motor encoder calibration, 8 overvoltage, 9 undervoltage, A overcurrent, B MOSFET overheating, C winding overheating, D lost communication, E overload.
- Motors ship calibrated. Recalibrate after a driver board swap or abnormal vibration, with the motor fixed down and unloaded. Compensation values should stay within ±300; larger ones suggest a wrong pole-pair count, drag or a badly mounted sensor.
- Use DAMIAO's PC tool V2.0.0.0 or later. Writing parameters restarts the driver, so disable the motor first. Do not edit pole pairs or reduction ratio, and unless told otherwise flash only firmware whose version starts with 72.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Ratings, protection limits, speed and torque formulas |
| 6-7 | Torque-speed curve, connectors, mounting dimensions |
| 8 | Status light and fault codes |
| 8-9 | How each control mode works |
| 10-12 | CAN feedback and command frames |
| 12-14 | Enable, disable, zero, clear, and parameter read/write/save |
| 14-15 | Mode switching and CAN baud rates |
| 15-16 | Register list |
| 17-21 | Encoder calibration and parameter identification |
| 22-24 | Parameter meanings in the PC tool |
| 26-32 | MIT mode walkthrough: speed, position, torque |
| 33-37 | Position-speed and speed mode walkthroughs |
| 38-40 | Hybrid force-position mode walkthrough |
| 40-43 | Firmware version check and updates by serial or CAN |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
