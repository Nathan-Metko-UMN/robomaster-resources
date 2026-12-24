# 17 mm center-feed feeder wheel design notes, Xiangtan University Zhuxi team, 2025

<!-- source: https://bbs.robomaster.com/article/810699 -->
<!-- section: mechanical/feeder -->
<!-- about: How to size a 17 mm center-feed feeder wheel that resists jams, with check formulas, separator material lessons and bearing placement. -->

Design notes from August 2025 by a graduating member of Xiangtan University's Zhuxi team, on the 17 mm center-feed feeder wheel for their omni-wheel infantry. Written for knowledge handover; the author says it lacks extensive testing.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/a6939cb032ff4e5cbd3d0bde3619ed781757483855153/17MM%E4%B8%AD%E5%BF%83%E4%BE%9B%E5%BC%B9%E6%8B%A8%E7%9B%98%E8%AE%BE%E8%AE%A1%E8%AF%B4%E6%98%8E%E5%8F%8A%E7%BB%8F%E9%AA%8C%E5%88%86%E4%BA%AB.pdf) · [Forum post](https://bbs.robomaster.com/article/810699) · 8 pages · Zhuxi, Xiangtan University · 2025

## Key points

- Goal is simple, stable and good enough, not record fire rate. Design maximum is 25 Hz for the 9-claw wheel and 33 Hz for the 12-claw one; the author warns that chasing rate without matching vision causes jams and wastes projectiles.
- Sizing starts at the rising ammo path in the center: its inner bend uses an MR62ZZ bearing (6 mm OD). With a 6708Z bearing (40 x 50 x 6 mm) inside the claw wheel, the projectile ring is 54 mm inner and 90 mm outer diameter, centered on a 72 mm circle.
- Core idea: split the path into the ring, the inward turn and the rise. Make the ring tangent to the inward turn, and the inward turn tangent to the rise, so projectiles pass smoothly both when feeding and when backing out.
- Finish the inward turn before the rise begins. The author blames overlap of the two for most jams seen in 42 mm center feeds, using a copied early failed design as the example. Separating them also reduces projectile spin during the rise.
- Checks for 17 mm: pi*D > (18+5)*Z and L^2 < [(D-18-d)/2]^2 - (9+d/2)^2. D is the path circle diameter, Z the claw count, d the inward turn's inner diameter (6 mm here), L the rise exit center to entry plane (15 mm here), 5 the claw bearing diameter.
- For 42 mm, replace 18 with 44 and 9 with 22 in the same checks, and enlarge both bends: the inward turn for smoother backing out, the rise for smoother pushing. This was not tested; the team did not plan a 42 mm center feed for 2025.
- The layer separator is one metal 3D-printed part that also forms the inner guides and the back-out ramp. Hand-beveled aluminum or carbon plate gave inconsistent results, and plastic prints deformed in jams, then broke. The only revision was nylon to 6061 aluminum.
- To cut drag, line the outside of the inward turn with bearings and put bearings on the claws where they touch projectiles. Bearings with a built-in threaded stud take less space than a screw plus miniature bearing.
- Keep exit guide rails higher than the projectile's radius, or claw and rail squeeze it upward and it jams at high rate. Raising the rail bearings to 9 mm above the wheel floor and adding claw bearings let the team's center-exit and side-exit feeders run at about 28 Hz.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Design goals, fire rates and minimum size |
| 2-3 | Drawing the basic claw shape |
| 3-5 | Core section: three path segments, tangency and jam cause |
| 5 | Check formulas for other claw counts |
| 5-6 | Layer separator: materials and failures |
| 6-7 | Drag reduction, bearings and exit rail height |
| 7-8 | Applying the method to 42 mm |
| 8 | Limits, schedule and what was not tested |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
