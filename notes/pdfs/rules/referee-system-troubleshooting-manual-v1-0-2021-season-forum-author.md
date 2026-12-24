# Referee System Troubleshooting Manual V1.0 (2021 season, forum author)

<!-- source: https://bbs.robomaster.com/article/8571 -->
<!-- section: rules/referee-system -->
<!-- about: Short 2021 troubleshooting guide to referee system modules: video link setup, offline modules, version mismatches, UI messages and radar minimap. -->

A 14-page lookup guide to referee system module faults and fixes, dated August 2021 and shared in a forum thread on 2021 season problems. The team is not stated. It is old: check firmware, module and client details against the current official manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202109/07/105756fmte7axmajdqamtq.attach/%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E6%89%8B%E5%86%8C1.0.pdf) · [Forum post](https://bbs.robomaster.com/article/8571) · 14 pages · 2021

## Key points

- Video link, first use: the link must be activated and its driver installed. If there is still no picture, manually set the IP address of the receiver's network adapter on the PC; page 9 introduces the value to use.
- Video link, still no picture: unplug power and signal cables, then reconnect the data cable first and power second.
- Video links can interfere and show another set's picture. Avoid duplicate robot IDs, or finish pairing one set before connecting the next.
- The main controller reports the video link core board as offline whenever no receiver is connected, so that message alone does not prove a hardware fault.
- Robot-to-robot and robot-to-client (custom UI) messages: check that the sender ID and receiver ID correspond, stay under the send rate limit, and clear the UI left from the previous use before a match.
- Radar station map: the gimbal operator opens the minimap with the M key. By default it shows only friendly robots; radar data uploaded through the referee system adds enemy IDs and positions. Keys can also send gather, attack and defend commands.
- Abnormal data in practice was traced to a server and client built for the University League that did not match the module firmware. Check versions and reflash; client and server versions must also match each other.
- If an expansion module shows offline while ID and firmware are correct, check the configuration for that robot. The author says the message can then be ignored.
- In some practice sessions robots could not fire and reflashing did not help. The author blames an official bug seen only in training.
- The client needs a 1080p display. The author reports no major problems with the light bar module; if it flashes yellow, read the message on the main controller.

## Where to look

| Pages | Topic |
|---|---|
| 3-6 | Main controller: display information, system configuration, module settings, firmware version readout |
| 7-8 | Power management module: ports and light patterns |
| 9 | Speed-measuring module lights; video link transmitter lights and first-time setup |
| 10 | Video link reconnection and channel conflicts; armor plate module lights |
| 11 | Field interaction and positioning module lights; server and client notes |
| 12-13 | Robot-to-robot and UI messages, radar minimap |
| 13 | Problem log from practice and debugging |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
