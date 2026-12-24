# I Hiter (HIT) sentry vision algorithm and dual-gimbal design, 2022 regional exchange talk

<!-- source: https://bbs.robomaster.com/wiki/697214/8872 -->
<!-- section: mechanical/sentry -->
<!-- about: Slides on the I Hiter 2021 sentry: armor detection, Kalman prediction, spin detection, and the bearings, balance and ammo path of its two gimbals. -->

Slides by team I Hiter (Harbin Institute of Technology) from the RMUL 2022 Heilongjiang exchange meeting. They cover the auto-aim code and the two-gimbal mechanics of the team's 2021 season sentry. This is an old design, so check current sentry rules before copying it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202203/21/235207eajytas8t6ehcjp0.attach/RMUL2022%E9%BB%91%E9%BE%99%E6%B1%9F%E5%8C%BA%E5%9F%9F%E4%BA%A4%E6%B5%81%E4%BC%9A04-%E5%93%A8%E5%85%B5%E8%A7%86%E8%A7%89%E7%AE%97%E6%B3%95%E5%8F%8A%E5%8F%8C%E4%BA%91%E5%8F%B0%E6%96%B9%E6%A1%88%E5%88%86%E4%BA%AB.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/8872) · 21 pages · I Hiter, Harbin Institute of Technology · 2021

## Key points

- Vision scope: the 2021 work was mainly trimming code and fixing bugs for stability. The program finds enemy armor plates in the camera image, predicts pitch and yaw, and sends them to embedded control to aim the gimbal.
- Armor number recognition uses a small convolutional network: convolution layers with batch norm, ReLU and pooling, then average pooling, one fully connected layer and softmax.
- Target prediction uses a Kalman filter. The slides give state equations for two motion models, Singer and constant acceleration, both with position, velocity and acceleration on two axes as the state.
- Spinning targets are detected from a time queue of predicted coordinates: the code looks at how often the coordinates change and how often the barrel swings, then decides whether to use a separate firing mode.
- Lower gimbal bearing: a four-point contact ball bearing, which takes axial load both ways plus tilting moment. It suits loads that are purely or mostly axial, since it only runs properly in two-point contact. Parts clamp both rings from each side, and five parts are locked together from bottom to top.
- A spiral-shaped flexible disc sits in the lower gimbal drive. It tolerates poor coaxiality from the over-constrained structure, still transmits torque, and keeps gimbal vibration away from the motor.
- Clearances given for the lower gimbal: dimension b is 0.2 to 0.4 mm larger than dimension a, and a gap of 0.2 to 0.5 mm is left. The text does not say which faces these are, so check the drawing on page 16.
- Upper gimbal: the older layout had large mass offsets from both the pitch and yaw axes. The new one puts the center of mass close to where the two axes cross.
- Ammo path: the team found that bends hurt feeding most, so it cut their number. Projectiles rise to the highest point first, then take three bends in a nearly level plane. Resistance fell and the maximum fire rate rose somewhat.
- Admitted weak points: the upper gimbal performs better but is complex, slow to take apart, and its positioning balls are awkward to adjust. The authors ask for better ideas.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Vision goals and pipeline |
| 5 | Number recognition network |
| 6-10 | Kalman filter and motion models |
| 11 | Spinning target detection |
| 13-14 | Lower gimbal assembly, drive and moment paths |
| 15-16 | Flexible disc and clearances |
| 17-18 | Four-point contact bearing choice |
| 19-20 | Upper gimbal balance, ammo path, weak points |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
