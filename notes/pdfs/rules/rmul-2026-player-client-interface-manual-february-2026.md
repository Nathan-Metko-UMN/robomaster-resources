# RMUL 2026 Player Client Interface Manual (February 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804785 -->
<!-- section: rules/referee-system -->
<!-- about: Guide to the RMUL 2026 operator client: installation, screen layout, hotkeys, heat ring, module lights, projectile purchase and custom UI area. -->

A 20-page illustrated guide to the operator screen of the RoboMaster 2026 University League (RMUL) client, released February 2026 with the match engine. It covers setup, the main display, pop-up panels and the end-of-match screens. It says the newest client version overrides the manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8860284898fa409283de33132d00a9921770377707271/RoboMaster%202026%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E9%AB%98%E6%A0%A1%E8%81%94%E7%9B%9F%E8%B5%9B%E9%80%89%E6%89%8B%E7%AB%AF%E7%95%8C%E9%9D%A2%E8%AF%B4%E6%98%8E%E6%89%8B%E5%86%8C%EF%BC%8820260206%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804785) · 20 pages · RoboMaster Organizing Committee (DJI) · 2026

## Key points

- Setup: start the client with Start.bat in its root folder. It needs .NET 7.0 and the Visual C++ runtime; both installers ship in the client's StreamingAssets\Tools folder. Reboot after installing them.
- A custom controller needs its own driver, Windows_CDM21228_Setup.exe, found in the same Tools folder.
- Recommended PC: i5-11400H, 16 GB RAM, RTX 3050 4 GB, with the newest graphics driver. Screen recordings are saved to D:\video.
- Leave video link decoding on automatic, which adapts to the PC hardware. Switch to forced software decoding only if no picture appears.
- Victory points: each side starts with 200. Holding the control zone drains 1 point per second from the opponent, and each destroyed robot costs its own team 20. A side at 0 loses the round at once.
- The ring around the crosshair shows barrel heat against the limit: normal below half, yellow warning from half to three quarters, red warning from three quarters up to the limit. At or above the limit the robot loses health.
- Module lights: green is normal, red is disconnected or unpowered. Yellow means the speed-measuring module is treated as offline because it was mounted incorrectly. Hold ~ to see each module and the damage received, by type.
- Keys: hold Tab for all robots' health and performance limits, P for settings, O to buy 17 mm projectiles, I for 42 mm, F12 for the key list.
- Set chassis and shooter type in the P panel during the preparation or self-check stage. If they are still unset when the match starts, the system assigns a default type.
- Buying projectiles fails if the shooter is missing or disconnected, the robot is not at the supply point, or coins are short. The +20 button can be clicked repeatedly, and a second confirmation is required.
- The key display has two parts: one shows the keys and mouse inputs being pressed, the other shows what was actually sent to the robot.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Installation, drivers, PC specification, video decoding |
| 4 | Labeled overview of the main screen |
| 5-7 | Victory points, scoreboard, economy, robot status icons |
| 8 | Crosshair and barrel heat ring |
| 9 | Own robot panel and module status lights |
| 10-11 | Message areas, key display, warnings |
| 12-13 | Tab panel and ~ panel |
| 14 | Settings panel: login, video link, performance type, custom UI |
| 15-16 | Buying projectiles and reasons it fails |
| 17 | F12 help panel |
| 18-19 | End-of-match animation and results |
| 20 | Screen area where custom UI can be drawn |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
