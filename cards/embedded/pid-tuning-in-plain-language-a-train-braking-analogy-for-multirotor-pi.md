# PID tuning in plain language: a train-braking analogy for multirotor pilots (2015)

<!-- source: https://bbs.robomaster.com/article/1089 -->
<!-- section: embedded/tutorials -->
<!-- about: Two-page beginner explanation of P, I and D using a braking train, with a simple tuning order for multirotors. -->

A 2-page beginner explainer of P, I and D for people tuning the APM drone flight controller. The page header names an electronics shop, Fengxun Electronics; it was shared in a RoboMaster PID resource post dated 2015-10-14. It is not tied to a robot or season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/14/101212d4zsidteskaku7s5.attach/%E2%96%B2PID%E8%B0%83%E8%8A%82%E7%9A%84%E9%80%9A%E4%BF%97%E5%8C%96%E7%90%86%E8%A7%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/1089) · 2 pages

## Key points

- The whole text rests on one picture: a train that cuts power 1 km before the platform and must stop exactly on the line. It has no control equation, code or real tuning values.
- P is the coasting speed at the cut-off point. Too high and the train overshoots, reverses and overshoots again, which is oscillation; too low and arrival is very slow.
- D is the brake. In the example, P rises from 100 to 120 and braking is staged at 500, 300, 100 and 10 m, cutting arrival from about 10 minutes to 5. Too much D makes the response sluggish.
- I corrects leftover error. If the train stops 1 m off, the next run shifts its braking point by 1 m. On a multirotor, the author says missing I shows up as a growing tilt and finally loss of balance.
- Tuning order: set D to zero, raise P until the craft overshoots and starts to oscillate, add D until the overshoot is gone, then set I last. Recheck I whenever P or D changes, since it depends on both.
- Treat it as intuition only. The author admits the straight-line P response is idealized and never occurs in practice, and the text does not cover integral windup, derivative noise or loop rate.

## Where to look

| Pages | Topic |
|---|---|
| 1 | What PID is, the train analogy, and the effect of P |
| 1-2 | D as staged braking |
| 2 | Tuning order for P and D on a multirotor |
| 2 | I term and the final P, D, I sequence |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
