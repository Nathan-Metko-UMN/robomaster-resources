# Fluorescent 17 mm Projectile UV Charging Device: Installation Guide (RoboMaster 2019)

<!-- source: https://bbs.robomaster.com/article/6162 -->
<!-- section: mechanical/shooter -->
<!-- about: How to wire, mount, power and test the 2019 UV charging module that makes 17 mm fluorescent projectiles glow, with heat and UV safety notes. -->

Two-page guide dated June 2019, from the RM2019 projectile instructions, on wiring and mounting the UV module that makes 17 mm fluorescent projectiles glow. It was written for the 2019 finals, so check current rules and hardware before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201906/11/171806bztz4jg22tt7m24h.attach/%E8%8D%A7%E5%85%89%E5%BC%B9%E5%85%85%E8%83%BD%E8%A3%85%E7%BD%AE%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/6162) · 2 pages · 2019

## Key points

- Why it exists: for the 2019 finals the glowing projectile became an all-plastic fluorescent ball to improve 17 mm accuracy. Every robot with a 17 mm shooter (infantry, sentry, drone, some heroes) needed a UV charger between feeder and friction wheels.
- The kit has an XT30 input lead (12-30 V), a constant-current LED driver board, and two UV lamp boards. You cut and solder the wire between driver and lamps to your own length. Cover the driver joints with the supplied heat-shrink and insulate the lamp joints too.
- Wire the two lamp boards as the wiring figure shows, not in parallel. Parallel wiring lowers lamp power and leaves projectiles poorly charged.
- Power the lamps once after soldering, before mounting. Then cut two slots on opposite sides of the feed tube, as near the friction wheels as possible; about one 17 mm projectile away is suggested. Each lamp board has four half-round notches, 1.6 mm in diameter, that can be used to fix it.
- On ground robots, power it from the referee system's 24 V Ammo-Booster port, which switches on when the match starts. On drones the shooter already uses that port, so the team must make a splitter and connect the charger in parallel.
- Any other 12-30 V supply also works. The driver input has reverse-polarity protection; if the lamps stay dark, check lamp wiring, then driver power, then swap in the spare parts from the kit.
- The lamps run hot, so do not touch them. A metal feed tube is preferred, since 3D-printed, plastic or nylon tubes may soften or melt and need testing first. Leave the back of each lamp board uncovered for cooling.
- The lamp boards have an aluminum base, so poor insulation at solder joints or along the wire route can cause a short.
- The LEDs emit at 390 nm. Do not aim them at people, avoid long eye or skin exposure, and seal gaps between lamp and tube to limit light leaks.
- After fitting, test single shots and continuous fire and check that the glow is even. Teams could send the test video to the organizer to confirm it would pass inspection.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose, robots that need it, parts list and wiring figure |
| 1 | Dimension drawing of the charging device |
| 2 | Lamp mounting figure and installation steps |
| 2 | Power connection for ground robots and drones, troubleshooting |
| 2 | Heat, insulation and UV safety notes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
