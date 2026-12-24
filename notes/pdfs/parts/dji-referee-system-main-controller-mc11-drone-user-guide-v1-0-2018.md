# DJI Referee System Main Controller MC11 (drone) User Guide, V1.0, 2018

<!-- source: https://bbs.robomaster.com/wiki/20204847/804782 -->
<!-- section: parts/referee-parts -->
<!-- about: DJI's 2018 manual for the MC11 drone referee system main controller: ports, mounting, indicator lights, size and weight. -->

DJI's six-page manual (V1.0, February 2018) for the MC11, the referee system main controller fitted to drones in the 2018 season. It is old: check the current referee system manual and rules before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f8a67cdb3364420784fd23e262bf4a961757045705780/RoboMaster%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%BB%E6%8E%A7%E6%A8%A1%E5%9D%97MC11%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804782) · 6 pages · DJI RoboMaster (official) · 2018

## Key points

- The MC11 is the core of the drone's referee system. It monitors system state and combines power management, user interaction, wireless link and status display in one unit.
- Power is 24 V in and 24 V out. The input is a male XT30 and the output is a female XT30.
- Two CAN aviation connectors both power and talk to the speed monitor module, the UWB positioning module and the camera video link module.
- There are two UART ports: USER sends referee system data to the team's own electronics, and UPGRADE is for firmware updates. Pin order is printed on the housing above each port, not given in the text.
- It measures 85 x 56 x 12.5 mm, weighs 57 g and uses the 2.4 GHz ISM band for its WiFi link to the server.
- Mount it with four screws on four standoffs in an open area of the drone, with no large parts covering it.
- SYSTEM light: one red blink per second means normal operation. WIFI light: off means not connected, blinking green means connecting, solid green means connected.
- The main controller also updates firmware on the modules connected to it, controls the power output, and accepts user commands by infrared remote.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Usage cautions and introduction |
| 3 | Ports and connectors |
| 4 | Mounting and functions |
| 5 | Indicator lights and specifications |
| 6 | DJI contact details |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
