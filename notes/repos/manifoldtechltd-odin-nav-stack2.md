# Odin Navigation Stack 2 (ONS2) for the Odin1 spatial sensor

<!-- source: https://github.com/ManifoldTechLtd/Odin-Nav-Stack2 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Known problems and fixes from the issue threads of ManifoldTechLtd/Odin-Nav-Stack2. -->

Vendor patrol stack for ground robots with the Odin1 sensor: A* planning, NeuPAN local avoidance, web console. ROS 1 Noetic and ROS 2 Jazzy. SLAM runs closed-source inside Odin1. Its Isaac Sim simulator has a RoboMaster arena.

[Repository](https://github.com/ManifoldTechLtd/Odin-Nav-Stack2) · Python · license: GPL-3.0 · last change 2026-12-17

## Known problems and fixes

- **Planner returns GOAL_RELOCATED and ends 3.5 m from the goal; how to find the cause and limit it?** Check the goal in /map (mapping leftovers, erase in the .pgm), /sliding_map (live obstacle) and /inflated_map (inflation). Lower goal_relocate_max_radius_m from 3.5 to 0.8-1.0 to get GOAL_OCCUPIED beyond it, or set goal_relocate_enable: false. ([issue 3](https://github.com/ManifoldTechLtd/Odin-Nav-Stack2/issues/3))
- **Near returns in /scan on a quadruped: is it the robot body, the mount, the ground or an obstacle?** /scan has no body filter; judge by /scan_360 and /sliding_map. Check the base_link to odin1_base_link TF, raise min_height for ground hits, enable cloud_filter for stray points. In robot.yaml set geometry.footprint (around base_link, covering the mount) and footprint_clear_enable. ([issue 3](https://github.com/ManifoldTechLtd/Odin-Nav-Stack2/issues/3))
- **Is there a recommended global/local planner for 3D navigation with stairs and slopes?** Not in the repository at the time of the reply. The authors say the current NeuPAN planner suits 2D and is less suitable for 3D. They have an internal multi-floor planner in testing and plan to add 3D global and local planners to ons2. ([issue 2](https://github.com/ManifoldTechLtd/Odin-Nav-Stack2/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
