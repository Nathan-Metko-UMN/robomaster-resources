# Quadcopter altitude control with PPO reinforcement learning, Taitung University student project

<!-- source: https://github.com/Ben0126/IoT_Robot -->
<!-- section: autonomy/learning -->
<!-- about: Student report comparing PPO reinforcement learning, PID and fuzzy logic for quadcopter altitude control in Simulink, with PPO settings and test results. -->

Undergraduate project report from National Taitung University, Taiwan (signed June 2023, file dated 2024-07). It compares a PPO reinforcement learning altitude controller with PID and fuzzy logic on a simulated Parrot Mambo mini drone. It is not a RoboMaster document, and all reported results are from simulation.

[Chinese PDF](https://raw.githubusercontent.com/Ben0126/IoT_Robot/main/%E5%B0%88%E9%A1%8C%E6%88%90%E6%9E%9C%E5%A0%B1%E5%91%8A%E6%9B%B8FF.pdf) · [Repo](https://github.com/Ben0126/IoT_Robot) · 24 pages · National Taitung University (not a RoboMaster team document)

## Key points

- Setup: MATLAB/Simulink software-in-the-loop, using a modified version of the official Parrot Mambo quadcopter model with sensor noise added and a 0.005 s sample time. Only the altitude loop is replaced.
- PID baseline: Ziegler-Nichols tuning at a 1 m target, then hand adjustment to Kp 0.57, Ki 0.01, Kd 0.27. It still overshot and kept a steady-state error, so it is a fairly weak baseline.
- Fuzzy baseline: Mamdani controller with 7 levels per variable. Inputs are height error (±1.5 m) and its rate (±2.5 m/s); output is thrust within ±2.5 N, using centroid defuzzification.
- PPO design: an actor-critic network reads states such as height and acceleration and outputs thrust. Reward penalizes height error, and an episode resets on a crash or on leaving the allowed range. Training used only a 1 m target without disturbance.
- PPO settings: 8000 episodes maximum, 2000 steps each, actor learning rate 6e-6, critic 2e-5, mini-batch 20, GAE factor 0.95, entropy weight 0.1.
- Step tests at 0.1, 1 and 3 m: PPO overshot 1.2% at 1 m and 3.8% at 3 m, with a 0.65 s rise time at 3 m. Fuzzy logic had almost no overshoot (0.0878% at 3 m) but took nearly 2 s to settle.
- Changing targets (1, 2.5, 2 m) without disturbance: PPO overshoot was about 1% against 22% for PID. Rise times were nearly equal, with PID 0.29% faster on the 1 to 2.5 m climb.
- With a random vertical force that changed every second, PPO beat PID by 23.62% on ITAE, 24.22% on IAE and 14.29% on ISE. Fuzzy logic was not included in this test.
- Limits: there are no real flight results, and attitude control is left as future work along with path optimization and LiDAR obstacle avoidance. Treat it as a worked example for learning PPO, not a flight-ready controller.

## Where to look

| Pages | Topic |
|---|---|
| 2 | English abstract |
| 5-7 | Quadcopter dynamics and equations |
| 7-9 | PID and fuzzy logic background |
| 9-12 | Reinforcement learning, PPO and actor-critic theory |
| 12-13 | Step response terms and error metrics |
| 14 | Simulink model and Parrot Mambo setup |
| 15-16 | PID tuning and fuzzy rule design |
| 17-18 | PPO controller structure, networks and hyperparameters |
| 18-19 | Random disturbance model |
| 19-21 | Step results at 0.1, 1 and 3 m |
| 21-22 | Changing targets, with and without disturbance |
| 24 | Conclusions and future work |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
