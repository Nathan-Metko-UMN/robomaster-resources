# Damiao DM-J4310-2EC geared motor manual V1.0 (discontinued version)

<!-- source: https://github.com/dmBots/DM-J4310-2EC -->
<!-- section: parts/motors -->
<!-- about: Manual for the discontinued Damiao DM-J4310-2EC geared motor: ratings, wiring, control modes, CAN frames, fault codes and protection limits. -->

Manufacturer manual by Damiao (Shenzhen), dated 2022-10-14, for the DM-J4310-2EC, a small 24 V geared motor with built-in driver and CAN control. The file name marks it as discontinued, so check the current manual before using it for a newer motor.

[Chinese PDF](https://raw.githubusercontent.com/dmBots/DM-J4310-2EC/master/manual/%28%E5%81%9C%E4%BA%A7%29DM-J4310-2EC%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6V1.0.pdf) · [Repo](https://github.com/dmBots/DM-J4310-2EC) · 9 pages · Damiao Technology (manufacturer)

## Key points

- Ratings at 24 V: 3 Nm and 2.5 A continuous, 7 Nm and 7.5 A peak, 120 rpm rated, 200 rpm no-load. The reduction ratio is 10:1.
- Size and electrical data: 56 mm outer diameter, 46 mm high, about 300 g, 14 pole pairs, 340 uH phase inductance, 650 mOhm phase resistance.
- Two 14-bit single-turn magnetic encoders give the absolute output shaft angle within one turn, and it survives a power loss.
- Two XT30(2+2) ports each carry power and CAN, so motors can be daisy-chained. A separate 3-pin GH1.25 UART port (921600 bps) is for setup and firmware updates from a PC.
- CAN runs at a fixed 1 Mbps with standard frames. The command ID depends on the mode: CAN ID for MIT mode, 0x100+ID for position-speed mode, 0x200+ID for speed mode.
- MIT mode packs position (16 bit), speed, Kp, Kd and torque (12 bit each) into 8 bytes. Kp spans 0-500 and Kd 0-5; the position, speed and torque ranges are set in the PC tool and are needed to scale the values.
- In MIT mode, Kp=0 with nonzero Kd gives speed control, and Kp=Kd=0 gives pure torque control. Never set Kd to 0 when controlling position: the motor can oscillate or run away.
- Position-speed and speed modes take floats in rad and rad/s, low byte first. The damping factor must be above 0; 2-10 is typical and 4.0 is recommended. Too low causes overshoot, too high slows the response.
- The feedback frame is the same in every mode: motor ID and error code, position, speed, torque, MOSFET temperature and winding temperature. Its frame ID is the Master ID, 0 by default.
- Solid green means enabled, solid red disabled, flashing red a fault. Codes: 8 overvoltage, 9 undervoltage, A overcurrent, B MOSFET too hot, C winding too hot, D communication lost, E overload.
- The motor disables itself on a fault. The driver limit is 120 C; suggested settings are at most 100 C winding, 32 V and 9.8 A, with supply no lower than 15 V. It also disables if CAN commands stop for the set period.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Safety notes and feature list |
| 3 | Box contents, ports and wiring |
| 4 | Mounting dimensions, status light and fault codes |
| 5-6 | Control modes and tuning cautions |
| 6-7 | CAN feedback frame |
| 7-8 | CAN command frames for each mode |
| 8 | PC setup tool and performance curve |
| 9 | Specifications and protection limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
