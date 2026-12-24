# Sentry path planner design notes (ALPlanner), NJUST Alliance, 2024 season

<!-- source: https://bbs.robomaster.com/article/716360 -->
<!-- section: autonomy/planning-control -->
<!-- about: Design notes for NJUST Alliance's 2024 sentry planner: Hybrid A*, ESDF maps, B-spline trajectory optimization and time reallocation, with formulas and MATLAB code. -->

Internal teaching document (v0.10, 15 Sept 2024) by a navigation developer of NJUST's Alliance team, explaining the 2024 sentry planner from map to trajectory. It was released in June 2025. The pipeline includes changes made after the national finals, so it differs in places from the code that competed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7f528cd557e0486784a1cc88e8a61b111749337921032/ALPlanner.pdf) · [Forum post](https://bbs.robomaster.com/article/716360) · 47 pages · Alliance, Nanjing University of Science and Technology (NJUST) · 2024

## Key points

- Pipeline: Hybrid A* on an inflated grid map, downsampling of the path, a B-spline fit by quadratic programming, time reallocation, control point optimization, then MPC tracking. Tracking runs in a faster loop than planning, and localization is a separate system.
- Hybrid A* is cut down for an omnidirectional chassis: state is only x and y, and input is a fixed-length step in k directions over 360 degrees. Step length should be 1/3 to 1/10 of the map inflation distance. Heading, speed and smoothness are left to the optimizer.
- The heuristic is plain Euclidean distance. The obstacle-aware heuristic from the original paper was rejected because it adds a search at every sample and, in the author's view, only pays off on maps with dead ends.
- One-way steps are handled by a hand-drawn semantic layer that stores a direction vector per cell. A move is allowed only within 90 degrees of that vector, checked with a dot product. Draw these zones thick, since only the two ends of each move are checked.
- Obstacle distance comes from the author's own breadth-first ESDF method, which spreads each cell's nearest obstacle outward up to a maximum distance. The static map is precomputed and only the local part is updated. The author reports small errors but gives no measurements.
- Inflation is the hard constraint: it keeps the searched path points clear of obstacles, but the fitted curve between them can still collide. The ESDF is a soft constraint, used only for downsampling and for pushing control points away from obstacles.
- Downsampling keeps more points near obstacles and fewer in open space. Too few points near walls lets the curve cut through them, and very uneven spacing gives ugly curves.
- The 4th-order B-spline is fitted by minimizing squared acceleration while each node stays in a box around its path point. The problem has about 100-200 variables and twice as many constraints, solved with the Goldfarb-Idnani method.
- Time reallocation repeatedly stretches the worst segment, by about 1% per pass, until limits are met. The MATLAB listing uses 6 for speed and 12 for acceleration, with no units given. The retimed curve needs the non-uniform B-spline matrix, or speed jumps at the nodes.
- Control points are pushed off obstacles first and then smoothed with spring-like forces, repeated several times. A nonlinear solver was dropped as slow with little gain. If a segment still collides, one of the original search points is inserted there.
- Stated limits: navigation had two people and this work was done by one. Some parts were chosen for speed of implementation, and good results are claimed only off the competition field. The MPC chapter is just a link to a blog post and a simulator repository.

## Where to look

| Pages | Topic |
|---|---|
| 6-9 | Sentry and navigation architecture, goals, pipeline, conventions |
| 10-15 | Standard A* and implementation advice |
| 16-19 | Kinodynamic A* and Hybrid A* |
| 19-20 | Simplified planner used for the omnidirectional chassis |
| 21-23 | Map conventions and local-to-global index transform |
| 23-25 | ESDF generation, semantic map, inflation |
| 25-26 | Static map file format |
| 27-29 | Downsampling formulas and examples |
| 30-36 | B-spline basics and matrix form |
| 36-39 | Evaluating uniform and non-uniform B-splines |
| 39-41 | Quadratic program for control points |
| 41-44 | Time reallocation with MATLAB code |
| 44-45 | Control point optimization and collision repair |
| 46 | MPC blog and simulator links |
| 47 | B-spline matrices, orders 1 to 4 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
