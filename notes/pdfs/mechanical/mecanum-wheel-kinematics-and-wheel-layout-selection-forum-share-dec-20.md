# Mecanum wheel kinematics and wheel layout selection (forum share, Dec 2017)

<!-- source: https://bbs.robomaster.com/article/3918 -->
<!-- section: mechanical/chassis -->
<!-- about: Short theory note on mecanum chassis kinematics that compares six wheel layouts and explains which one drives best. -->

A 9-page theory note on four-wheel mecanum chassis kinematics, from a forum post dated 2017-12-30. Author and team are not stated. It is general theory, not tied to any season's rules. The post title mentions suspension force analysis, but the PDF text covers only kinematics and wheel layout.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201712/19/143305w5g98zi0e0tsfk38.attach/%E9%BA%A6%E5%85%8B%E7%BA%B3%E5%A7%86%E8%BD%AE%E7%9A%84%E8%BF%90%E5%8A%A8%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/3918) · 9 pages

## Key points

- The model is general: each wheel gets its own position and angle relative to the chassis center, and the result is an inverse-kinematics Jacobian R that maps chassis velocity to the four wheel speeds.
- First check for any layout: R must have rank 3 (full column rank). Below that the chassis has a singular configuration and loses at least one of its three planar motions.
- Six typical wheel layouts are compared by rank. Only (a), (b) and (d) reach rank 3. The three that fail all have the rollers on every wheel slanted the same way.
- Rank 3 is not enough. Layout (a), with wheels in a square and 45 degree rollers, cannot rotate in place because the wheel velocity directions all pass through the chassis center.
- Layout (d) can move in all directions but drives poorly: moving along x or y uses only two wheels, while the other two stay at zero speed and drag on the ground.
- Layout (b) is the recommended one: all four wheels drive during x motion, y motion and rotation about the center.
- Practical build rules: use the same roller angle on all wheels, mount them in mirrored pairs to get the plus and minus angles, and place them symmetrically about the chassis center to even out wheel load.
- If some direction must be under-driven, make it a direction the robot rarely needs.
- Watch the drawings: the roller slant touching the ground is opposite to the slant seen on top of the wheel. The layout figures show the ground contact side. The text cites the layout figure under different numbers (3-10, 3-11, 3-12), so go by the letters (a) to (f).

## Where to look

| Pages | Topic |
|---|---|
| 1 | How a mecanum wheel works |
| 1-5 | Kinematic model and inverse Jacobian |
| 6 | Rank condition and drive-quality rules |
| 6-7 | Six wheel layouts compared by rank |
| 7-8 | Why layout (b) beats (a) and (d) |
| 9 | Conclusion |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
