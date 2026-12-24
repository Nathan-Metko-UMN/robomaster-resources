# RoboMaster Tool 2 interface guide, student version (April 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811111 -->
<!-- section: rules/referee-system -->
<!-- about: Guide to the RMTool2 PC program for updating referee system firmware, writing and checking RFID cards, and upgrading dart heads. -->

Short screenshot guide to RoboMaster Tool 2 (RMTool2), the PC program that configures and updates referee system modules. Student version, issued April 2026. It warns that the latest client may look or behave differently.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6f0e467f9cd74247a4d2798fc0e34b3b1775201409182/RoboMaster%20Tool%202%20%E7%95%8C%E9%9D%A2%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C%E5%AD%A6%E7%94%9F%E7%89%88%EF%BC%88202604%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811111) · 12 pages · 2026

## Key points

- Covers module firmware updates, RFID card writing and checking, and dart head upgrades. The main screen also has entries for the video link receiver and VT13 remote calibration, but neither gets its own chapter.
- Wired update: connect the main controller, power management module and target module, power the power management module, then run Micro-USB from the PC to the main controller. Pick the serial port and press Open.
- Check the target version on the firmware configuration page before updating. Double-clicking a downloaded version turns it green and makes it the target.
- The field interaction module may get set to 7.0.0.1 automatically, so confirm by hand that every module targets the newest firmware.
- On the upgrade page, a red APP version means the module needs an update, a yellow row means it is updating, and a green message with a black version number means it is done.
- If the port shows a green success icon but no modules appear, the wrong serial port is usually selected. A port already in use can also show as opened.
- Batch update: put robots and PC on the same Wi-Fi, press Open UDP, allow it through the firewall and tick automatic upgrade. If this misbehaves, use the wired method.
- The referee server program is not needed for batch updates. If one is running on the same network, it can kick robots off and block the connection.
- RFID writing: connect the field interaction module, choose a card type, tick verify, press Write and tap cards one after another. The module light turns white when a card is written.
- RFID checking: press Read and tap the card. A pass shows green text; a failure shows red text and the module flashes yellow. If the serial port drops, the module leaves write or check mode.
- Dart head upgrade works only with version 2 of the dart trigger device. The guide gives no steps beyond following the on-screen prompts.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Main screen overview |
| 4 | Getting new firmware |
| 5-6 | Choosing and setting target firmware versions |
| 7 | Upgrade screen labels |
| 8 | Wired upgrade steps and serial port trouble |
| 9 | Batch upgrade over Wi-Fi |
| 10 | Writing RFID cards |
| 11 | Checking RFID cards |
| 12 | Dart head upgrade |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
