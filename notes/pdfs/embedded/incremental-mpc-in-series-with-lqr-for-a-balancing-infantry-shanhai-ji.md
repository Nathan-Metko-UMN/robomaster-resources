# Incremental MPC in series with LQR for a balancing infantry (Shanhai Jijia, RM2025)

<!-- source: https://bbs.robomaster.com/article/810688 -->
<!-- section: embedded/balance-control -->
<!-- about: Short derivation of an incremental MPC used with LQR to cut wheel torque demand on a balancing infantry, with a closed-form solution for microcontrollers. -->

A 4-page math note from a personal RM2025 open-source release of a balancing infantry. It derives an incremental model predictive controller (MPC) that works with an LQR and is light enough for a microcontroller.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/607f7bf6b4e74407aea34a90a6a2758f1757432523820/LQR%E4%B8%B2%E8%81%94MPC.pdf) · [Forum post](https://bbs.robomaster.com/article/810688) · 4 pages · Shanhai Jijia · 2025

## Key points

- Problem: the author blames the robot's loss of balance on wheel motors that cannot deliver the torque the controller asks for.
- Shanghai Jiao Tong University's Jiaolong team compensates wheel torque, but the author says that is not possible here without changing motors. The chosen fix is to use MPC to weaken joint torque, which lowers the wheel torque demanded.
- Method: the discrete linear state-space model is rewritten in incremental form, then stacked over the prediction horizon. Prediction and control horizons are set equal to keep the math simple.
- The cost function has three weights: state, terminal state and control effort. The state terms speed up convergence. The control term keeps inputs small, which also limits power to some degree.
- Chassis power is not in the cost function. The author found that the terms in the power formula cannot be decoupled, so power cannot be written in the form this MPC needs. For the formula itself, the note points to a separate Simscape simulation of the balancing infantry.
- The author says a constrained MPC with rolling optimization would be the best answer, but judges it too complex for a microcontroller.
- Without constraints, the problem becomes a quadratic program solved by setting the derivative to zero. The resulting closed-form solution is what makes it practical on a microcontroller.
- Limits: the note stops at choosing dimensions for the Harbin Engineering University balancing model. The extracted text shows no tuning values, code or test results, and its equations are missing, so check them in the PDF.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Reason for adding MPC, incremental state-space model |
| 2 | Prediction matrices and cost function |
| 3 | Meaning of each cost term, why power is left out, quadratic program |
| 4 | Closed-form solution and model dimensions for deployment |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
