# DJI RoboMaster UWB Tag Module User Guide, V1.2 (February 2022)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811028 -->
<!-- section: electrical/sensors -->
<!-- about: DJI manual for the robot-mounted UWB positioning tag: wiring, CAN and USB data format, status LEDs, compass calibration and mounting rules. -->

DJI's short manual for the UWB tag, the mobile module of its positioning kit that rides on a robot and reports its coordinates over CAN or USB. It covers wiring, LEDs, data format, compass calibration and mounting. It dates from 2022, so check that current firmware still matches.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/a5c48208eb264f3bbeed8876b2519e811760866643381/RoboMaster%E6%A0%87%E7%AD%BE%E6%A8%A1%E5%9D%97_%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811028) · 10 pages · DJI RoboMaster (official) · 2022

## Key points

- Power and data share each port: CAN takes 5-12 V, Micro-USB takes 5 V, and both may be connected at once. CAN wire colors: red VCC, brown GND, yellow CAN_H, orange CAN_L. The plug matches the CAN port on RoboMaster development boards.
- CAN output uses standard data frames with ID 0x259 at 1 Mbit/s. USB appears as a virtual serial port at 115200 baud, 8 data bits, 1 stop bit, no parity. Data is sent at 50 Hz.
- Field order: x and y in cm (int16), yaw (uint16), six base-station distances (int16), error/signal word (uint16), z in cm (int16). That adds up to 22 bytes, more than one classic CAN frame holds; the manual does not explain the split.
- z is only valid if the base stations are set up for 3D positioning. The unit of the six distance values is not stated.
- Yaw runs 0-36000 for 0-360 degrees, so one count is 0.01 degree. It increases counterclockwise from the geomagnetic south direction, so convert it before mixing it with field or gimbal frames.
- Error word: bit 0 = ranging failed (0-2 distances), bit 1 = ranging at risk (3 distances), bit 2 = magnetometer needs calibration, bit 3 = self-test failed. Bits 14-15 give signal strength in four levels.
- Plan for more than 3 visible base stations. SYS LED: solid green is normal; alternating red/green warns of larger error, usually because exactly 3 stations are seen; solid red means no usable position, usually because fewer than 3 are seen.
- Both LEDs blinking red means the self-test failed: restart, and replace the module if it keeps failing. The ID LED blinks green ID+1 times per cycle.
- Calibrate the compass before using yaw: connect by USB, start calibration in the advanced settings of RoboMaster Assistant, then turn the tag 360 degrees level and at steady speed. The same program sets the ID and updates firmware.
- Mount it level, logo up, front aligned with the robot's front, at least 20 cm from motors, magnets, strong-field parts and radios. This is a real packaging constraint on a small robot.
- Size 45.4 x 45.4 x 33.5 mm, 42.3 g, 3.75-4.25 GHz. The manual contradicts itself on screws: the drawing shows 4 x M2.5, the text says M3. Measure the holes first, and keep thread depth to 4 mm to avoid damage.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Ports, CAN wire colors and power options |
| 4 | ID setup and firmware update in RoboMaster Assistant |
| 5 | LED status meanings and base-station counts |
| 6 | CAN and USB settings, data frame layout |
| 7 | Yaw definition, error and signal bits |
| 7-8 | Compass calibration steps |
| 8 | Dimension drawing and mounting rules |
| 9 | Screw note and specifications |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
