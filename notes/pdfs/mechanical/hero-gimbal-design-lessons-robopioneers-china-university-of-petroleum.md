# Hero gimbal design lessons, RoboPioneers (China University of Petroleum, East China), 2021

<!-- source: https://bbs.robomaster.com/wiki/697214/7947 -->
<!-- section: mechanical/hero -->
<!-- about: Short 2021 slide deck on hero gimbal design: constant-length ammo path, lighter yaw bearings, a lower yaw axis with a PCB slip ring, and balance tips. -->

Short slide deck by Zhao Hongya of RoboPioneers for an online RMUL Shandong regional sharing session, February 2021. It covers problems met on a hero gimbal's pitch axis and yaw axis, plus balance, vibration and slip ring choice. It is old, so check current rules before reusing its size or weight choices.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202102/04/151531n0ocrcqsp3uyrg0c.attach/%E4%B8%AD%E7%9F%B3%E6%B2%B9%28%E5%8D%8E%E4%B8%9C%29-%E8%B5%B5%E7%BA%A2%E4%BA%9A%EF%BC%9A%E8%8B%B1%E9%9B%84%E4%BA%91%E5%8F%B0%E5%88%86%E4%BA%ABPPT.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7947) · 15 pages · RoboPioneers, China University of Petroleum (East China) · 2021

## Key points

- Pitch axis and ammo path: the center of one 42 mm projectile sits exactly on the pitch axis, and a small bridge supports the next, moving projectile. This keeps the ammo path the same length at every pitch angle.
- Feed consistency: the projectile should sit in a stable, repeatable position just before it enters the friction wheels. Decide how many projectiles wait near the barrel together with gimbal balance and how the large projectile is held in place.
- End of the ammo path: fix the pitch range first, then choose the tangent angle where the path meets the barrel. The goal is to keep the angle between barrel axis and path tangent as large as possible at the pitch limits.
- Yaw bearing: the crossed roller bearing was replaced by an equal-section ultra-thin bearing plus a thin-wall bearing to save weight and cost. The yaw assembly weighs 782 g without the slip ring.
- Yaw support posts: three options are listed, namely fully machined aluminum, flat milled parts with aluminum tube, or fiberglass plate with carbon fiber tube.
- Yaw height: the assembly was 153 mm tall with an MT50119 through-bore slip ring. Changing to a PCB slip ring cut the height to 70 mm, with a total weight of about 1000 g including the slip ring.
- Balance and vibration: the TX2 onboard computer and the pitch motor were moved to the rear to balance the gimbal. For stability, the advice is to use compliance so that random vibration becomes regular and controllable.
- Slip ring selection: buy standard parts from a large maker. Embedded control first lists the number of circuits, with spares, and the current for each; the mechanical group then picks a part to match.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Design background: 2019 and 2020 season fields |
| 5 | Constant-length ammo path through the pitch axis |
| 6 | Stable projectile position before the friction wheels |
| 7 | Tangent angle at the end of the ammo path |
| 8-9 | Yaw axis weight and cost, bearings, support posts |
| 10 | Yaw axis height and PCB slip ring |
| 11 | Gimbal balance, vibration, slip ring selection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
