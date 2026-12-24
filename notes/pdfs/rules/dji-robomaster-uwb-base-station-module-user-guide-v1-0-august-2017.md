# DJI RoboMaster UWB Base Station Module user guide, V1.0 (August 2017)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811028 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2017 manual for the UWB positioning base station: setup, ID configuration, status lights, tripod mounting and specifications. -->

DJI's short manual for the fixed base station module of the RoboMaster UWB positioning kit, version 1.0, August 2017. It covers ports, setup, status lights, mounting and specifications. The software download link dates from 2017 and may no longer work.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/82d1b2c922404e26b796c0430648d1711760866648048/RoboMaster%20%E5%9F%BA%E7%AB%99%E6%A8%A1%E5%9D%97%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811028) · 6 pages · DJI RoboMaster (official) · 2017

## Key points

- The base station is the fixed part of the system. You measure its position by hand and enter the coordinates; the tag module's position is solved from them, so any measuring error reduces positioning accuracy.
- Power and data share one USB 2.0 Micro-B port: 5 V from an external supply, or a PC connection for settings and firmware updates. The box holds one module, one mounting clip and one USB power cable.
- Radio band is 3.75-4.25 GHz. The module measures 45 x 45 x 85 mm and weighs 34.2 g. Its whip antenna turns by up to 90 degrees.
- The mounting hole is UNC 1/4-20, the usual camera tripod thread, so an ordinary tripod can hold it.
- Setup: install the DJI Windows driver and RoboMaster Assistant, connect by USB, then set the ID under the advanced options of the parameter page. The text says "tag module" ID at this step, probably a slip for the base station. The software checks for new firmware when the PC is online.
- ID light: the number of green blinks per cycle is the module ID plus 1, so ID 0 blinks once.
- Fault and signal lights: both lights blinking red means the self-test failed; restart, and replace the module if it keeps failing. Solid red means an error with no positioning, alternating red and green means no tag signal, and solid green means at least one tag is detected.
- This guide does not explain tag connection or full system setup. It refers readers to a separate DJI manual for the UWB positioning module.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Disclaimer and role of the base station |
| 3 | Box contents, ports and lights |
| 4 | ID setup and firmware update |
| 5 | Status light meanings and mounting dimensions |
| 6 | Mounting thread and specifications |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
