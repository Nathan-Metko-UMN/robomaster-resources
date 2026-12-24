# Electronic Compass Heading Formulas: Magnetometer Offset and Tilt Compensation (posted 2016)

<!-- source: https://bbs.robomaster.com/article/1948 -->
<!-- section: embedded/state-estimation -->
<!-- about: Short how-to for computing compass heading from a 3-axis magnetometer, with hard-iron offset calibration and tilt compensation formulas. -->

A 3-page how-to on turning raw 3-axis magnetometer readings into a compass heading. It carries the watermark of an electronics company, Shanghai Bingyin (pinyin), and was shared on a forum in January 2016. It is general sensor math, not tied to a robot or season.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/05/221123ny99v79elz0ov0xn.attach/%E7%94%B5%E5%AD%90%E7%BD%97%E7%9B%98%E7%9A%84%E6%96%B9%E4%BD%8D%E8%A7%92%E8%AE%A1%E7%AE%97%E5%85%AC%E5%BC%8F.pdf) · [Forum post](https://bbs.robomaster.com/article/1948) · 3 pages · not stated

## Key points

- Raw magnetometer values cannot be used directly: magnetic material on the board shifts the center of the measured circle away from the origin (hard-iron offset), and this must be removed first.
- Calibration: turn the sensor level at a steady rate to log X and Y, then tip it 90 degrees so Z is horizontal and turn it again to log Z.
- Each axis offset is (max + min) / 2. Subtract it from the raw reading. For a sensor that stays level, heading is then arctan(YH/XH).
- When the sensor is tilted, use an accelerometer to get roll θ and pitch φ, then Xh = X*cos(φ) + Y*sin(θ)*sin(φ) - Z*cos(θ)*sin(φ) and Yh = Y*cos(θ) + Z*sin(θ).
- Page 3 lists heading by quadrant, including the Xh = 0 cases (90 or 270 degrees). Our note: this matches atan2(-Yh, Xh) wrapped to 0-360, so its sign is opposite to the simple level formula on page 2. Check your axis directions.
- Limits we noticed: only offsets are corrected, with no scaling between axes (soft-iron correction), and there is no code, sensor model, test data or accuracy figure.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why raw readings need hard-iron offset removal |
| 2 | Calibration rotation steps, offset formulas, level heading |
| 3 | Tilt compensation with roll and pitch, heading by quadrant |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
