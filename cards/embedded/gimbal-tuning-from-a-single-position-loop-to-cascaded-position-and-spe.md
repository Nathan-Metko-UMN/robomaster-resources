# Gimbal tuning: from a single position loop to cascaded position and speed loops (2018)

<!-- source: https://bbs.robomaster.com/article/4116 -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Short 2018 post on replacing a position-only gimbal PID with cascaded position and gyro speed loops, with the tuning order but no gain values. -->

One-page forum post from February 2018 by an unnamed author (team not stated) on why they dropped position-only PID on a gimbal and how they tuned a cascaded position and speed loop. It gives no gain values, code or plots.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201802/01/142115qgfjoxh5jf40gjcc.attach/%E4%BA%91%E5%8F%B0%E5%8F%8C%E7%8E%AF%E8%B0%83%E8%8A%82.pdf) · [Forum post](https://bbs.robomaster.com/article/4116) · 1 page · 2018

## Key points

- Position loop only: high gains made pitch and yaw stiff with no visible overshoot, but both motors buzzed at high frequency. Lower gains made the whole response soft.
- Even with high gains, the gimbal stayed soft close to the target angle, so aim error grew at longer range while the robot was driving.
- The yaw axis carries a lot of inertia. In the single-loop version its PID output was used only when the absolute error was very small, while the D term ran over the full range to brake early.
- The author got the single loop stable but abandoned it to protect the motors from the constant vibration.
- Final structure: the outer position loop uses the motor's own position feedback (as we read it) and outputs a target speed. The inner speed loop uses gyro angular rate and outputs motor current.
- Tuning order, step 1: tune the speed loop PID alone with target speed 0. Push the gimbal by hand; it should stop almost as soon as the hand does.
- Step 2: add the position loop with P only until it is basically stable, then a little D for stiffness and faster response. Finally, touch up the speed loop gains at zero target speed.
- Reported result, by feel and without measurements: even motion with no sudden jerks, almost no motor vibration, and a stiff, stable hold at the target.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Single-loop problems, cascaded loop structure, tuning steps and result |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
