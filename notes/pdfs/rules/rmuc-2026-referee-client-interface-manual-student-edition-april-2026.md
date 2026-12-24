# RMUC 2026 Referee Client Interface Manual, Student Edition (April 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804784 -->
<!-- section: rules/referee-system -->
<!-- about: Guide to the referee client in the RMUC 2026 student match engine: match flow, penalties, robot and prop controls, error alerts, virtual props and logs. -->

Screen-by-screen guide to the referee client in the student edition of the RMUC 2026 match engine, the software teams can use to run their own practice matches. It covers match flow, penalties, robot and field prop controls, error alerts and simulated props. The file name is marked 202604.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ca2327df576f47c0bd0055485ad0800e1775103720851/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E8%A3%81%E5%88%A4%E7%AB%AF%E7%95%8C%E9%9D%A2%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C-%E5%AD%A6%E7%94%9F%E7%89%88%EF%BC%88202604%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804784) · 36 pages · 2026

## Key points

- New in this version: virtual props, the technology core (the ore exchange station is gone), a broadcast prop for radar information and jamming waves, a progress display for countering the drone, and a tunnel buff icon.
- Virtual props let you test without field hardware. The page opens with the referee client and logs in props one by one or all at once: technology core, outpost, base and power rune.
- Simulated events include placing or pulling an energy unit in the technology core, dart hits on the outpost or on four base target modes, and small or large rune activation with any total ring score and number of lit arms.
- The extra controls can jump straight to the 3 min setup, 15 s self-check or 5 s countdown, reset the match, add coins to a team, declare a loss, or give both teams a yellow card. After a match, use remove all robots first, then kick all.
- If the self-check finds an error, a warning appears and the match pauses itself at 7 s remaining. The referee either ignores the errors or resumes with a new check, which pauses again if a fault remains.
- Unticked checklist items also pause the match, with 10 s of setup left. Checklist entries are user-defined, up to 8 characters each. The ticks clear after every round, but the entries stay.
- The robot detail panel switches gimbal, shooter and chassis power, adds experience, sets shooter and chassis type, and looks up module serial numbers and versions. Temporary activation powers a dead robot so it can be moved; afterwards return it to rule control.
- Video link rate icons change at two thresholds: no icon above 14000 on the old link or 10 Mbps on the new one, a middle level down to 250 or 2 Mbps, and a low level below that. The old link's unit is not given.
- Base controls move the dart target to -280 mm, 0 or +280 mm, or to a random point, and can simulate a dart launch or hit. The outpost armor spins at half or full speed either way and must be reset before its electromagnet lock is used.
- A server frame rate below 30 FPS raises an alert pinned to the top that cannot be ignored. The server window hides itself at startup; do not show, hide or close it during a match.
- The log viewer filters by robot and searches several keywords separated by a vertical bar. It also supports inverse search, a debug mode, and saving filtered or unfiltered live logs.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Changes in this version |
| 4-5 | Main screen layout and match status panel |
| 6-9 | Match stages, technical pauses, self-check, extra controls |
| 10-12 | Robot panel, status and buff icons, video link rates |
| 13 | Yellow and red cards, penalty log |
| 14 | Robot detail panel |
| 15-17 | Field prop panels: base and outpost |
| 18-19 | Technology core and dart launch station |
| 20-22 | Power rune, drone transfer device, broadcast |
| 23-24 | Checklist and system notices |
| 25-27 | Error panel, sorting, ignoring, frame rate alert |
| 28-31 | Settings |
| 32 | Result screen |
| 33-34 | Virtual props |
| 35-36 | Log viewer and server window |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
