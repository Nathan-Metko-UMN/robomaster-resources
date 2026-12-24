# Answer key: "From Hand Derivation to a Running Robot Dog" balance control worksheet

<!-- source: https://github.com/NONONODOUBT/shoutui-daogoupao -->
<!-- section: embedded/tutorials -->
<!-- about: One-page worked answers on two-link leg geometry, body leveling on a tilted board, and why high gain fails with delay. -->

One-page answer key, dated 2026-11-05, to a five-question worksheet on how a legged robot dog stays level on a tilting board. It comes from the NONONODOUBT/shoutui-daogoupao repository. No RoboMaster team or robot is named; the leg geometry and delay lessons may carry over to wheel-legged robots.

[Chinese PDF](https://raw.githubusercontent.com/NONONODOUBT/shoutui-daogoupao/main/%E5%9B%9B%E8%B6%B3/%E4%B8%80%E5%8F%AA%E7%8B%97%E6%80%8E%E4%B9%88%E7%AB%99%E8%B5%B7%E6%9D%A5/%E7%BB%83%E4%B9%A0%E5%8D%95_%E7%AD%94%E6%A1%88.pdf) · [Repo](https://github.com/NONONODOUBT/shoutui-daogoupao) · 1 page

## Key points

- Leg height: with the foot directly under the hip and two equal links L, h = 2L*cos(theta), and the knee bends by 2*theta. For 2L = 0.410 m and h = 0.286 m, theta is about 45.8 deg and the knee about 91.7 deg.
- Shortening the leg to 0.266 m raises theta to about 49.5 deg, so a 2 cm height change costs roughly 3.7 deg at the hip.
- Body roll on a tilted board: body angle = board angle + arctan(dh / W), where dh is left leg length minus right leg length and W is the stance width. The leg difference that levels the body is dh* = -W*tan(board angle).
- Worked case: with W = 0.318 m and a 10 deg board (left side higher), the left leg must be about 5.6 cm shorter than the right.
- Near level, the remaining leg correction is about -W times body roll. Applying a fraction alpha of it every 20 ms gives a roll-to-leg-rate gain w = -alpha*W/0.02, about -1.59 for alpha = 0.1.
- A gain of magnitude 9.2 converts back to alpha of about 0.58. The key predicts it will fall over, because alpha = 0.3 and alpha = 1 both fell with a 20 ms delay.
- Delay demo, correcting from an error two steps old: gain 0.15 decays smoothly from 1 to 0.24 in six steps, while gain 0.75 overshoots to -1.44 and keeps growing. Lesson: with delayed feedback, a stronger correction can destabilize the loop.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Q1: leg height and knee angle |
| 1 | Q2-Q3: leg length difference that levels the body |
| 1 | Q4: converting a per-step correction to a rate gain |
| 1 | Q5: how delay turns high gain into oscillation |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
