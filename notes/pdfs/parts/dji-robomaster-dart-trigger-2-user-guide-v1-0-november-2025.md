# DJI RoboMaster Dart Trigger 2 User Guide, v1.0 (November 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814725 -->
<!-- section: parts/referee-parts -->
<!-- about: Official bilingual DJI manual for the Dart Trigger 2 dart head module: mounting, color setup, serial protocol, power and weight. -->

Official DJI manual for Dart Trigger 2, the light and infrared module that mounts on the head of a competition dart. It covers mounting, team color setup, the serial protocol and ratings. The PDF is bilingual: the full English text is on pages 10-15.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/c8cdc3d7f4474e3fa47ded376037590e1765771697479/RoboMaster%20%E9%A3%9E%E9%95%96%E8%A7%A6%E5%8F%91%E8%A3%85%E7%BD%AE%202%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814725) · 16 pages · DJI RoboMaster (official) · 2026

## Key points

- Function: the trigger shows red or blue light in flight to mark the team and the trajectory. On impact, the dart detection module decodes its infrared signal to identify which side made the hit.
- Ratings: 5 V input, 2.4 W (measured at 25 °C with good ventilation), 41.5 g, 0 to 55 °C operating range. Include the mass and power draw in the dart's weight and battery budget.
- Wiring: one 3-pin 2.54 mm ribbon cable carries GND, +5V and a single UART line.
- Mounting: logo side up, held by eight M2.5 countersunk screws and four locating pins. No dart structure may cover the four faces or the upper hemispherical area around the trigger, so check this before fixing the nose and wing shape.
- The body is hollow so a camera can sit inside for vision guidance, and the TPU shell cushions it on impact. Cavity dimensions are in the drawings. Do not pull hard on the shell or leave it in direct sun for long periods.
- Team color is set in the first 3 s after power-on, by serial command or by shaking. Shake sequence: shake at least 1.5 s until solid purple, hold still over 1 s until fast flashing, shake again at least 1.5 s until solid purple, then hold still over 1 s. Two flashes in the new color confirm the change.
- In operation, acceleration or impact turns the light on for 5 s, and each new event restarts that timer.
- Alternating red and blue blinking means hardware damage, so replace the unit before the match. A broken ball-type vibration switch gives no such warning, so do a manual shake test before each use.
- Serial link: half-duplex TTL UART at 921600 baud. Frames hold a 0xAA header, command, data length, data and a CRC-8/MAXIM-DOW checksum with initial value 0x00. Replies come after about 0.1 to 2 ms, then the trigger returns to receive mode.
- Two commands are listed. 0x01 returns version, board temperature and a status byte covering team, visible light, low supply voltage and infrared LED fault. 0x02 sets the color (0 red, 1 blue) and returns 0 for success or 1 for failure.

## Where to look

| Pages | Topic |
|---|---|
| 4-9 | Chinese version of the full guide |
| 10 | English: introduction, parts and cable pinout |
| 11 | English: precautions, screws and mounting hole drawing |
| 12 | English: areas that must stay unobstructed, camera cavity drawing |
| 13 | English: color setup, operating and fault states, serial settings |
| 14 | English: data frame, reply timing, status query 0x01 |
| 15 | English: set color command 0x02, electrical and weight ratings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
