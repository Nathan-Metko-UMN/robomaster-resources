# DJI RoboMaster C610 Brushless Motor Speed Controller User Guide v1.0 (November 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/817325 -->
<!-- section: parts/escs-boards -->
<!-- about: Official bilingual DJI manual for the C610 ESC used with the M2006 motor: wiring, ID setup, calibration, LED codes, CAN protocol and ratings. -->

DJI's official manual for the C610 ESC, the 24 V, 10 A FOC controller made to drive the M2006 P36 gear motor. The PDF is bilingual: pages 11-19 hold a complete English version, so no translation is needed. DJI calls the ESC "MSC" in the English text.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4b5abc61b5c34025994bfe6c0725ffd61772693020023/RoboMaster%20%20C610%20%E6%97%A0%E5%88%B7%E7%94%B5%E6%9C%BA%E8%B0%83%E9%80%9F%E5%99%A8%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/817325) · 20 pages · DJI RoboMaster (manufacturer)

## Key points

- Ratings: 24 V DC, 10 A maximum continuous current (measured at 25 C with good ventilation), 0 to 55 C operating range, 21 g, 48.8 x 22.0 x 8.3 mm. Two half-round side recesses take M2 screws.
- Current commands go out on CAN at 1 Mbps in standard 8-byte frames: 0x200 for IDs 1-4 and 0x1FF for IDs 5-8. Each ESC gets two bytes, high byte first; -10000 to 10000 maps to -10 to 10 A of torque current.
- Feedback arrives on 0x200 + ID at 1 kHz by default (adjustable in RoboMaster Assistant). It carries rotor angle 0-8191 for one turn, rotor speed in rpm, actual torque current and, in byte 7, an error code. Byte 6 is unused.
- Error codes in byte 7: 0 none, 2 supply voltage too high (checked only at power-on), 3 motor phase wires not connected, 4 position sensor signal lost, 6 motor stalled, 7 calibration failed. With several faults, the lowest number is reported.
- LED: green blinks give the ID; two orange blinks mean a duplicate ID on the bus, and the ESCs in conflict stop output. Red blinks: 1 overvoltage, 2 phase wires, 3 sensor cable, 4 stall, fast red calibration failure. Any red error state also shuts off the output.
- The ESC cannot absorb back-EMF, so braking can raise the supply line voltage and damage it. DJI advises an absorption module at the ESC input that clamps the line to 35 V or less.
- Set one ID: press SET once (LED goes off), press it as many times as the ID, wait 3 s for the save, then power-cycle.
- Number a whole bus: press SET once on any C610, then hold it until all LEDs are solid orange. Turn each motor's rotor at least half a turn in the order wanted, starting from ID 1, then power-cycle. Motors not turned keep their old ID.
- Calibrate at first use and after swapping a motor or ESC: hold SET until the LED blinks green fast, then release. The motor spins by itself, so run it without load and keep hands clear. Repeated failure means replace the motor.
- Firmware updates and settings use RoboMaster Assistant through a 3.3 V USB-to-serial adapter, such as the DJI Takyon Updater, on the GND, TXD and RXD contacts. Never power the ESC through another port before the power cable has 24 V.
- A small switch connects or disconnects the built-in 120 ohm CAN termination resistor. Wrong termination can stop CAN communication and also make the ID setup functions fail.

## Where to look

| Pages | Topic |
|---|---|
| 11-12 | English: introduction, connectors, CAN wire order, termination switch |
| 13 | English: precautions, back-EMF warning, wiring steps |
| 14-15 | English: mounting dimensions, RoboMaster Assistant setup |
| 15 | English: status LED table |
| 16 | English: ID setup and motor calibration with the SET button |
| 17-18 | English: CAN command and feedback frames, error codes |
| 18 | M2006 performance curves (speed, efficiency, current, power against torque) |
| 19 | English: ESC ratings |
| 3-10 | Chinese version of the same content |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
