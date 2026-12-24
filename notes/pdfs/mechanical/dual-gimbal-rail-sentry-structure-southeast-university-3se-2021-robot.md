# Dual-Gimbal Rail Sentry Structure, Southeast University 3SE, 2021 Robot

<!-- source: https://bbs.robomaster.com/wiki/697214/8880 -->
<!-- section: mechanical/sentry -->
<!-- about: Slides on Southeast University 3SE's 2021 rail sentry with two gimbals: targets, chassis, ammo feed, yaw design and an honest self-review. -->

Slides by Southeast University's 3SE team on the mechanical design of their 2021 dual-gimbal sentry, shared at a 2022 Jiangsu RMUL exchange. The robot ran on a rail; later seasons moved the sentry to the ground, so the chassis concept is outdated. Text is sparse and many pages have only a heading.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/24/163902gbisxyo312sn1ig8.attach/%E4%B8%9C%E5%8D%97%E5%A4%A7%E5%AD%A63SE%E5%93%A8%E5%85%B5%20%E6%80%BB%E4%BD%93%20%E7%BB%93%E6%9E%84.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8880) · 20 pages · 3SE, Southeast University · 2021

## Key points

- The team started from three match needs: stay alive, protect its own outpost and base area, and attack the enemy outpost. Performance targets, the overall layout and the work schedule followed from these.
- Targets: a steady 29 m/s muzzle speed, all shots landing on a small armor plate within 8 m, and auto-aim that can hit spinning robots with armor plates at staggered heights. The shooter page mentions 6 m and 8 m, but the text gives no spread figures.
- The team lists real projectile diameter as 16.8 mm, plus or minus 0.2 mm, a useful input when choosing friction wheel spacing and compression.
- Chassis: an aluminum square tube frame driven by two 3508 motors. Springs recover kinetic energy to cut losses, photoelectric sensors detect the rail ends, and a laser rangefinder gives position along the rail.
- Upper gimbal: adapted from the infantry gimbal, with a larger magazine, a simplified pitch axis and direct-drive yaw. The targets call for 360 degree rotation and good downward pitch, to hit robots ahead at different heights and the distant outpost.
- Lower gimbal: yaw is driven through a timing pulley, and a hollow center shaft carries both projectiles and wiring. The target is 360 degree rotation covering the area below and the high ground. Its magazine is built into the chassis.
- Self-review, strengths: strong firepower, accurate shooting, sound tactics, and fairly high reliability credited to reusing many proven designs.
- Self-review, weaknesses: the robot was too heavy, the lower gimbal's firing coverage was too small, there was little innovation, and it performed poorly against moving targets.
- Advice to less experienced sentry groups: combine already tested designs first, then innovate in selected areas once you have experience.
- Schedule lesson: the mechanical group should deliver a reliable, steady-shooting sentry early, even if its performance is modest, because embedded control and vision tuning time brings out most of its potential.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Match needs and performance targets |
| 6-7 | Overall layout: chassis, upper and lower gimbals |
| 9 | Work schedule |
| 11-12 | Chassis drive |
| 13 | Quick-release mechanism |
| 14 | Yaw axis structure |
| 15-16 | Feeder wheel and lower ammo feed |
| 17 | Shooter and projectile size |
| 19 | Strengths and weaknesses |
| 20 | Lessons for sentry groups |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
