# LQR-CBF-RRT* safe motion planner tested on a RoboMaster robot

<!-- source: https://github.com/mingyucai/LQR_CBF_rrtStar -->
<!-- section: autonomy/planning-control -->
<!-- about: Known problems and fixes from the issue threads of mingyucai/LQR_CBF_rrtStar. -->

Python code for a 2023 paper joining RRT*, LQR steering and control barrier function safety checks, with an MPC tracker and a macOS app. Tested on a modified omni-wheel RoboMaster with a Raspberry Pi, ROS 2 and OptiTrack motion capture.

[Repository](https://github.com/mingyucai/LQR_CBF_rrtStar) · Python · license: not stated · last change 2026-12-16

## Known problems and fixes

- **Wrong collision check at line 110 of LQR_CBF_rrtStar_linear_acceleration.py** The code calls self.utils.is_collision(node_new, node_new), which tests a node against itself. The second argument should be g_node: is_collision(node_new, g_node). The owner acknowledged the error; check that your copy has the change. ([issue 11](https://github.com/mingyucai/LQR_CBF_rrtStar/issues/11))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
