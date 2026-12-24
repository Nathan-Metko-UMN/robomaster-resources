# Final presentation slides, Group 2, RoboMaster 2019 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5656 -->
<!-- section: autonomy/planning-control -->
<!-- about: Short 2019 high school camp slides; the useful part is a gravity-style path-finding method for collecting blocks on a grid. -->

20-page slide deck from Group 2 at the RoboMaster 2019 high school winter camp, covering a block-collecting robot and a decoding robot. The camp game is not RMUC or RMUL, so only the general ideas carry over. Most slides hold only headings in their text; the path-finding slide is the exception.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/170451w5z8uxk06k5uf0ux.attach/%E7%AD%94%E8%BE%A9PPT-2%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5656) · 20 pages · Group 2, RoboMaster 2019 high school winter camp · 2019

## Key points

- Path finding treats the field as a slope map: each block location pulls the robot with strength M/R^2, where R is the shortest distance from the robot (M is not defined). The robot moves according to the slope. The slides name gravity, gradient descent and Meanshift as source ideas.
- Uncertain locations get a lower weight: four unknown points count as one known point, and the probability is updated live. Once three ciphertexts are found, all remaining unknown points are deleted.
- Ties are broken by comparing the slope one cell further along each direction; if those also match, the robot picks a direction at random.
- Seeing an enemy block still helps: the robot ignores the block but adds a known point for its own side at the corresponding position. Its own blocks are picked up at once and their point removed. With two blocks on board it goes straight to the finish.
- The embedded part aims for supervised automation. It separates simple tasks (chassis travel) from complex ones (gripping blocks, avoiding robots) and lists manual and automatic modes. Positioning combines chassis odometry, line following, rotation angle and RFID.
- The mechanical part names block gripping efficiency at the docking device and decoding speed as the keys to winning. The slide text gives no dimensions, part names or test results.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Team roles |
| 3-8 | Mechanical: needs, chassis, gripper, decoding robot |
| 9-14 | Embedded: automation split, odometry, line following, RFID |
| 15-17 | Algorithm: problem and source ideas |
| 18 | Path-finding rules in full |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
