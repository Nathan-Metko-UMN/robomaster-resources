# DJI RoboMaster Video Transmitter Module VT02 and VT12 User Guide v1.0 (2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/817329 -->
<!-- section: parts/referee-parts -->
<!-- about: Official 2019 bilingual guide to the VT02/VT12 referee system video link: mounting, linking, status lights and specifications. -->

DJI's official guide, dated February 2019, to the VT02/VT12 camera video link of the referee system. It is bilingual: pages 2-9 are in English, so no translation is needed. It is old and tied to the 2019 referee system, so check the current season's manuals before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/25ab7521c8ee4032b9db8d55f92626b01762411518318/RoboMaster%20%E5%9B%BE%E4%BC%A0%E6%A8%A1%E5%9D%97%20VT02&12%202019%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%E4%B9%A6-CN&EN.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/817329) · 16 pages · DJI RoboMaster (official) · 2019

## Key points

- The robot-side transmitter has a built-in camera that captures 1280 x 720 at 60 Hz and sends it over the 5 GHz band. The receiver passes the picture to a PC over USB Type-C, with stated delay under 110 ms.
- Both ends run on 12 V. The transmitter draws 650 mA and weighs about 125 g; the receiver draws 400 mA and weighs about 137 g.
- For mainland China, the guide lists 5732-5842 MHz and up to 500 m range with no obstructions. For Japan, it lists 5150-5250 and 5650-5755 MHz and up to 150 m. No North American band is listed.
- No more than six sets should run in the same area. Beyond that, expect worse images, stutter or lost links; other 5 GHz devices nearby also hurt quality.
- Mount the transmitter with four M2.5 screws and power it from the referee system's power management module using the supplied aviation cable. Its UART port carries TX, GND and RX.
- Keep the transmitter's two air inlets and one outlet clear, and put no metal over its top, where the antenna sits. Ignoring this can degrade the image or cause faults.
- Place the receiver at least 1 m above the ground, away from metal shielding, with its vents open. Antennas turn 0-190 degrees and their centers should be at least 60 mm apart.
- To link, allow about 20 s for each end to start, keep them within 5 m, then set the robot role on the main controller and the receiver role in RoboMaster Client. If nothing happens for a long time, power cycle and repeat.
- Transmitter light: solid yellow is starting, solid red is on but not connected, flashing red (500 ms) is linking, solid green is connected. The receiver light only turns solid green once started.
- The PC needs RoboMaster Client and the DJI Phantom 4 driver installer 1.2. The module must also be activated before first use; those steps are in the separate 2019 Referee System User Manual.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Precautions: interference, six-set limit |
| 3-4 | Overview, box contents, ports and UART pin order |
| 5 | Transmitter mounting dimensions and clearance rules |
| 6 | Receiver mounting, antennas and clip dimensions |
| 7 | Linking steps, PC software and activation note |
| 8-9 | Indicator lights and specifications |
| 10-15 | Same content in Chinese |
| 16 | DJI contact details |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
