# Low-cost P13 and P16 wheel gearboxes with wire-cut non-standard-module gears

<!-- source: https://bbs.robomaster.com/article/2290151 -->
<!-- section: mechanical/chassis -->
<!-- about: Design note for two low-cost planetary wheel gearboxes (13.21:1 and 15.95:1) with gear data, bearing preload, assembly tips and costs. -->

An 8-page design note dated December 2026 for two open-source compound planetary gearboxes: P13 (about 13:1, light and cheap) and P16 (about 16:1, for wheel-legged robots). The author's team is not stated. It covers gear data, bearing preload, assembly, fits and cost.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fed3e2d9bd2c462fbcb5161b6ea0eb2c1797158921428/%E4%BD%8E%E6%88%90%E6%9C%ACP13&16%E5%87%8F%E9%80%9F%E7%AE%B1%E5%BC%80%E6%BA%90B0.pdf) · [Forum post](https://bbs.robomaster.com/article/2290151) · 8 pages · 2027

## Key points

- P13 ratio is about 13.21:1, from sun 17, large planet 40, small planet 13 and ring 73 teeth. Its mounting base sits 20.5 mm from the wheel hub face and the hub seat is 65 mm in diameter, matching the commercial gearbox.
- P16 ratio is about 15.95:1, from sun 17, large planet 43, small planet 13 and ring 82 teeth. It uses the same paired angular-contact bearings as Shanghai Jiao Tong University's open-source design, for impact resistance.
- Wire cutting allows odd modules: 0.6 in the first stage, then 0.57 (P13) or 0.5216 (P16) in the second. This frees up tooth counts, keeps meshing counts coprime for even wear, and lets small profile shifts align both center distances.
- Stated cost is about 280 yuan for P13 and 380 to 550 yuan for P16. Wire-cut gears are 180 yuan per set, or about 130 each when buying four; the P16 bearings are the main extra expense.
- Assembly trap: the small planet has 13 teeth, an odd number, so the phase lines on all three planets must be parallel and also point the same way. Forcing the ring gear on out of phase tilts the planets, speeds up wear and can break teeth.
- P16 bearing preload has a window of only about 0.2 mm between a sharp rise in drag and a fully tightened cover. The low-cost aluminum parts vary 0.15 to 0.20 mm in thickness, about +/-0.75 mm over the stack, so calculating the fit is pointless with them.
- Two preload fixes are offered: threadlocker with frequent screw checks, or shims at the threaded joint, adjusted by trial. Avoid thick shims at the bearing itself, since the author warns that leg impacts can then damage it.
- Two planet bearing layouts are shown. Layout A uses the bearing flange, which has chipped in use; layout B is thought to take more axial load, but this was not tested. The author considers A good enough if the suspension absorbs most impacts.
- The two axial shims must total less than the 1 mm gap left in the model, which uses 0.5 mm below and 0.3 mm above. Leave about 0.2 mm of axial play.
- Bearing fits came from one physical test piece: 0.05 mm for the large output bearing and 0.02 mm for the small bearings. Testing stopped there for lack of money, and the note gives no load or lifetime results.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Design idea: non-standard modules, profile shift and backlash |
| 2-3 | P13 gear table, ratio, mounting dimensions and cost |
| 4 | P16 gear table, ratio and tooth rounding |
| 4-5 | Planet bearing layouts A and B |
| 5-6 | Bearing preload, tolerance stack and shim fixes |
| 6-7 | Gear phase alignment during assembly |
| 7 | Shim thickness and tested bearing fits |
| 8 | P16 cost and supplier contacts |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
