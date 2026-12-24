# Wuyi University IMCA: 17 mm feeder wheel design notes, RM2025

<!-- source: https://bbs.robomaster.com/article/760839 -->
<!-- section: mechanical/feeder -->
<!-- about: How team IMCA raised its 17 mm feeder wheel from 19 Hz to 27-30 Hz, with jam rates, failed separator designs and agitator cone rules. -->

Design log by a mechanical member of team IMCA (Wuyi University) on raising a tangential 17 mm feeder wheel from 19 Hz to 27-30 Hz. Covers work from the 2023 season to after the 2025 regionals, including the versions that failed.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6479836130b44409bef270e459b4d5e21753110362657/%E5%B0%8F%E5%BC%B9%E4%B8%B8%E6%8B%A8%E7%9B%98%E8%AE%BE%E8%AE%A1%E5%88%86%E4%BA%AB.docx) · [Forum post](https://bbs.robomaster.com/article/760839) · IMCA, Wuyi University · 2025

## Key points

- Goal: the 2023 feeder rarely jammed but peaked at 19 Hz. The team aimed above 25 Hz because most rivals ran about 25 Hz and it took the armor plate detection rate as 22 Hz. The base was Shanghai Jiao Tong University's 2023 balancing infantry feeder, chosen for few parts and a simple 2 mm layer separator.
- Main failure: at higher wheel speed, projectiles do not drop in time and wedge between the feeder teeth and the plate that separates the layers. The worst case is a ball sitting at an in-between height, neither in the bottom layer nor the second.
- Rejected separator 1: two bearing-and-bolt sets at slightly different heights. Too small a height gap gave too little torque to push the ball down; too large a gap disturbed the second layer.
- Rejected separator 2: a soft TPU plate that lifts and then steers the ball up or down. At high speed the ball reached the exit guide before it was sorted, and jammed.
- Composite separator: shaped TPU sorts the ball twice, a bearing set sorts it a third time, then a hard plate follows. It held about 22 Hz with roughly 5 jams per 10,000. Later tests above 27 Hz showed only a slight jam-rate gain over a plain fiberglass separator.
- Biggest gain: the agitator cone above the teeth, which spins up loose balls so they drop into the pockets. A smooth cone lets balls just roll; a grooved one adds grip. Result: steady 27 Hz at about 1 jam per 100,000, and a 30 Hz peak at about 2 per 10,000.
- Cone sizing rule: when a ball touches both the cone and a guide post, its center should sit below the top of the post, so the post can hold it against centrifugal force. The author also advises against a whole number of ball layers; some spare height helps balls enter from the magazine.
- Wear: printed housings got rougher with use and dragged on the teeth, and printed guide posts snapped at high rate with a nearly empty magazine. The 2025 regional version used a low-cost machined aluminum part with printed parts, bolts and copper sleeves, plus PTFE tape on the housing wall.
- After the 2025 regionals, cutting the upper layers from 8 teeth to 4 and 2 lowered the rate ceiling and caused more empty shots. Using fewer tooth layers and giving the space to the agitator worked best: about 30 Hz with an occasional jam.
- Upgrading the old bearing-type feeder reached 22 Hz without jams but with empty shots, because its separator bounces second-layer balls. Adding a bearing between layers two and three to calm them made it lock up.
- Detail tips: round the separator's right-angle corners, and do not put a 6 degree angle on its front edge, since that steers balls toward the wheel axis and jams. A printed one-piece motor mount can deform at the screw holes after repeated jams; use a harder material or CNC.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
