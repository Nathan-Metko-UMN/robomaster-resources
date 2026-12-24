# Preprocessing small-sample measurement data: journal paper on outlier removal

<!-- source: https://bbs.robomaster.com/article/1951 -->
<!-- section: embedded/state-estimation -->
<!-- about: Four-page paper on two ways to handle outliers in very small sensor data sets: weighted mean-square estimation and an entropy test. -->

Short academic paper from the Naval University of Engineering (Wuhan) on handling gross errors when only a few readings exist. It is not a RoboMaster document; it was attached to a shared post on a data point-filling algorithm. The file is dated 2016-01-06.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/06/112935mv84wf71gazn0kr7.attach/%E5%B0%8F%E6%A0%B7%E6%9C%AC%E9%87%87%E6%A0%B7%E6%95%B0%E6%8D%AE%E7%9A%84%E9%A2%84%E5%A4%84%E7%90%86.pdf) · [Forum post](https://bbs.robomaster.com/article/1951) · 4 pages

## Key points

- Problem: usual statistical outlier tests need many samples. With few readings, a bad value can slip through and bias the estimate or trigger a wrong action.
- Method 1, linear mean-square estimation: keep every reading but give each a weight that minimizes the mean-square error. Outliers are softened, not deleted, which suits data that is hard to collect again.
- How to run method 1: drop the largest and smallest readings, average the rest as a stand-in for the unknown true value, build the correlation terms from it, then solve for the weights. The estimate is the weighted sum of all readings.
- Method 2, entropy test: sort the readings, estimate probabilities from rank because frequency counts are unreliable with few samples, and compute the entropy. This sets an uncertainty limit; a reading outside it is flagged as a gross error.
- Test case: repeated digital voltmeter readings of a high-precision regulated supply. The entropy test flagged the first reading, while the Wright (3-sigma) and Grubbs tests flagged neither the smallest nor the largest reading.
- The authors report that both methods landed closer to the true value than the statistical tests. The paper works through only this one example in detail, so check it on your own sensor data first.
- The text layer of this scan has lost most equations and numbers. Read the formulas from the page images; machine translation of the extracted text will not recover them.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Problem statement and start of the linear mean-square method |
| 2 | Weight derivation, calculation steps, start of the entropy method |
| 3 | Rank-based entropy test, voltmeter example, comparison with the Wright (3-sigma) and Grubbs tests |
| 4 | Conclusion and references (lower part); the top is the end of an unrelated Kalman filter paper |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
