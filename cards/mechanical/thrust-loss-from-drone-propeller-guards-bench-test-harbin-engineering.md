# Thrust loss from drone propeller guards, bench test (Harbin Engineering University, RM2023)

<!-- source: https://bbs.robomaster.com/article/43411 -->
<!-- section: mechanical/drone -->
<!-- about: Bench test of thrust and power lost to drone propeller guards: the frame, mainly its downstream side, causes about 20% loss, while the net adds almost none. -->

A 6-page bench test from February 2023 by a member of Harbin Engineering University's team, shared with its 2024 drone release. It measures how much thrust a full-coverage propeller guard costs on an F450-class motor. The guard rule it cites is from the 2020-2023 seasons, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/f7107b52cead4e77b76c2a584496915c/RM2023%E8%A7%84%E5%88%99%E4%B8%8B%E6%A1%A8%E4%BF%9D%E5%8A%A8%E5%8A%9B%E6%8D%9F%E8%80%97%E9%97%AE%E9%A2%98%E5%88%9D%E6%8E%A2.pdf) · [Forum post](https://bbs.robomaster.com/article/43411) · 6 pages · Harbin Engineering University · 2023

## Key points

- Why they tested: the team's 2022 guard (carbon fiber and 3D-printed frame, with a net woven from 0.8 mm Kevlar line and 502 super glue) was structurally reliable but cost a very large amount of thrust.
- Setup: 2216-size 810 KV motor, 10x4.5 propeller, 30 A ESC, 4S 95C packs of 750 and 850 mAh, and a motor thrust stand. Five cases were run, each repeated with three batteries: no guard, full frame, full frame plus net, downstream half only, upstream half only.
- Main finding: nearly all the loss comes from the guard frame. The fishing net (0.1 mm line, 30 mm mesh) added almost no loss, so slimming the frame matters more than thinning the net.
- At 52 W per motor, the bare propeller gave 420 g. A frame only on the upstream (intake) side gave 406 g, about 3% loss. A frame only on the downstream side gave 348 g, about 17% loss. Full guards lost roughly 20%.
- Design lesson: frame members in the propeller's outflow hurt far more than members on the intake side, so keep the downstream structure as sparse as possible.
- Guard weight adds to the airflow loss. For a 1400 g F450, estimated hover power per motor rises from 41.9 W to 65.4 W with a full frame (+56%), 58.5 W with downstream only (+40%) and 48.5 W with upstream only (+16%).
- The hover estimate assumes a full guard is about 14% of total weight and a one-sided guard about 10%, based on the team's own drone.
- Treat the numbers as rough. The author says the instruments were not professional grade and an F450 setup does not fully represent a competition drone. The net case oddly showed less loss than the bare frame, which is left unexplained.
- Likely typo in the source: the full-frame row lists 380 g with 22% loss, but 380 g is only about 10% below 420 g. A 22% loss would be near 328 g. The frame-plus-net row (344 g, 18%) is consistent.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Motivation, limits of the test, propeller guard rule |
| 2-3 | Equipment, method and test steps |
| 3-4 | Thrust versus power data and fitted curves |
| 4 | Qualitative conclusions |
| 5 | Thrust loss at 52 W and extra hover power estimates |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
