# RMUC 2026 Referee Client Interface Manual, Student Edition (July 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804784 -->
<!-- section: tools/referee-sim -->
<!-- about: Guide to the referee client in the RMUC 2026 student match engine: match flow, robot and prop controls, fault alarms, virtual props and logs. -->

Slide-style manual for the referee client in the student edition of the RMUC 2026 match engine, the software used to run a match with a server, robots and field props. It explains each panel, button and alarm. Author not stated; file name is marked 202607, file date is September 2025.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f451b6fdba094266871e10522af0845d1783394586866/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E8%A3%81%E5%88%A4%E7%AB%AF%E7%95%8C%E9%9D%A2%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C-%E5%AD%A6%E7%94%9F%E7%89%88%EF%BC%88202607%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804784) · 36 pages · 2026

## Key points

- Match flow in the client: 3 min preparation, 15 s self-check, 5 s countdown, match, settlement. The operation panel changes its buttons at each stage, and an extra panel can jump to a stage, reset the match, add coins or declare a loss.
- If a fault exists during self-check, the client warns and pauses automatically with 7 s left. The referee can ignore faults and go on, or resume with a re-check, which pauses again if the fault is still there.
- Team technical timeouts are 2 or 3 min. Once a 2 min timeout is used up, the referee can switch it to an official pause, whose timer restarts from 0:00 and has no time limit.
- Video link warnings: the new link shows no warning above 10 Mbps, one level at 2-10 Mbps and another below 2 Mbps. The old link uses 14000 and 250 as its thresholds, with no unit given.
- Yellow cards take effect on one click, while a left click on red asks for confirmation. Penalty records sync to the server every 5 s, but the manual advises a manual sync after entering each reason.
- The second-level robot panel switches power to gimbal, shooter and chassis separately, adds experience, sets shooter type, chassis type and power curve, and looks up module serial numbers and versions.
- To move a destroyed robot, use temporary activation to power it under the rule logic, then restore rule control once it is in place so that it goes back to the unpowered state.
- Prop panels cover base, outpost, technology core, dart launcher, power rune, the 'flying cat' drone carrier and radio broadcast. The base dart target moves between -280 mm and +280 mm, and jamming has three levels with a six-digit key.
- Virtual props let a team test without field hardware: simulated dart hits on outpost and base, small or large power rune activation with any ring total and arm count, and energy unit steps at the technology core.
- A custom checklist (8 characters per item in the Chinese interface) pauses the match with 10 s of preparation left if any item is unticked. It resets after each round.
- A server frame rate below 30 FPS raises an alarm pinned to the top that cannot be ignored. The server window hides itself at start, and the manual warns not to hide, open or close it during a match.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Main screen layout and match status panel |
| 6-9 | Operation panel, timeouts, self-check pause, extra buttons |
| 10-13 | Robot panel, status icons, video link levels, penalties |
| 14 | Second-level robot panel: power, modules, serial numbers |
| 15-17 | Field props: overview, base, outpost |
| 18-19 | Technology core and dart launcher |
| 20 | Power rune controls |
| 21-22 | Flying cat drone carrier and radio broadcast |
| 23 | Pre-match checklist behavior |
| 24-27 | Notices, fault panel and frame rate alarm |
| 28-31 | Settings: general, checklist, fault subscriptions, operator clients |
| 32 | Settlement panel |
| 33-34 | Virtual props for simulated interaction |
| 35-36 | Log software and server window |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
