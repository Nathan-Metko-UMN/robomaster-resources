# RMUL 2026 Referee Client Interface Manual, Student Edition (27 Feb 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804785 -->
<!-- section: rules/referee-system -->
<!-- about: Guide to the RMUL 2026 student-edition referee client: match phases, pauses, penalties, robot power control, fault alerts, checklist and logs. -->

Screen-by-screen guide to the referee client in the student edition of the RMUL 2026 event engine, the software used to run University League matches. Its author is not named. Useful if your team hosts practice matches or wants to know what referees see.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/a163c89c5f884fd8b4d94d5062cba5a41773123441484/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E8%81%94%E7%9B%9F%E8%B5%9B%E8%A3%81%E5%88%A4%E7%AB%AF%E7%95%8C%E9%9D%A2%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C-%E5%AD%A6%E7%94%9F%E7%89%88%EF%BC%8820260227%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804785) · 26 pages · 2026

## Key points

- Match flow in the client: a 3 min preparation period, a 15 s self-check, a 5 s countdown, then the match. The operation panel shows different buttons in each phase.
- The student edition only supports the official technical pause, which has no time limit. The 2 min red and blue team pauses are described in the manual but cannot be used in this edition.
- If a fault is still open during self-check, the client warns and pauses with 7 s left. The referee can ignore it and continue, or mark it fixed, which triggers a new check and another pause if the fault remains.
- The pre-match checklist is user-defined, with at most 8 characters per item. If any item is unticked with 10 s of preparation left, the match pauses until all are ticked. Ticks reset after each round.
- Right-click a robot panel to issue penalties. A yellow card takes effect at once, while a red card asks for confirmation. Penalty records sync to the server every 5 s, but a manual sync after entering each reason is advised.
- The robot detail panel can switch gimbal, shooter and chassis power, add experience, set chassis and shooter type, look up serial numbers and module versions, and show the chassis power curve and video link temperature.
- After powering up a dead robot to move it, press the restore-rule-control button to return its power to the normal rule state. Marking a speed-measuring module as badly installed treats it as offline and cuts shooter power.
- Video link icons have three levels: nothing shown above 10 Mbps, one icon for 2 to 10 Mbps, and another below 2 Mbps. Separate icons flag a disconnected robot, operator client or video link.
- A server frame rate below 30 FPS raises an alert pinned to the top of the fault panel. It cannot be ignored and stays visible in a changed style after recovery.
- Keep the large-projectile misdetection check enabled in the mechanism settings, because turning it off raises an error. Do not hide, open or close the server window during a match.
- To clear the server after a match, first eject all robots, then kick them all to disconnect them. Field props are not affected by either action.
- The log viewer can filter by single robot and search several keywords separated by a vertical bar. It also supports inverse search and a debug mode.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Main screen layout and match status panel |
| 5-6 | Operation panel by phase, technical pauses |
| 7 | Self-check faults and manual timers |
| 8 | Extra controls: resets, forfeits, ejecting robots, adding coins |
| 9-10 | Robot panel, status icons, video link levels |
| 11 | Issuing and recording penalties |
| 12 | Robot detail panel and power control |
| 13 | Control zone status |
| 14 | Pre-match checklist behavior |
| 15-17 | Fault panel, ignoring faults, frame rate alert |
| 18-22 | Settings: general, mechanisms, region, checklist, alerts |
| 23 | Penalty record syncing |
| 24 | Round result panel |
| 25 | Log viewer |
| 26 | Server window warning |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
