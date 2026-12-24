# Kinematics Analysis of a Mecanum Four-Wheel Mobile System (Hangzhou Normal University)

<!-- source: https://bbs.robomaster.com/article/137 -->
<!-- section: papers/control -->
<!-- about: Short paper deriving forward and inverse kinematics equations for a four-wheel mecanum chassis with 45-degree rollers. -->

A 5-page academic paper from the College of Science at Hangzhou Normal University that derives forward and inverse kinematics for a four-wheel mecanum chassis. It is general robotics theory, not a RoboMaster team document, and does not depend on any season's rules. File dated March 2015.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/02/181648a3rh2yq0i86yk088.attach/Mecanum%E5%9B%9B%E8%BD%AE%E7%AE%80%E5%8C%96%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/137) · 5 pages · Hangzhou Normal University (academic paper, not a RoboMaster team)

## Key points

- Main result: closed-form equations in both directions. Eq. 10 turns four wheel speeds into chassis vx, vy and yaw rate (odometry). Eq. 11 turns a chassis velocity command into four wheel speeds (motor setpoints).
- Setup: rectangular four-wheel layout with 45-degree rollers. Axle spacing and track width are written as 2*lx and 2*ly, so lx and ly are half-distances from the chassis center. Do not plug in full distances.
- Yaw enters each wheel equation through the sum (lx + ly). In the forward solution, the combined wheel speeds are divided by 4(lx + ly) to get yaw rate.
- Check the radius before coding. The paper defines hub radius r and roller radius r_r, and Eqs. 10-11 appear to scale by r_r only. Common mecanum formulas use the overall wheel radius instead, so confirm the symbol in the PDF and test against a measured drive distance.
- The method first builds a general model for one wheel at any position, mounting angle and roller angle, then combines four wheels. The general form (Eqs. 1-7) is the starting point for a non-standard layout.
- Stated limit: the author says Eqs. 10 and 11 do not apply if the roller angle is not 45 degrees. That case needs its own analysis of singular configurations first, then a new solution.
- Pure derivation: no test data, code, wheel slip, dynamics or power treatment. Take the plus and minus signs, wheel numbering and positive directions from Fig. 3 and Eqs. 8-11 in the PDF, because text extraction loses them.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract, background on mecanum wheel types |
| 2-3 | Single-wheel model and general forward/inverse relations (Figs. 1-2, Eqs. 1-7) |
| 3-4 | Four-wheel layout, symbols and sign conventions (Fig. 3) |
| 4 | Matrix form and forward kinematics (Eqs. 8-10) |
| 5 | Inverse kinematics (Eq. 11), 45-degree limit, references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
