# DJI RoboMaster Referee System Armor Modules AM01 and AM11: User Guide V1.0 (2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811816 -->
<!-- section: parts/referee-parts -->
<!-- about: Official 2018 guide to the AM01 and AM11 armor modules: mounting, daisy-chain wiring, status lights, size, weight and hit force limits. -->

DJI's official user guide, V1.0 from February 2018, for the small (AM01) and large (AM11) referee system armor modules. It covers mounting, wiring, status lights and specs. It is old, so check the current season's referee system manual before you rely on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/298dd2fc4eb64521b26b0b578fa6601b1758941501922/RoboMaster%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E8%A3%85%E7%94%B2%E6%A8%A1%E5%9D%97AM01%E5%8F%8AAM11%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811816) · 8 pages · DJI RoboMaster (official) · 2018

## Key points

- Sizes and weights: AM01 is 140 x 125 mm and 359 g; AM11 is 235 x 127 mm and 546 g.
- Both models run on 12 V, detect hits at up to 20 Hz, need at least 19 N to register a hit, and tolerate at most 490 N. Going over range can damage the module permanently.
- Chassis mounting uses armor support bracket B, sold separately. M4 screws fix the bracket to the top chassis plate and the module to the bracket. To mount a module on the main control module instead, use bracket A, which comes with that module.
- Modules are daisy-chained with 6-pin JST cables back to the armor port on the referee main control module. The cable carries both power and communication, and all ports on a module are equivalent.
- The included 6-pin CAN cable is about 400 mm long with AM01 and about 800 mm with AM11.
- Lights: steady red or blue means normal, fast blinking means a hit was detected, and slow blinking means ID setting mode.
- Fault lights: alternating red and blue means a damaged sensor. Continuous purple flashing means the module powered up but could not communicate with the referee system.
- Any protective guard you design must not touch the armor module, and the module itself must not be modified or decorated, because either can affect its operation.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Precautions and introduction |
| 3-4 | Box contents, cable lengths, part names and connector |
| 5-6 | Bracket dimensions, mounting steps and wiring |
| 6-7 | Status light meanings and fault codes |
| 7 | Specifications for AM01 and AM11 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
