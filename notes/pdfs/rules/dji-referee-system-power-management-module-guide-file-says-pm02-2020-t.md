# DJI Referee System Power Management Module guide (file says PM02 2020, text says PM01 v1.0)

<!-- source: https://bbs.robomaster.com/wiki/20204847/809902 -->
<!-- section: rules/referee-system -->
<!-- about: DJI manual for the referee system power management module: ports, current limits, mounting and indicator lights, with English pages. -->

DJI's short manual for the referee system power management module, in English (pages 1-7) and Chinese (pages 8-13). The file name says PM02 2020, but the cover says PM01, v1.0, November 2018. It is old: check limits and ports against the current season's referee system manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0863a12fd524467f90628467649f96411761018985887/RoboMaster%20%E7%94%B5%E6%BA%90%E6%A8%A1%E5%9D%97%20PM02%202020%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/809902) · 13 pages · DJI RoboMaster (official)

## Key points

- No translation needed: the first 7 pages are a full English version of the same guide.
- The module takes 24 V DC in and feeds chassis, gimbal and shooter on three separate 24 V channels. It measures current and voltage on each, computes power, and switches a channel on or off when the server commands it.
- Continuous limits: chassis 10 A, gimbal 10 A, shooter 8 A, but only 20 A for the three together. Each channel allows 30 A for under 500 ms, so size motor current limits for the shared 20 A as well as the single channel.
- A separate Mini PC output gives 24 V at up to 6 A continuous. The module also supplies 5 V, 12 V and 24 V to other referee system modules, and draws about 2.2 W with no load.
- Connectors: XT60 male for 24 V input; XT30 female for chassis, gimbal, shooter and Mini PC outputs. Armor plates use a 6-pin GH socket; RFID and CAN use equivalent 4-pin GH sockets. Aviation plugs: black ring for main control, three silver rings for speed, UWB, video link and light modules.
- The 3-pin User port sends referee system data to your own controller. A second 3-pin port is for system upgrades. Pin order is printed on the case below each port, and one 3-pin serial cable is included.
- Mounting: four M2.5 screws, body 70 x 48 x 22.5 mm, about 120 g. The case gets hot under high load, so give it airflow, keep it off 3D-printed parts and do not fix it with glue.
- Lights: Sys flashing red once per second is normal, not a fault. Link flashing green means the main control module is connected; Link off means it is not. Chassis, Gimbal and Ammo-Booster (shooter) are solid green when that output is on.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Precautions, introduction and box contents (English) |
| 4 | Port and connector list (English) |
| 5 | Dimension drawing and mounting (English) |
| 6 | Indicator light meanings (English) |
| 7 | Voltage, current and size specifications (English) |
| 8-13 | Chinese version of the same content |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
