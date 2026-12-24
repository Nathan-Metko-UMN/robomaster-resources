# DJI RM6025 brushless gimbal motor user manual, V1.0 (December 2014)

<!-- source: https://bbs.robomaster.com/article/6 -->
<!-- section: parts/motors -->
<!-- about: DJI manual for the 2014 RM6025 12 V gimbal motor with built-in ESC: CAN cable colors, M4 mounting holes, screw depth limit and ratings. -->

DJI's short user manual for the RM6025, an early brushless motor with a built-in ESC, made for two-axis and three-axis gimbals. It covers wiring, mounting and ratings. It dates from December 2014, so check current rules and parts lists before planning around this motor.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/08/204200b3wmo6zom34vdpev.attach/RM2014%206025%E7%94%B5%E6%9C%BA%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/article/6) · 6 pages · DJI (RoboMaster organizer)

## Key points

- Ratings: 12 V, 0.3 A and 3.6 W rated; 450 r/min no-load speed; 3 A stall current; 600 g; angle control accuracy of +/-0.01 degrees.
- Stall torque is printed as 700 "mN/m". The unit looks like a typo for mN·m, which would be 0.7 N·m.
- Mounting uses three M4 threaded holes that are only 3 mm deep. A screw that is too long can press on the rotor inside and damage the motor, so check screw length against your plate thickness.
- To wire it, remove three screws and the bottom cover. The board inside has one 11-pin connector for motor power and Hall signals, plus three 6-pin CAN connectors.
- Plug the CAN cable into the 6-pin connector that lines up with the notch in the cover, and run the other end to the gimbal main controller. Refit the cover so the cable exits through the notch.
- CAN cable colors: black and brown are ground, red and orange are 12 V, yellow is CANH, gray is CANL. The cable therefore carries power as well as data. The box holds one motor and two of these cables.
- The manual text gives no CAN message format, IDs or control code, so you need another source to write a driver.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Disclaimer, safety checks, start of introduction |
| 3 | Box contents, opening the cover, connector locations |
| 4 | CAN cable colors, mounting dimensions, screw depth warning |
| 5 | Specifications |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
