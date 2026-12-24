# Jiangsu RMUL 2021 roundtable no. 4: vision and algorithm Q&A excerpts (Dec 2020)

<!-- source: https://bbs.robomaster.com/wiki/697214/7834 -->
<!-- section: vision/tutorials -->
<!-- about: Short 2020 Q&A among Jiangsu teams on number recognition, Kalman prediction, radar station cameras and autonomous infantry mapping. -->

Three-page Q&A record from an online exchange among Jiangsu-area University League teams, dated 2020-12-23, on code frameworks and algorithms for the 2021 season. The answering team is not named. Answers are short opinions without test data, so treat them as starting points.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202012/23/190120jddlwwo65x7jo5bq.attach/RMUL2021%E6%B1%9F%E8%8B%8F%E5%9C%86%E6%A1%8C%E4%BC%9A%E8%AE%AE%E7%AC%AC%E5%9B%9B%E6%9C%9F%E9%97%AE%E7%AD%94%E6%91%98%E5%BD%95.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7834) · 3 pages · 2021

## Key points

- Armor number recognition: the speakers compare SVM with a small neural network. The network keeps up on an Intel i5 CPU because the model is simple.
- SVM may run even faster than the network, but they found it less robust: it is sensitive to lighting and needs better training data.
- Target prediction uses a Kalman filter with a linear motion model. They argue that at a high enough frame rate the error buildup is negligible, since each armor plate is visible only briefly and counts as a new prediction. A questioner challenged this for spinning robots.
- If the gimbal responds too slowly, fix the gimbal. They advise against compensating in vision code because that lowers the frame rate.
- Power rune: the hard parts they list are predicting blade position, fast gimbal response and solving the trajectory at low muzzle speed. Air drag was estimated from repeated trials plus physics calculations.
- Radar station: two cameras, the same model as on the robots, are combined to cover the field because a wide-angle lens distorts too much. They expect some perspective-transform error from field height differences but give no figure.
- Radar computing: they recommend a desktop-class PC with a strong graphics card. Their radar dataset is an improved version of the official open-source one; the digit dataset is their own.
- Autonomous infantry: build the static map during the warm-up matches, then plan paths with your own dynamic algorithm. For multi-line LiDAR mapping, use a powerful industrial PC or two onboard computers.
- Hardware named: Intel NUC for computing and MindVision cameras. For detection they prefer self-designed OpenCV methods over YOLOv5. For range, they suggest stereo cameras as the alternative to PnP.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Talk outline, warm-up mapping, SVM vs neural network, prediction model, datasets |
| 2 | Air drag, Kalman tuning, ranging, gimbal response, mapping compute, cameras, OpenCV vs YOLOv5 |
| 3 | Kalman error buildup, radar station computer |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
