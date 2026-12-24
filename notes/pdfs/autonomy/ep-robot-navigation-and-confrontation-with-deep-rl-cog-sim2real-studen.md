# EP Robot Navigation and Confrontation with Deep RL: COG Sim2Real Student Report (June 2022)

<!-- source: https://github.com/Jincate/COG -->
<!-- section: autonomy/learning -->
<!-- about: Student report on training a simulated EP robot to find five targets and duel a defender with DQN and DPG, with fixes for getting stuck and 20-run scores. -->

A June 2022 report by three students (Institute of Automation; Shenzhen Institute of Advanced Technology) for the 2022 COG RoboMaster Sim2Real task. A simulated EP robot must find five targets, then duel a defender. All results are from simulation, and the task has its own rules, not RMUC or RMUL.

[Chinese PDF](https://raw.githubusercontent.com/Jincate/COG/main/EP%20robot%20navigation%20and%20Confrontation%20based%20on%20deep%20reinforcement%20Learning.pdf) · [Repo](https://github.com/Jincate/COG) · 23 pages · 2022

## Key points

- Task: an arena of about 8 x 4.5 m, 3 minutes, five target blocks activated in order. A target counts when the robot is within 1 m, has a clear line to it and faces it within 30 degrees. Then the defender wakes up: 800 HP each, 100 HP per hit, 1 shot per second, 24 shots.
- Score = 60 per target + 0.5 x (damage dealt + own HP left) - seconds used - 20 per second of continuous collision. Long wall contact can therefore wipe out everything else.
- The authors chose learning over A* because simulated sensor noise kept the robot from following a planned path correctly. They began with DQN on four move directions, then used deterministic policy gradient (DPG, actor-critic) for continuous motion.
- The first DPG version failed: 0.5 targets found on average over 20 runs. The robot spent most of its training stuck against walls, so samples that reached a target were very rare.
- Training fix: end the episode at each target or collision instead of after all five targets. This cuts out useless stuck samples. The state also gained 7 evenly sampled lidar distances, for 9 features in total.
- Distance fix: straight-line distance misleads the robot when a wall is in the way. They logged collision positions, clustered them with DBSCAN, fitted a Gaussian mixture as a wall height map, and used the path length over that surface as the distance in the reward.
- Stuck recovery: if the variance of the last N positions falls below a threshold, drive toward the longest lidar reading for a few steps, then toward the open direction that best lines up with the target. The threshold and step counts are not given.
- Recovery made a large difference over 20 runs: the improved DPG found 4 targets and scored 175.56 on average without it, and found all 5 and scored 363.16 with it.
- Duel: the navigation policy is reused with the target distance adjusted for a safety radius (formula 3.1). A separate DQN decides when to fire from three inputs: enemy distance, heading error and the 0-degree lidar reading. Its reward is the duel score, with a penalty for spent ammo.
- Defense movement is a hand-written rule, not learned: circle the enemy at constant distance while turning to keep facing it, repeating each move for N steps to widen the dodge. The DQN still decides when to fire.
- Full task over 20 runs: average score 384.09, best 714.7, worst -98.28. The average is only about 21 points above the separate navigation test, and results vary a lot. The report does not break out how much of the score came from the duel.
- Limits: the state assumes known positions for both robots, plus HP and ammo. No real-robot test is reported, learning rates and some thresholds are missing, and a few formulas contain apparent typos (2.11 and 3.2), so check them before reuse.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Task, activation conditions, scoring and known information |
| 9-12 | DQN navigation: state, actions, reward, network sizes |
| 12-14 | DPG method, reward and first trajectories |
| 15-16 | Why it failed; new state, reward and episode design |
| 16-18 | Wall map from collision points and corrected distance |
| 18-19 | Stuck detection and recovery steps |
| 20 | Navigation results before and after the changes |
| 21-22 | Duel: approach, firing policy and circling defense |
| 22-23 | Full-task scores for 20 runs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
