# Damiao DM-J8009P-2EC geared motor manual V1.3 (shared by Zhejiang University Hello World)

<!-- source: https://bbs.robomaster.com/article/1936347 -->
<!-- section: parts/motors -->
<!-- about: Manual for the Damiao DM-J8009P-2EC geared motor (20 Nm rated, 40 Nm peak): ratings, wiring, control modes, fault codes and CAN frames. -->

Manufacturer manual, V1.3 dated 2026-09-10, for Damiao's DM-J8009P-2EC geared motor with built-in driver and crossed roller output bearing. It covers ratings, wiring, control modes and CAN frames. It was posted with the RM2026 supercapacitor release of Zhejiang University's Hello World team.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/c29c10f723024ce9af5ac60ef30f03271795863469567/DM-J8009P-2EC%20%E5%87%8F%E9%80%9F%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6%20V1.3%202026-09-10.pdf) · [Forum post](https://bbs.robomaster.com/article/1936347) · 11 pages · Hello World, Zhejiang University · 2026

## Key points

- Ratings: 20 Nm rated and 40 Nm peak torque, 20 A rated and 40 A peak phase current, 9:1 reduction ratio, 21 pole pairs. Size is 98 mm diameter by 61.7 mm high, about 963 g.
- Supply is 24 V nominal, 24-48 V supported. Rated speed is 100 rpm at 24 V and 200 rpm at 48 V; no-load maximum is 168 and 335 rpm.
- The P version has a crossed roller output bearing; the plain DM-J8009-2EC uses a thin-wall deep groove ball bearing.
- Two 14-bit magnetic encoders give absolute output position within one turn, kept through power loss. Position after power-up is reported between -pi and pi rad.
- Connections: XT30 for power, 2-pin GH1.25 for CAN at 1 Mbps by default, 3-pin GH1.25 for UART setup at 921600 bps. Settings and firmware updates go through Damiao's PC tool.
- Four modes: MIT, position-speed, speed, and force-position hybrid. Command frame IDs are the CAN ID plus 0, 0x100, 0x200 and 0x300 in that order. Feedback has the same format in every mode and is sent only in reply to a command.
- In MIT mode, never set Kd to 0 while controlling position: the motor can oscillate or run away. Kp spans 0-500 and Kd 0-5. The position, speed and torque ranges in your code must match the driver settings, or commands are scaled wrongly.
- Hybrid mode adds a current cap to position-speed control. The speed limit is sent as rad/s x 100 and the current limit as a fraction of maximum phase current x 10000; both saturate at 10000.
- A mode change over CAN is lost at power-off unless you also send the save command, and it zeroes the position, speed, torque, Kp and Kd commands. A change over UART is stored and resets the motor.
- Set the CAN baud rate before installing the motor. Changing it over CAN fails when several devices share the bus.
- Protection disables the motor. The driver trips at 120 C; suggested limits are at most 100 C for the windings, 52 V overvoltage and 0.98 overcurrent, with supply no lower than 15 V. Lost CAN commands also disable it.
- Check which version you have: V1.1 corrected motor parameters, V1.2 corrected the weight, and V1.3 added hybrid mode and rated speeds and corrected the overcurrent factor.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Version history |
| 4 | Safety notes and features |
| 5 | Ratings, dimensions and protection limits |
| 6 | Box contents, connectors and mounting |
| 7 | Status LED and fault codes |
| 7-8 | Control modes and how to switch them |
| 8-9 | CAN basics and baud rate |
| 9 | Feedback frame |
| 10-11 | MIT command frame and conversion code |
| 11 | Position-speed, speed and hybrid command frames |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
