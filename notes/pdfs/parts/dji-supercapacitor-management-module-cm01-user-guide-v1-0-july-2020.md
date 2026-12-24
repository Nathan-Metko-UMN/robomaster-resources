# DJI Supercapacitor Management Module CM01 User Guide v1.0 (July 2020)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804781 -->
<!-- section: parts/referee-parts -->
<!-- about: Official DJI manual for the CM01 supercapacitor monitoring module: ports, wiring, LED codes, dimensions and current limits, with an English half. -->

DJI's official manual, v1.0 from July 2020, for the referee system module that monitors a robot's supercapacitor bank. The first half is already in English. It is an old document, so check the current season's rules and referee system manual before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ed6ca026879443fe85e9696797a513911758944400885/RoboMaster%20%E8%B6%85%E7%BA%A7%E7%94%B5%E5%AE%B9%E7%AE%A1%E7%90%86%E6%A8%A1%E5%9D%97%20CM01%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804781) · 18 pages · DJI RoboMaster (official) · 2020

## Key points

- The CM01 only monitors: it detects the bank's capacitance and tracks its voltage and capacity in real time, working with the referee system main controller and power management module. Teams must supply their own power control board.
- Wiring: the 4-pin cable goes from the CM01 power port to the CAN1 port on the power management module. The supercapacitor bank plugs into SuperCap (XT30PW-M) and the power control board into PwrCtrl (XT30PW-F).
- The 4-pin port carries 5 V, GND, CANH and CANL on pins 1 to 4. Check the pin drawing for orientation before making a cable.
- Current limits: the SuperCap and PwrCtrl ports are each rated for 15 A, while the highest charge or discharge current the module can detect is 16 A. Size the capacitor power path around the 15 A rating.
- The RSVD port (XT30PW-F) is reserved for pre-match inspection and disabled by default. It cannot serve as a user input or output.
- Status LED: green once per second means normal communication, yellow once per second means inspection in progress, red once per second means current above the detectable maximum, and red five times per second means stuck in the loader stage.
- Size and power: 56 x 28 x 7.15 mm, about 9.8 g, 5 V supply at 55 mA. The mounting drawing gives hole positions and a 1.20 mm board thickness.
- Check for shorts and correct connections before power-up, and keep the heat-shrink tubing intact, since debris getting inside can short the board.

## Where to look

| Pages | Topic |
|---|---|
| 2-9 | Full English version |
| 5-6 | Ports, pin order and status LED codes (English) |
| 7 | Mounting dimensions drawing (English) |
| 8-9 | Wiring steps, diagram and specifications (English) |
| 10-16 | Same content in Chinese |
| 17 | Hazardous substances table (Chinese) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
