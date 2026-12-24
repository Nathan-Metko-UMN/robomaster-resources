# RMUL 2025 Referee Client Interface Manual, Student Edition (20250219)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814759 -->
<!-- section: rules/referee-system -->
<!-- about: Guide to the student edition of the RMUL 2025 referee client: match stages, pauses, penalties, robot power control, fault panel and logs. -->

Screen-by-screen guide to the referee client in the student edition of the RMUL 2025 match engine, dated 2025-02-19. Useful to teams running practice matches or their own scrimmages with the referee system. It describes 2025 software; later seasons may differ.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d0a9640be3924aceb701eb2e6e6888ae1761220986013/RoboMaster%202025%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E8%81%94%E7%9B%9F%E8%B5%9B%E8%A3%81%E5%88%A4%E7%AB%AF%E7%95%8C%E9%9D%A2%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C-%E5%AD%A6%E7%94%9F%E7%89%88%EF%BC%8820250219%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814759) · 27 pages · 2025

## Key points

- Match flow in the client: 3 min preparation, 15 s self-check, 5 s countdown, then the match. The buttons on the operation panel change with each stage.
- The student edition supports only the official technical pause, which has no time limit. The manual still shows the 2 min red and blue team pauses, which can be switched to an official pause once the 2 min are used up.
- If faults exist when self-check starts, the client pauses by itself with 7 s left. One button ignores faults and continues; the other rechecks and pauses again if any fault remains.
- You can add your own pre-match checklist items, up to 8 characters each. If any are unticked with 10 s of preparation left, the client pauses. Once all are ticked, the referee must click the end-pause button to resume. Ticks reset after each round.
- The robot panel shows health, yellow cards, projectile count, buffs and cause of death. The video link rate is hidden above 14000 and shown between 250 and 14000; below 250 has its own warning state (no unit given).
- Right-click a robot to penalize it. A yellow card takes effect at once, while a red card asks for confirmation. Penalty records sync to the server every 5 s, and a manual sync after each entry is advised.
- The second-level robot panel can switch gimbal, shooter and chassis power, add experience, set shooter and chassis type, and show the chassis power curve, module versions and serial number lookup.
- To move a dead robot mid-match, temporarily activate it so chassis and gimbal get power, drive it into place, then press the button that restores rule control. Its power is cut again.
- Faults are grouped into mechanism/other and robot, sorted by fixed ID instead of time. Ignored faults turn grey and drop to the bottom; a new fault on an ignored card brings it back.
- A server frame rate below 30 FPS triggers a warning pinned to the top that cannot be ignored. It stays visible in a different style after the rate recovers.
- Keep the 42 mm projectile misdetection check enabled in the mechanism settings, since turning it off raises an error. Do not hide, open or close the server window during a match.
- After a match, eject all robots first and then kick all to disconnect them from the server. The log tool filters by robot and takes several keywords separated by |, plus reverse search.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Changes in this version |
| 4 | Main screen layout |
| 5 | Match status panel |
| 6-9 | Operation panel, pauses, self-check, extra buttons |
| 10-11 | Robot panel and status icons |
| 12 | Issuing penalties |
| 13 | Second-level robot panel |
| 14 | Central buff point status |
| 15 | Pre-match checklist |
| 16-18 | Fault panel and frame rate warning |
| 19-23 | Settings: general, mechanism, region, checklist, fault subscription |
| 24 | Penalty records and server sync |
| 25 | Round result panel |
| 26 | Log software |
| 27 | Server window warning |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
