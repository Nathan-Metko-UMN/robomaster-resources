# Four-Mecanum-Wheel Chassis: Motion Analysis and Best Wheel Layout (journal paper, 2009)

<!-- source: https://bbs.robomaster.com/article/234 -->
<!-- section: papers/control -->
<!-- about: 2009 journal paper that derives four-mecanum-wheel kinematics and shows which of six wheel layouts gives full omnidirectional motion. -->

A 2009 Journal of Mechanical Engineering paper by authors from Shanghai University and Qingdao University of Science and Technology, shared in a forum thread of three chassis control papers. It is general wheel theory, not tied to a robot or season, so rule changes do not affect it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/10/100531zr49sctiyrk4744i.attach/Mecanum%E5%9B%9B%E8%BD%AE%E5%85%A8%E6%96%B9%E4%BD%8D%E7%B3%BB%E7%BB%9F%E7%9A%84%E8%BF%90%E5%8A%A8%E6%80%A7%E8%83%BD%E5%88%86%E6%9E%90%E5%8F%8A%E7%BB%93%E6%9E%84%E5%BD%A2%E5%BC%8F%E4%BC%98%E9%80%89.pdf) · [Forum post](https://bbs.robomaster.com/article/234) · 7 pages

## Key points

- Main result: a four-mecanum chassis can only move in all three planar directions (x, y, rotation) if its inverse velocity Jacobian, the matrix from body velocity to wheel speeds, has rank 3. Rank 2 or less means a singular layout.
- Rank 3 is necessary but not sufficient. Wheel placement and how well the wheels can drive in each direction must also be checked.
- The model is general: each wheel has its own position, mounting angle, roller offset angle and radius. It assumes flat ground and no slip between roller and floor.
- Six rectangular layouts are compared, using identical wheels with roller angles of plus or minus 45 degrees. Only layouts 3a and 3b reach rank 3; the others cannot move omnidirectionally.
- Layout 3a has a trap: if the wheel centers form an exact square and the roller angles match, the resultant velocity at each wheel center points through the chassis center. The chassis then cannot spin in place and has only 2 degrees of freedom. The authors therefore choose 3b.
- Drive ability depends on direction. When the chassis moves along a wheel diagonal, only two wheels drive, so do not expect equal performance in every direction.
- Not every set of wheel speeds gives useful motion. If one wheel turns and three are stopped, the three are dragged in sliding friction.
- When reading the layout figure, note that the slashes show the rollers touching the ground. Seen from above, the rollers on top of the wheel slant the opposite way, an easy way to assemble a chassis wrongly.
- The paper is theory only: no new experiments, motor sizing, power data or control code. The file's text layer garbles many equations, so read the formulas from the page images.

## Where to look

| Pages | Topic |
|---|---|
| 1 | English abstract and background |
| 2 | Wheel coordinate frames and single-wheel velocity model |
| 3 | Four-wheel inverse kinematics, Jacobian rank conditions, layout assumptions |
| 3-4 | Comparison of six layouts, with parameter table and figure |
| 4 | Why layout 3b is best, and conclusions |
| 5 | End of an unrelated compressor paper, then remaining references |
| 6-7 | Database page: related and citing papers on mecanum wheels |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
