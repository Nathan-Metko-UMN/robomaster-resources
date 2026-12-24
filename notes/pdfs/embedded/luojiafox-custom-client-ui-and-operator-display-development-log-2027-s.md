# Luojiafox custom client: UI and operator-display development log, 2027 season

<!-- source: https://github.com/CHEOUS128/luojiafox -->
<!-- section: embedded/referee-ui -->
<!-- about: Development log of a custom operator client: crosshair heat display, fire-rate protection, hit-reference score and frame-matched video data. -->

Running log of 13 entries (Nov 29 to Dec 19, 2026) on a custom operator client and the team's own practice game. It covers the crosshair heat display, a hit-reference score, and sending that score with the correct video frame. Most of the UI was tested in the game; only the last entries reach the real client.

[Chinese PDF](https://raw.githubusercontent.com/CHEOUS128/luojiafox/main/Custom%20Terminal/luojiamaster/%E5%BC%80%E5%8F%91%E8%AE%B0%E5%BD%95/%E7%BB%88%E7%AB%AF%E4%BC%98%E5%8C%96%E5%8E%86%E5%8F%B2.pdf) · [Repo](https://github.com/CHEOUS128/luojiafox) · 9 pages · Luojiafox (Luojia) project; school not stated in the document · 2027

## Key points

- Barrel heat sits beside the crosshair because operators missed it in the lower left. Two translucent brackets fill from white to orange-red, turning at 70% and redder above 90%. The center stays clear and the overlay ignores the mouse.
- Heat protection checks, before each shot, whether current heat plus one shot would pass the limit. If so it waits without using ammo and resumes while the button is held. Muzzle speed stays at 22 m/s; only fire rate drops.
- The heat logic passed 323,192 assertions over 22 mode, role and heat-level combinations, each a 120 s hold. The log stresses that this protection must run where shots are actually fired, not in the UI or from slow heat feedback.
- First heat bars were too thin. At 1080p they became 2-6 px wide and 64-84 px high, 48-58 px from center. Status text then overlapped them, so heat numbers moved above and aim status below, with a gap of at least 12 px.
- The hit-probability display was withdrawn. 51.34% of the displayable samples rounded to 0% or 100%, and calibration had not covered the shooter's own movement. Replacement models also missed the acceptance limits.
- Its replacement is a "hit reference" score computed from aim error and estimated target translation and rotation. It is not a calibrated probability and never triggers firing. It blanks at once on lost track, stale data or auto-aim off.
- Custom data blocks hold at most 300 bytes, and the old client sent every block to the H.264 decoder. The new typed format splits video from score data and leaves the official protobuf and topics unchanged.
- Source frame ID and score travel with the decoder timestamp, so a score shows only on its own video frame. Arrival time is not accepted as proof of a match. One-way network delay is still unmeasured.
- In the final 150-packet test, Windows, amd64 and ARM builds each decoded the same 64 complete frames with matching frame IDs. The 73% score shown was a fixed test input, not a hit rate.
- Client 1.8.1 passed 18/18 tests on Windows and 19/19 on Ubuntu amd64. The ARM64 preview passed 18/19 under emulation: main video peaked at 1207.3 ms against a 250 ms limit, and the failure is published with the package.
- Still open at the last entry: native F11 full-screen check of the client, the official video and data link, sustained video on real ARM hardware, and operator trials.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Crosshair heat design and fire-rate protection logic |
| 2 | Bracket display, small-window readability, calibration coverage |
| 3 | Delivery in the practice game and repeat acceptance test |
| 4 | Thicker heat bars, probability problem, new layout |
| 5 | Milestone 2 limits, rejected probability models, file locations |
| 6 | Hit-reference score: display rules and page tests |
| 7 | Plan for sending the score through the 300-byte data channel |
| 8 | Typed video format, frame matching and first test results |
| 9 | Client 1.8.1 release, platform tests and known ARM failure |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
