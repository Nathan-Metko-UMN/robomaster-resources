# Referee System Assessment Question Bank, 2021 season (89 multiple-choice questions)

<!-- source: https://bbs.robomaster.com/article/7964 -->
<!-- section: rules/referee-system -->
<!-- about: Quiz of 89 multiple-choice questions on 2021 referee system installation, setup and fault-finding, with no answer key in the text. -->

A bank of 89 multiple-choice questions on installing, setting up and debugging the RoboMaster referee system, shared in February 2021. The author is not stated. The extracted text has no answer key. It covers 2021-era hardware and software, so check every value against current manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202102/19/154123sejasdet4fgkxj7k.attach/%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E6%B5%8B%E8%AF%84%E9%A2%98%E5%BA%93.pdf) · [Forum post](https://bbs.robomaster.com/article/7964) · 33 pages · 2021

## Key points

- Best used as a training quiz or checklist for whoever owns the referee system. Many options are deliberately wrong and no answers appear in the text, so confirm each one in the official manual before teaching it.
- Modules covered: main controller, power management, armor, speed monitor (17 mm and 42 mm), light bar, field interaction (RFID) and the VT02/VT12 camera video link. UWB is only mentioned in answer options.
- Local network questions cover the router, server PC, client PC and robot. Options that recur across questions: a 2.4 GHz router with any SSID, password 12345678, and the server PC at static IP 192.168.1.2. These are quiz options, not confirmed answers.
- Menu questions name the on-screen paths to learn: Robot Type Setup, Robot ID Setup, WIFI Setup, Module Setup, Game Setup, Debug Option and Read Version. Several ask for the correct order of button presses.
- Fault-finding questions link light patterns to causes: purple flashing armor lights, alternating red and blue lights, speed monitor LEDs, and the light bar color after a failed self-check.
- One useful case: the upgrade tool shows the wrong number of armor modules while their lights cycle red, blue and purple. The options are a damaged module, a bad cable, an armor ID conflict or another faulty module.
- Installation questions ask what may cover the RFID module (aluminum, carbon fiber, acrylic, wood), which materials the power management module can be mounted on, and what must stay uncovered on the main controller.
- Video link questions list the steps to activate the transmitter through RoboMaster Tool 2 and to set the receiver ID in RoboMaster Client. The receiver needs about 20 seconds to start, then shows a steady green light.
- Debugging questions cover offline mode, unlimited maximum HP, ignoring offline modules and resetting HP, which matter when testing a robot without a match server.
- Many questions depend on pictures of screens, ports and connectors, so the text alone is not enough for those. Questions 50 and 86 are the same.

## Where to look

| Pages | Topic |
|---|---|
| 1-4 | Module basics, supply voltages, RFID module, robot ID setup |
| 5-7 | Firmware upgrades, main controller screens and buttons, speed monitor calibration |
| 8-10 | Local network, WiFi and robot type setup, main controller mounting |
| 11-13 | Armor use, version check, power management ports, light bar mounting |
| 14-15 | Video link receiver ID setup |
| 16-19 | Offline mode, buttons, server IP and SSID, upgrade tool |
| 20-23 | Fault lights, armor ID conflict, server and client problems, debug options |
| 24-27 | Barrel fit, RFID, Game Setup, functional tests, armor ID setup |
| 28-30 | Transmitter activation, WiFi connection, Debug Option details |
| 31-33 | Mounting materials, indicator lights, unlimited HP, server software |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
