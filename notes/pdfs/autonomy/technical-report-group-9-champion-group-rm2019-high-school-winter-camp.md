# Technical Report, Group 9 (Champion Group), RM2019 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5937 -->
<!-- section: autonomy/decision -->
<!-- about: Champion group's short report from the RM2019 high school winter camp on an automatic block-collecting robot: route planning, A*, sensor fusion and a QR decoding robot. -->

Four-page report by Group 9, the champion group of the RM2019 high school winter camp. It covers a fully automatic block-collecting robot and a separate decoding robot that reads QR codes on blocks. The task was specific to that camp, not a RMUC or RMUL match, so mainly the methods carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/22/172321jvnxvxggggnggncx.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-9%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5937) · 4 pages · Group 9, RM2019 High School Winter Camp · 2019

## Key points

- The collecting robot splits work four ways: planning picks the target, localization fuses RFID with photoelectric sensors, navigation computes speeds, and vision finds and grabs blocks. Modules share data by message broadcast.
- Choosing the visiting order is treated as a traveling salesman problem. The exact solver is dynamic programming over visited-set bitmasks, with the time dimension compressed to keep complexity manageable.
- A second, non-optimal planner uses simulated annealing or a genetic algorithm on random orderings. The exploration route is precomputed and stored as a constant table; the pickup order is found by trying all permutations.
- Path planning is A* with state (x, y, heading) and time as the cost, taking revolving doors into account. Ties on time are broken by shorter path length so that decisions stay stable.
- The planner sends the robot only the first waypoint of each path, while the robot keeps broadcasting its position. Gyro and photoelectric line-following corrections hold it on course.
- The operator UI shows position, block colors and the planned path. It can drop to semi-manual mode, with keys for two-point planning, marking block colors, replanning and returning home.
- Vision combines QR code reading, color recognition and PnP distance estimation, then inverse kinematics sets the arm for an automatic grab.
- They kept the official infantry kit chassis although the RFID module did not fit whole: PID tuning was already done and it had room for sensors. A rotating double gripper was dropped over interference risk with the decoding robot.
- Blocks were light, soft and high-friction, so the decoding robot was designed to move them as little as possible. Several versions of a powered feeder (2006 motor, wide 3M timing belt) disappointed, so the arm places blocks into two locating fixtures.
- The decoder's first design turns the block on an acrylic table while a servo-moved camera reads four sides, then top and bottom through mirrors. The second uses two crank arms turning 270 and 180 degrees to scan five faces, then the sixth.
- Testing: a robot simulator and unit tests, with over 100 million path-planning cases claimed. Before the match they ran 30+ tests over 300+ grid cells in total and report no localization errors, navigation failures or wall hits.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Technical approach, required skills, overall plan |
| 1-2 | Module list: UI, planning, embedded, vision |
| 2 | Decision and path planning theory, DP recurrence, A* state |
| 3 | Collecting robot chassis and gripper choices; decoding robot design goals |
| 4 | Two decoding robot designs, testing and results |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
