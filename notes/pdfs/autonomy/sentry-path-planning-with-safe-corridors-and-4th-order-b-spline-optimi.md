# Sentry path planning with safe corridors and 4th-order B-spline optimization (RM2025)

<!-- source: https://bbs.robomaster.com/article/716494 -->
<!-- section: autonomy/planning-control -->
<!-- about: How a 2025 sentry planner combines A*, safe corridors and 4th-order B-spline optimization, with C# excerpts and tuning advice. -->

Short technical write-up by a sentry developer (team not stated) on the 2025 planner: A* front end, safe corridor of rotated boxes, then a B-spline optimizer. It builds on FastPlanner and EgoPlanner ideas and includes C# code excerpts.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7c307dfbdc314898be50da04d1c033081749804475584/Navigation-Alray.pdf) · [Forum post](https://bbs.robomaster.com/article/716494) · 13 pages · 2025

## Key points

- Results are mixed by the author's own account: the sentry was very stable at the University League with parameters below their limits, but did poorly at the regional, blamed on decision errors and the author's own overreach, not the planner. Very high performance is claimed only in simulation.
- Planning runs in (x, y) because the chassis is omnidirectional. Teams with a rectangular robot that must control heading should add yaw to both front end and back end, or plan in the plane and let the trajectory tracker handle heading.
- A plain occupancy grid is considered enough. Semantic maps and distance fields are treated as optional extras.
- The A* code separates the planner from the node generator through interfaces, so algorithms can be swapped. The closed list is a static array indexed by map cell, giving O(1) lookup, and the search has a time limit check.
- A* run time falls roughly as 1/x with step length, but too long a step can fail to find any path.
- Corridor building: each pair of path points seeds a box aligned with that segment. Its four sides grow in steps of 0.3 until blocked or at the size limit (default 2); units are not stated, probably meters. Points are tested by rotating them into the box frame.
- Endpoints are constrained in position and speed. Middle control points are kept where two corridors overlap, with an optional extra point inside each corridor. The author does not force the whole control-point hull inside, since that gives ugly paths, and replans when a collision appears.
- Optimizer time grows as about 0.028 n^1.89 with node count n (time unit not given in the text). Tighter constraints are safer but gave worse, slower trajectories.
- The cost is minimum jerk, with an optional acceleration penalty to save energy. The cost matrix is only positive semidefinite, so add a tiny value to the diagonal of its last 4x4 block if the solver needs positive definite.
- When speed or acceleration exceeds limits, stretch that time segment only slightly per pass, for example by at most 1.01x. B-spline segments are strongly coupled in time, and larger changes make the motion jerky.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Background, configuration space and map choice |
| 3-4 | A* cost balance between G and H |
| 4-6 | A* interfaces, C# search code, closed-list speedup |
| 7-9 | Safe corridor: box types and generation code |
| 9-10 | B-spline properties and matrix form |
| 10-11 | Endpoint and corridor constraints |
| 11-12 | Optimizer timing; loose versus strict constraints |
| 12 | Jerk and energy cost function |
| 13 | Time reallocation |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
