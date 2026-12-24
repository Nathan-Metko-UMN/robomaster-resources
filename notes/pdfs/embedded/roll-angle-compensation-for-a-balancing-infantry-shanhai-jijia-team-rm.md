# Roll Angle Compensation for a Balancing Infantry (Shanhai Jijia team, RM2025)

<!-- source: https://bbs.robomaster.com/article/810688 -->
<!-- section: embedded/balance-control -->
<!-- about: Short derivation of left and right leg length targets that keep a balancing infantry level on one-sided bumps, from an RM2025 open-source release. -->

Two-page derivation from the Shanhai Jijia team's RM2025 open-source balancing infantry release. It shows how to turn measured roll and leg lengths into left and right leg length targets that keep the body level when one wheel is on higher ground.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/a2cb262ab3d24db289cd5d3c0192676a1757432517921/%E7%BF%BB%E6%BB%9A%E8%A7%92%E8%A1%A5%E5%81%BF.pdf) · [Forum post](https://bbs.robomaster.com/article/810688) · 2 pages · Shanhai Jijia · 2025

## Key points

- Two cases need roll compensation: driving with one wheel on a raised single-side bridge, and turning at high speed. The team splits the job into leg length control and a thrust correction.
- Their explanation of the turning case: the real support force on the legs drops, so the thrust feedforward is too large, the legs extend and the body leans outward. The proposed cure is to change the leg thrust.
- Only the leg length half is worked out. The PDF announces thrust compensation but gives no formula, gains, code or test results for it.
- Inputs are left leg length Ll, right leg length Lr, half the wheel track R (all in m) and body roll. The ground slope d (rad) between the two wheel contacts follows from: tan d = [(Lr - Ll) cos(roll) + 2R sin(roll)] / [(Ll - Lr) sin(roll) + 2R cos(roll)].
- Body center height is h = Lr cos(roll) + R sin(roll). These final forms already include a flip of the roll sign relative to the drawing, so check your IMU sign convention before using them.
- The leg length difference needed for a level body is 2R tan d. Half of it is added to one leg's length target and half subtracted from the other, so it works on top of the normal leg length controller.
- Our check: the final formulas set the left target to h and the right to h - 2R tan d, but the page 1 drawing shows the right leg as the longer one, at height h. Left and right look swapped, so verify the direction on a stand first.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why roll compensation is needed, and the single-side bridge geometry drawing |
| 2 | Symbol table, slope and height derivation, final leg length targets |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
