# Group 11 defense slides, RoboMaster 2018 high school winter camp (champion group)

<!-- source: https://bbs.robomaster.com/article/5960 -->
<!-- section: events/rmyc -->
<!-- about: Champion group slides from the 2018 high school winter camp: basic robot build, sliding-block puzzle solver, greedy route planning and a drone timing fix. -->

Defense slides from Group 11, the champion group of the RoboMaster 2018 high school winter camp. They cover an infantry-style robot, two puzzle challenge tasks and a drone task. This is old, beginner-level camp work with camp-specific tasks, not a competition robot under current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/151433gzir5or9ixtqq9px.attach/%E7%AD%94%E8%BE%A9PPT-11%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5960) · 39 pages · Group 11, RoboMaster 2018 high school winter camp · 2018

## Key points

- The most useful part is the sliding-block puzzle (Huarong Dao) solver: a 6x6 grid with 12 blocks, each stored by orientation, row, column and length, with one target block to slide out.
- Each map row is packed from hexadecimal digits into one integer, so a whole board becomes six numbers. The packed map is used to check for repeated boards.
- Each search state keeps the packed map, block coordinates, parent index, the move made and the step count. The answer is traced back through parents, reversed, and repeated moves of one block are merged.
- Admitted bug: new maps were compared only with the parent map and earlier ones, so duplicates flooded the queue. At about 16 steps it had generated 600,000 maps, and there was no answer after tens of minutes.
- They found the bug by exporting the first 10,000 maps and checking them for repeats with a separate program. Comparing each new map with every earlier map in the queue gave an answer almost instantly.
- The matching-game task (Lianliankan) used a greedy route. Each step picks the item with the smallest travel to its start point plus its own start-to-end distance. This is run from every start point and the shortest total wins. Greedy search does not guarantee the best route.
- Feed rate was measured by filming the feeder wheel and timing one slot in slow motion. The result was close to 5 projectiles per second.
- For the sliding-block task they reused the chassis they already had, which could move in two dimensions, and lowered its speed until positioning was accurate enough.
- Drone lesson: a fly-right command sent during takeoff was ignored. Waiting 3 seconds before sending it fixed the problem.
- Team problems they admit: inefficient cooperation, poor task assignment that left resources idle, and scattered tools that cost a lot of search time.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Group roles |
| 5-11 | First-stage mechanical design: chassis, gimbal, shooter, gripper |
| 13-17 | Wiring, code reading, feed rate test, key mapping |
| 19-21 | Challenge tasks: puzzle arm and matching-game gripper |
| 22-24 | Chassis speed tuning and servo operation |
| 25-29 | Sliding-block solver: model, state packing, search, output |
| 30 | Duplicate-check bug and fix |
| 31-34 | Matching-game greedy route planning |
| 35-36 | Drone takeoff command timing |
| 37 | Problems the group admits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
