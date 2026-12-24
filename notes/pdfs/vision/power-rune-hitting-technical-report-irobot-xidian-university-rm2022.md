# Power Rune Hitting Technical Report, IRobot (Xidian University), RM2022

<!-- source: https://bbs.robomaster.com/wiki/4577/9080 -->
<!-- section: vision/energy-rune -->
<!-- about: Xidian IRobot's 2022 power rune method: contour-based blade detection, phase fitting by correlation, DFT frequency estimate and interpolated sampling, with its weaknesses. -->

Short report by one author from Xidian University's IRobot team on detecting the 2022 power rune and predicting the large rune's motion. It relies on 2022 rune rules and visuals, so check the current manual before reusing timings, buffs or detection features.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202209/11/180243c4mqkw6hrohwhi1s.attach/IRobot%E8%83%BD%E9%87%8F%E6%9C%BA%E5%85%B3%E5%87%BB%E6%89%93%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4577/9080) · 4 pages · IRobot, Xidian University · 2022

## Key points

- 2022 task: the small rune turns at a constant 10 RPM, while the large rune's speed follows a sine with random amplitude and angular frequency. The team tested at 6.5 to 7.5 m, since the shooting distance barely changes.
- Detection uses OpenCV findContours with RETR_TREE, so inner and outer contours are linked as parent and child. Candidates are filtered by contour area, inner-to-outer area ratio and corner count.
- To tell the target blade from already activated ones, they count approxPolyDP corners. The target blade's uneven flowing light strip gives far more corners than the flatter activated blade, if epsilon is tuned well.
- Counting inner contours (an activated blade has three) is suggested as an extra check, but it was not formally added that season.
- Phase fit: remove the DC part of the measured angular speed, multiply it by a sine at evenly spaced trial phases from 0 to 2 pi, and sum. The phase with the largest sum wins; finer steps improve accuracy.
- Angular frequency comes from the strongest DFT component, searched only within the range the rules allow. Amplitude is a rough empirical estimate clamped to the rule limits.
- The idea came from Shenzhen University's RobotPilots, who used hardware camera triggering for fixed-rate samples. IRobot instead linearly interpolates timestamped speeds to a fixed interval (10 ms in the example), which also covers short frame drops.
- Final settings are 400 samples at 100 Hz, chosen on simulated data for run time and fit accuracy. Prediction time is a fixed constant, while drop compensation still comes from the trajectory model.
- Admitted weaknesses: poor amplitude and frequency fits, noisy speed samples and a 4 s wait to fill the buffer. The author suggests successive differences for speed and says match results showed this was not the best method.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Rune task background and contour setup |
| 2 | Blade classification features; overall prediction approach |
| 2-3 | Phase fitting theory |
| 3 | DFT frequency and amplitude estimate |
| 3-4 | Interpolation for fixed-rate sampling |
| 4 | Parameters and known weaknesses |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
