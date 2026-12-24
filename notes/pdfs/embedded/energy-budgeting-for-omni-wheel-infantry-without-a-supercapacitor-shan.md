# Energy budgeting for omni-wheel infantry without a supercapacitor (Shanhai Jijia, 2025)

<!-- source: https://bbs.robomaster.com/article/810719 -->
<!-- section: embedded/chassis-control -->
<!-- about: Short note on estimating remaining chassis energy and capping power by time left, for 2025 infantry robots without a supercapacitor. -->

A 3-page note from the Shanhai Jijia embedded control open-source release on rationing chassis energy in the 2025 season. It ran on two four-wheel infantry robots that had neither a supercapacitor nor wireless charging. It relies on the 2025 energy rules, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/9f47fc65848746f78235adb4edb9a8301757657319640/%E5%85%A8%E5%90%91%E6%AD%A5%E5%85%B5%E7%9A%84%E8%83%BD%E9%87%8F%E7%AD%96%E7%95%A5.pdf) · [Forum post](https://bbs.robomaster.com/article/810719) · 3 pages · Shanhai Jijia · 2025

## Key points

- Problem: the 2025 rules added a chassis energy budget. With no supercapacitor or wireless charging, these robots had only 20,000 J, so the goal was to delay the weakened state as long as possible.
- The referee system does not report remaining energy continuously. It only changes flag bits at certain remaining levels, so the robot has to estimate the value in software.
- The first estimate used the computed power from the chassis power control code. Over several minutes the error built up, and the estimate ended well below the real remaining energy.
- Fix: each time the referee system's energy flag changes, the estimate is corrected to match. The author found the result good enough to use.
- Power cap rule: allowed power equals estimated remaining energy divided by remaining match time. The author says the whole method (estimate plus cap) worked well in 7V7 testing but gives no figures in the text.
- Not built for lack of time: short power peaks when the outpost is destroyed, when the base is attacked, when the robot's own health is low, or when it is in the enemy half.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why energy matters, and the energy estimate with referee correction |
| 2 | Power cap from remaining energy and remaining time |
| 3 | Unfinished idea: short power peaks in key situations |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
