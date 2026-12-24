# Jilin University TARS_Go: double-layer center-exit feeder wheel design notes (RM2022)

<!-- source: https://bbs.robomaster.com/article/9130 -->
<!-- section: mechanical/feeder -->
<!-- about: Design notes for a two-layer, center-exit feeder wheel with a reported 30 Hz maximum, covering jam fixes, material choices and known faults. -->

A 10-page design note from Jilin University's TARS_Go team that accompanies its open-source RM2022 feeder wheel mechanism. It explains the layout, the fixes for jams, material choices and open problems after two seasons of tuning.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/07/210517r115552251ze9m7e.attach/%E5%90%89%E6%9E%97%E5%A4%A7%E5%AD%A6-TARS_Go%E6%88%98%E9%98%9F-%E6%8B%A8%E5%BC%B9%E6%9C%BA%E6%9E%84%E5%BC%80%E6%BA%90%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9130) · 10 pages · TARS_Go, Jilin University · 2022

## Key points

- The feeder is a two-layer cylinder with forks that holds 8 projectiles per layer. The team reports up to 30 Hz, which it says meets the drone rules, and roughly a season of stable use. It never measured the jam rate.
- Projectiles leave from the middle of the feeder, not from a tangent at one side. This keeps the gimbal of a top-fed infantry symmetric, shortens the ammo feed path, and lets one module serve several robots.
- Two layers reduce empty shots. A fast single-layer wheel can knock falling projectiles away and leave a gap; with two stacked per slot, one refill within two wheel turns is enough.
- Jams came from upper projectiles entering the exit at the wrong height and getting pinched. A divider strip of 2 mm carbon fiber plate splits the layers at the exit; its height must match the forks so the upper projectile is not pushed down onto it.
- A stirring brush (PLA part with broom bristles) did reduce jams, but it was hard to make and had size errors. The team dropped it and adjusted fork and divider heights instead. Soft rubber parts were printed but never tested on a robot.
- Housing: PLA for early versions, then 8200 resin, which was brittle and yellowed, and finally 7100 nylon. 3D-printed dividers and guides worked very badly and needed frequent replacement, so both became engraved 2 mm carbon fiber plate; the divider's slope is filed by hand.
- Wheel: CNC 6061 aluminum is recommended, though it is probably the most expensive part. Fiber-filled nylon prints are good for checking the structure but not for long-term use. PA66 is a possible cheaper option, not yet proven for this wheel; it chips easily in machining.
- Fork length was found only by trial. The final version uses an M3x16 button-head hex socket screw with 5 bearings per fork, after versions with 6 bearings. The author still has no method for calculating this length.
- Known faults: the 30-37-4 bearing sticks on the motor mount and blocks removal of the 2006 motor mount, so the mount screws should move. One feeder also uses 80 MR63 bearings; the team suggests switching to MR52 to share stock with the feed path.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Goals, results and overall structure |
| 4 | Center exit and two-layer reasoning |
| 5-6 | Divider strip, fork geometry and stirring brush |
| 7-8 | Materials for housing, divider, guide and wheel |
| 9 | Assembly faults, cost ideas and fork length problem |
| 10 | Closing remarks and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
