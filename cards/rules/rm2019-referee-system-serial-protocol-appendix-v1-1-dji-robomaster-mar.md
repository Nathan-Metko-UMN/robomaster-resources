# RM2019 Referee System Serial Protocol Appendix V1.1 (DJI RoboMaster, March 2019)

<!-- source: https://bbs.robomaster.com/article/4856 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2019 referee system serial protocol: frame format, command IDs, data fields, robot-to-robot messages and CRC code. -->

Official DJI RoboMaster appendix, V1.1 of 2019-03-08, defining the serial messages between the 2019 referee system and a robot's main controller. It is old: later seasons changed the protocol, so use it only to read 2019-era code or logs.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/10/105600xf878e7freioegnq.attach/RM2019%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%8E%A5%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.1.pdf) · [Forum post](https://bbs.robomaster.com/article/4856) · 21 pages · DJI RoboMaster Organizing Committee · 2019

## Key points

- Serial link settings: 115200 baud, 8 data bits, 1 stop bit, no parity, no hardware flow control.
- Each frame is a 5-byte header, a 2-byte command ID, the data, then a 2-byte CRC16 over the whole frame. The header holds start byte 0xA5, a 2-byte data length, a sequence number and its own CRC8.
- Power and heat data (0x0202) arrives at 50 Hz in 14 bytes: chassis voltage in mV, current in mA, power in W, remaining power buffer in J, and 17 mm and 42 mm barrel heat. This is the message to use for power limiting.
- Robot state (0x0201, 10 Hz) gives robot ID, level, current and maximum HP, cooling rate and heat limit for each barrel size, and whether the gimbal, chassis and shooter 24 V outputs are on.
- Other robot messages: position in m and barrel yaw in degrees (0x0203, 10 Hz), buffs (0x0204), drone energy (0x0205), damage cause and armor plate number (0x0206), and fire rate in Hz plus muzzle speed in m/s after each shot (0x0207).
- Match messages cover stage and time left (0x0001, 1 Hz), result (0x0002), which robots are alive (0x0003, 1 Hz), field events such as rune and base defense state (0x0101), and supply station action (0x0102).
- Robot-to-robot data uses command 0x0301 with content IDs 0x0200 to 0x02FF, whose meaning each team defines. The whole frame is capped at 128 bytes, leaving at most 113 bytes of content.
- All 0x0301 traffic shares one 10 Hz limit, so teammate messages and operator display data compete for bandwidth. Sender and receiver IDs are checked, and sending to an enemy robot is not allowed.
- Custom operator display (content ID 0xD180) is only three floats and six indicator lights, green for 1 and red for 0. A robot can send only to its own operator's client.
- V1.1 added the projectile count to supply station data and a robot ID to the refill request, corrected the robot-to-robot content IDs, and updated the field event offsets. The refill request (0x0103) was not yet open for the main RM competition.
- Pages 17-21 print C code with lookup tables for computing, checking and appending CRC8 and CRC16. The CRC8 polynomial is x^8+x^5+x^4+1 and the initial values are 0xFF and 0xFFFF.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log for V1.0 and V1.1 |
| 3 | Serial port settings |
| 4-5 | Frame format and command ID list with rates |
| 5-7 | Match status, result and surviving robots |
| 7-9 | Field event bits |
| 9-10 | Supply station status and refill request |
| 10-11 | Robot state: HP, heat limits, power outputs |
| 12 | Real-time power and barrel heat |
| 12-13 | Position, buffs and drone energy |
| 14 | Damage and shooting data |
| 15-16 | Robot interaction data, robot and client IDs |
| 16-17 | Custom client data and robot-to-robot messages |
| 17-19 | CRC8 table and code |
| 19-21 | CRC16 table and code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
