# Gym environments for multi-agent RL with a RoboMaster S1 and Tello drone

<!-- source: https://github.com/JacopoPan/gym-marl-reconnaissance -->
<!-- section: autonomy/learning -->
<!-- about: Known problems and fixes from the issue threads of JacopoPan/gym-marl-reconnaissance. -->

PyBullet simulation of a ground robot and drone doing task assignment or target tracking; targets can be set to evade. Trains A2C or PPO with stable-baselines3, with configs and replay scripts. Archived, last updated in 2022.

[Repository](https://github.com/JacopoPan/gym-marl-reconnaissance) · Python · license: MIT · last change 2022-01-11

## Known problems and fixes

- **How long does training take? An A2C run ended after about a minute.** The owner expects the README results to take on the order of hours. The very short run was caused by the total_timesteps setting, so check that value first. ([issue 3](https://github.com/JacopoPan/gym-marl-reconnaissance/issues/3))
- **Are there references or a more mature base for this multi-agent RL project?** In 2022 the owner called this repository work in progress and pointed to utiasDSL/gym-pybullet-drones and utiasDSL/safe-control-gym as more mature projects with publications. ([issue 1](https://github.com/JacopoPan/gym-marl-reconnaissance/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
