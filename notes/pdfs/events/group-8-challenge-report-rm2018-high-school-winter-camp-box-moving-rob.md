# Group 8 challenge report, RM2018 high school winter camp: box-moving robot built in a day

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: High school winter camp report on a one-day box-moving robot: gripper sizing, search algorithm, and why the lift was scrapped before the match. -->

Report by student Group 8 at the RoboMaster 2018 high school winter camp on a manually driven robot that moves boxes to matching spots, built in one day. The task is camp-specific and not part of RMUC or RMUL, so its value is in the design lessons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155747q19dv1fx1mpzfirb.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%28%E6%8C%91%E6%88%98%E8%B5%9B%29-8%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 7 pages · Group 8, RM2018 high school winter camp · 2018

## Key points

- The group chose the tile-matching task over the sliding-block puzzle because it could reuse earlier structure and cut mechanical work. The operator had only a first-person view, which shaped both the mechanism and the algorithm.
- A waterwheel-like ring of extending grippers that would collect every box at once was dropped early, after estimates of its height, volume and difficulty.
- The gripper pushed outward inside the holes in each box, saving space around the robot. The report estimates 53.3 N per side from a 25 kg*cm servo on a 5 cm link at about 45 degrees.
- Sizing came from the 20 cm boxes: at least 38 cm of slide travel to lift one box over another, 30 cm inner frame width to clear the 28.3 cm diagonal, and 50 cm frame height.
- The frame was 2020 aluminum extrusion with carbon fiber plate joints to the mecanum wheels. The group says the structure would be unstable without the carbon plates.
- The stepper motor's flange slipped on its shaft and stopped the arm. Tighter set screws and welding were tried; winding the cord directly on the shaft and changing the control method fixed it.
- Path planning combined a 6-step depth-first search with a greedy pick of the cheapest option, giving a result within 1 minute of input. A* with an artificial potential field was explored but not used in the match.
- Hours before the match they removed the whole upper half and used the chassis and frame to push boxes. They judged lifting too slow for manual driving in first-person view.
- Lessons admitted: the mechanical side overestimated what the programmers could finish in a one-day build, and scoring matters more than keeping a design you like. They would next build a smaller, more agile robot.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task choice, build-day schedule, rejected first concept |
| 2-3 | Final concept, time budget, arm travel, grip force and frame size |
| 3-4 | Gripper test, frame materials, three gripper versions, lift and wiring |
| 4-6 | Search algorithm choice, potential field idea and results |
| 6 | Stepper shaft slip and its fix |
| 6-7 | Lessons learned and what they would build next |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
