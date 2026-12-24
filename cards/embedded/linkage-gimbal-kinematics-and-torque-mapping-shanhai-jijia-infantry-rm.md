# Linkage gimbal kinematics and torque mapping, Shanhai Jijia infantry, RM2025

<!-- source: https://bbs.robomaster.com/article/810719 -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Short derivation of angle and torque mapping for a non-parallelogram pitch linkage, with a warning about backlash from geared motors. -->

A 3-page derivation from a personal open-source release of the Shanhai Jijia team's embedded control code (RM2024-2025). It covers the linkage-driven pitch axis on their infantry with a half-swerve, half-omni chassis, and why that gimbal performed poorly.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ef25db34a6ae4acdaba5bcdba6ab60571757657372453/%E8%BF%9E%E6%9D%86%E4%BA%91%E5%8F%B0%E7%9A%84%E5%8A%A8%E5%8A%9B%E5%AD%A6%E5%8F%98%E6%8D%A2.pdf) · [Forum post](https://bbs.robomaster.com/article/810719) · 3 pages · Shanhai Jijia · 2025

## Key points

- The first pitch linkage was not a parallelogram, so motor angle and torque do not map simply to pitch angle and torque. The note derives both conversions.
- Angle mapping: linkage geometry plus the law of cosines gives a forward formula from motor angle to gimbal pitch.
- Torque mapping: the principle of virtual work is used, borrowing the VMC (virtual model control) derivation for the five-bar linkage in the author's balancing infantry material.
- The gimbal still worked badly. The author blames backlash from the motor's high reduction ratio, plus play in the mechanical assembly, and found no fix for the gearbox backlash.
- The linkage amplified the gear backlash and demanded high precision. In a SolidWorks check of the first version, pitch could differ by several degrees at the same motor angle.
- Switching to a parallelogram linkage only reduced the problem. Screws kept loosening and adding play, and gimbal response still missed auto-aim needs when the robot played in the 7V7 matches.
- The author's main advice: do not use a geared motor to drive a gimbal through a linkage.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why the linkage gimbal underperformed; start of angle mapping |
| 2 | Law of cosines step, forward angle formula, start of torque mapping |
| 3 | Virtual work result and final torque formula |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
