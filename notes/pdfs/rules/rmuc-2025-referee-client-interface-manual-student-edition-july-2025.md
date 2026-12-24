# RMUC 2025 Referee Client Interface Manual, Student Edition (July 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814757 -->
<!-- section: rules/referee-system -->
<!-- about: Screen-by-screen guide to the referee client in the RMUC 2025 student event engine, for teams running their own practice matches. -->

A 33-page screen guide to the referee client in the student edition of the RMUC 2025 event engine, the software used to run a match. The PDF's text layer is garbled, so this note is partly inferred from recoverable text; check details against the screenshots.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/c358c3216ee94ad28096d78d18c290031761220353360/RoboMaster%202025%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E8%A3%81%E5%88%A4%E7%AB%AF%E7%95%8C%E9%9D%A2%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C-%E5%AD%A6%E7%94%9F%E7%89%88%EF%BC%88202507%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814757) · 33 pages · 2025

## Key points

- Useful if your team hosts practice matches or scrimmages on the 2025 student event engine. It explains the referee's screens; it does not appear to cover game rules or the serial protocol.
- The client is split into match status, operation, robot, field component, checklist, system lock, anomaly alert, settings and settlement screens. Robots and field components each have a second, more detailed screen.
- The operation screen moves the match through its stages: 3 min preparation, 15 s self-check, 5 s countdown, then the match. It also handles technical timeouts of 2 or 3 min for either side.
- During the self-check, serious anomalies are shown and the client pauses by itself with 7 s left. The referee can then ignore the anomaly and continue, or fix it first.
- The checklist also gates the start: if required items are still unticked when 10 s of preparation remain, the match pauses until they are confirmed. Items can be edited in settings, apparently up to 8 characters each.
- Penalties are issued by picking a robot and a card. They sync to the server by button or automatically after about 5 s, and a red card asks for a second confirmation.
- Robot tiles color-code video link quality. The legend appears to use bands of above 10 Mbps, 2 to 10 Mbps and below 2 Mbps.
- The field component screens give manual control for testing: base armor and dart target, outpost armor rotation (either direction, half or full speed), ore exchange station, dart launcher gate, and power rune states.
- The base dart target position is shown as an offset from -280 mm to 280 mm, with 0 mm at the center. Buttons send it to the fixed positions or run its self-check.
- Anomaly alerts are grouped into field components, server and other devices, and robots R1-R9 and B1-B9. Alerts can be ignored singly or by group, but a server frame rate warning (below 30 FPS) cannot be ignored.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | Contents and screen overview |
| 5 | Match status screen |
| 6-9 | Operation screen: stages, timeouts, timers |
| 10-12 | Robot screen, status icons, video link legend |
| 13 | Issuing penalties |
| 14 | Robot detail screen |
| 15-17 | Field components: overview, base, outpost |
| 18-19 | Ore exchange station and dart launcher |
| 20-21 | Power rune and aerial robot equipment |
| 22 | Pre-match checklist |
| 23 | System lock |
| 24-26 | Anomaly alerts and frame rate warning |
| 27-30 | Settings |
| 31 | Settlement screen |
| 32 | Log export |
| 33 | Server control |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
