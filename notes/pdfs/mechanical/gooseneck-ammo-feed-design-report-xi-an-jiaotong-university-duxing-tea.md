# Gooseneck Ammo Feed Design Report, Xi'an Jiaotong University Duxing Team, RM2025

<!-- source: https://bbs.robomaster.com/wiki/4571/767135 -->
<!-- section: mechanical/feeder -->
<!-- about: Tutorial on designing a double-link gooseneck ammo feed across the pitch axis, with sketch steps, key dimensions and a 75 mm low-profile hero version. -->

A 17-page design tutorial from Xi'an Jiaotong University's Duxing team, dated August 2025. It covers the flexible "gooseneck" ammo feed channel that carries projectiles across the pitch axis, based on the team's 2024 hero and 2025 sentry, for both projectile sizes.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/72cba221012d4f8683a41c449e2fa6911755157536072/RM2025-%E8%A5%BF%E5%AE%89%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%A6-%E7%AC%83%E8%A1%8C%E6%88%98%E9%98%9F-%E9%B9%85%E9%A2%88%E5%BC%B9%E9%93%BE%E8%AE%BE%E8%AE%A1%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4571/767135) · 17 pages · Duxing, Xi'an Jiaotong University · 2025

## Key points

- Core model: treat the shooter and the gimbal feed channel as two straight channels joined by an arc of constant diameter. A good gooseneck lets them tilt relative to each other with almost no change in path length, so the feeder wheel timing stays steady.
- Worked hero example: two 60 mm long, 44 mm wide channels and a 64 mm tangent circle. Over -30 to +30 degrees the path only shrinks from 120 to 119.61 mm, under 1% of a large projectile's diameter.
- Length error grows with tilt angle, so aim the gimbal channel's exit along the middle of the pitch range. With a 64 mm circle and 60 degrees of travel, the straight exit section must be at least 8.57 mm long.
- The team's design uses two links per side: a main link whose slot pin sits on the channel, and a secondary link whose slot pin sits on the main link. Straight link edges are enough to follow the ideal arc, unlike a single link, whose edge shape must be tuned.
- Slot shapes: the main link slot can be straight, slightly offset from its pivot. The secondary slot needs an arch of three arcs, each covering about a third of the pitch range, because a straight slot fits poorly and tends to interfere.
- Small-projectile example: 17.5 mm channel width, 18 mm tangent circle, 70 degrees of pitch travel, M2 screws as pivots with 4.5 mm outer rings. Draw one side, then mirror it about the exit line to halve the work.
- Gimbal channel advice: use two opposing arcs, since one arc pushes the pitch axis forward and hurts balance. For large projectiles the team uses about 44 mm width and has gone down to a 30 mm turning radius.
- Assembly: put a secondary link on both sides of the main link, leave the pivot screws and nuts slightly loose, and machine the links for less wear. Set the pitch hard stops inside the gooseneck's real range so ramp jumps or loss of control do not break it.
- Large projectiles are harder: at a 130 mm pitch axis height, the lower links tend to hit the gimbal channel. The hero version is therefore usually asymmetric and must be drawn together with the channel.
- For 2025 the team cut the hero's pitch axis height to 75 mm, aiming for a six-friction-wheel hero that can both lob shots and pass the tunnel. It gave up downward pitch and suggests offset arcs, elliptical curves and a reshaped main link slot.
- The team says the 2024 hero and 2025 sentry goosenecks ran smoothly from first assembly, so the report has no advice on fixing jams. It gives no test data, and the companion video had not been recorded.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | What the feed channel does, and the parametric gimbal channel sketch |
| 6-8 | Ideal gooseneck model, length-change figures and exit length |
| 9 | Single-link goosenecks from two other universities |
| 10-11 | Double-link concept, 2024 hero and 2025 sentry examples |
| 12-14 | Step-by-step sketch construction for small projectiles |
| 15-16 | Lowering the pitch axis: the 75 mm hero gooseneck |
| 17 | Reference open-source designs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
