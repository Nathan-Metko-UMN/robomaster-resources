# Motion compensation for an omni-wheel infantry chassis, Shanhai Jijia open source, 2024-2025

<!-- source: https://bbs.robomaster.com/article/810719 -->
<!-- section: embedded/chassis-control -->
<!-- about: Explains why a power-limited omni-wheel infantry veers when it starts moving while spinning, and a Kalman filter plus proportional correction that partly fixes it. -->

A 7-page technical note from the Shanhai Jijia (pinyin) embedded control open-source release for RM2024-2025. It explains why their omni-wheel infantry veers when it starts driving while spinning, and describes a velocity-estimate-plus-feedback fix.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/e2095bacfab647d987f3b29d7fafa8651757657290839/%E5%85%A8%E5%90%91%E5%BA%95%E7%9B%98%E8%BF%90%E5%8A%A8%E8%A1%A5%E5%81%BF.pdf) · [Forum post](https://bbs.robomaster.com/article/810719) · 7 pages · Shanhai Jijia (pinyin) · 2025

## Key points

- Symptom: after the robot settles into spinning in place, commanding translation makes it veer at the start. It straightens out after a while, and quick direction changes then stay straight until it settles into spinning in place again.
- Cause, per the author: the chassis runs near constant power, so spin rate must fall when translation is added. Wheel speeds must change sharply, and the power limiter stops them changing fast enough. Wheel speed-loop lag was ruled out because the veer appears only at the start.
- Velocity estimate: a Kalman filter fuses wheel-derived speed with acceleration, which partly suppresses wheel slip errors. Acceleration comes from the C board on the gimbal, rotated through gimbal pitch into the chassis plane.
- Four omni wheels give four equations for three unknowns, so there are four possible velocity solutions. The current version assumes no wheel is slipping and averages all four.
- Planned slip handling, not yet verified: flag a wheel as slipping when current is low and speed is high. With one slipping wheel, solve from the other three; with several, update the filter from acceleration only.
- Compensation: a proportional-only gain on the velocity error is fed back in reverse onto the velocity command, in gimbal-aligned axes. The gain is tied to spin rate because the drift grows as the robot spins faster.
- Results: compared with and without compensation at 100 W, plus a bumpy road run at slightly lower power. The author sees some improvement but calls it only average and says the parameters may need more tuning. The text gives no measured drift figures.
- The author also tried a phase-compensation-like method from a USTC video. It made the start straight, even better than this method, but the robot veered once spinning translation became steady, as the author expected. The author notes the two methods target different problems.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Symptom and first diagnosis |
| 2 | Power-limit cause and overview of the fix |
| 3-4 | Omni wheel kinematics, four-solution average, slip detection idea |
| 5 | Acceleration transform and Kalman filter model |
| 6 | Compensation law and 100 W run without compensation |
| 7 | 100 W run with compensation, bumpy road test, USTC method comparison |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
