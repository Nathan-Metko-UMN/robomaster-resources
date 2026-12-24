# ECUST Qiyuan team: low-cost ESP32 referee system for campus matches (2024)

<!-- source: https://bbs.robomaster.com/article/9617 -->
<!-- section: rules/referee-system -->
<!-- about: Report on a cheap ESP32 and Python referee system for 2v2 campus matches, with hardware, message formats, settings and known bugs. -->

Open-source report by the Qiyuan team of East China University of Science and Technology on a homemade referee system for intra-school 2v2 matches. It ran at their November 2023 campus event. It imitates the official system for recruiting events and does not replace it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202402/24/000153hlkyiizotazz0iyi.attach/2024%E5%8D%8E%E4%B8%9C%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6-%E6%A0%A1%E5%86%85%E8%B5%9B%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9617) · 31 pages · Qiyuan, East China University of Science and Technology · 2024

## Key points

- Purpose: give new recruits a match that looks like RMUL or RMUC, with live health bars, buff icons, respawn timers, kill messages and automatic win detection. The team tested 6 to 15 terminals at once and puts the theoretical limit at 20.
- Cost: about 20 yuan for each robot's ESP32 terminal, under 5 yuan per armor plate, under 3 yuan per health bar and about 20 yuan per color sensor. The team says 10 sets stay below 500 yuan, but its own part prices add up to more than that for robots with four plates.
- Layout: a 2v2 match needs at least 7 ESP32s (4 robots, 2 bases, 1 main referee), plus 4 more if operators get their own screens. The referee's ESP32 is the hub: it collects all robot and base data and forwards it to the operator PCs.
- Software: the PC programs are Python (pygame, OpenCV, pyserial; developed on Python 3.8) and the ESP32 code is in .ino files. The report lists which settings to change: team names, terminal numbers, serial port, round time, health, respawn and buff times.
- Armor plate: a piezo vibration sensor (2.64 yuan) and six 2812 LEDs, hot-glued into a 3D-printed shell with a 4-pin 1.25 mm plug. The sensor is usable but sometimes registers false hits, and the team suggests trying other sensors.
- Field zones: a TCS3472x color sensor about 1 cm above the floor reads colored areas. A robot heals on its own color, and green gives a 15 s defense buff that ignores one of every two hits. Sample the real floor colors before the event.
- Game values: robots have 10 health and bases 30. Robots respawn after 15 s with 3 s of invincibility. A base becomes vulnerable after its side loses a robot, or in the last 30 s. Do not set base health to 10, because the program then misjudges.
- Terminal power is a single 18650 cell. To shorten setup, the team suggests building two groups of 4 robot terminals, so one group can be fitted to the next robots while the other is in play.
- Operator screen: it packs mouse speed and all pressed keys into one Bluetooth message, so a robot can move and shoot together, and it simulates barrel heat. It was not used in the end and may still have many bugs. Video uses an ESP32-CAM (about 20 yuan, 0.2 s delay).
- Result: in one day of 90+ rounds, a base failed to leave its invincible state three times (fixed by manual command), and one robot terminal burned out from reversed power wiring.
- Known weak points: the hub drops one message when two terminals send at once, which the team suspects caused the base bug, so they want a message queue. They also want automatic MAC address assignment and a graphical penalty panel instead of typed commands.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Goals, requirements and cost case |
| 4-6 | System overview, PC setup and ESP32 network |
| 7-8 | Message formats between referee, robots, bases and operators |
| 9-12 | Main referee program, UI classes and manual penalties |
| 13-14 | Main referee settings to change |
| 14-18 | Operator program, key encoding, heat limit and settings |
| 19-22 | ESP32 robot terminal and PC-side receiver code |
| 22-24 | ESP32 settings: respawn, buffs, health, MAC addresses |
| 24-26 | Hardware: armor plate, color sensor, health bar, terminal, video |
| 27-30 | How to use the referee and operator screens |
| 31 | Test results, faults and planned improvements |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
