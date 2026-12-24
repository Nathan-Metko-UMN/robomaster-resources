# Reinforcement learning

[Home](../README.md) › [Guides](README.md)

**In short:** Use reinforcement learning (RL, training a controller by trial and error in simulation) for wheel-legged driving first. In the 2026 season, EGA (Fudan) and South China Tiger (SCUT) both had real robots driving or balancing about three months after starting<sup>[1](https://bbs.robomaster.com/article/1940342) [2](https://bbs.robomaster.com/article/1942489)</sup>. Start with open training code and flat ground, and keep a conventional controller as fallback. For the sentry (the autonomous robot), let RL only advise your rules.

## Seven steps from simulation to a driving robot

1. **Pick open training code.** EGA chose Wheel-Legged-Gym for its simpler code and video tutorials<sup>[1](https://bbs.robomaster.com/article/1940342)</sup>. South China Tiger released its own framework for Isaac Lab, NVIDIA's robot training software<sup>[3](https://bbs.robomaster.com/wiki/50467823/1969855)</sup>.
2. **Check the setup.** Run the zero-action and random-action test scripts before training<sup>[4](https://github.com/DDTRobot/DDT_Lab) [5](https://github.com/mujocolab/mjlab)</sup>.
3. **Match the simulated robot to the real one.** Lift the robot and record its joints following a set path. Replay that path in MuJoCo (a physics simulator) and tune until the curves match<sup>[2](https://bbs.robomaster.com/article/1942489)</sup>.
4. **Train with realistic variation.** Vary mass, motor output and similar values only within real limits<sup>[6](https://bbs.robomaster.com/article/1944677)</sup>. Change linked values together, such as mass and center of gravity<sup>[6](https://bbs.robomaster.com/article/1944677)</sup>.
5. **Test in a second simulator.** EGA tested its policy (the trained controller) in MuJoCo before using the robot<sup>[1](https://bbs.robomaster.com/article/1940342)</sup>.
6. **Lift the robot for the first run.** Confirm emergency stop, joint directions, zero points and limits<sup>[7](https://bbs.robomaster.com/article/1946179)</sup>. Then drive slowly with the emergency stop ready<sup>[8](https://github.com/Alliance-Algorithm/rmcs_rl)</sup>.
7. **Add skills in stages.** Shenzhen MSU-BIT plans balance, walking, turning, slopes, small jumps, then steps<sup>[9](https://bbs.robomaster.com/wiki/104148053/2155905)</sup>.

Training terrain depends on the season: one simulator has fly ramps only for 2026 and high points only for 2027<sup>[10](https://github.com/ling37luo/rmuc-mujoco)</sup>. Check the current manual first.

## Numbers to plan with

| Item | Reported value |
|---|---|
| Training GPU | 12 GB memory recommended, with 4,096 simulated robots at once<sup>[11](https://github.com/limxdynamics/tron1-rl-isaaclab) [12](https://github.com/unnc-aim/Control-Quadruped-Isaaclab-Training)</sup> |
| Healthy training | Reward rises; policy noise (random exploration) falls from 1.0 to about 0.5<sup>[4](https://github.com/DDTRobot/DDT_Lab)</sup> |
| Time to judge a change | Several hours, or about 1 hour from a saved checkpoint<sup>[2](https://bbs.robomaster.com/article/1942489)</sup> |
| Full-season computing | South China Tiger: two GPUs for 9 months each, plus 500 RTX 4090 hours<sup>[2](https://bbs.robomaster.com/article/1942489)</sup> |
| Simulated delay | About 20 ms each for sensor input and action<sup>[2](https://bbs.robomaster.com/article/1942489)</sup> |
| Model mass error | EGA accepts 2 to 3 kg for the whole robot<sup>[1](https://bbs.robomaster.com/article/1940342)</sup> |
| Control rates | EGA: policy at 100 Hz, as in training; torque at 500 Hz<sup>[13](https://github.com/chushanxiaodaoshi/XYEGA_RM2026_WheelLeg_Infatry_RLdeploy)</sup> |
| Policy run time on a microcontroller | 0.6 to about 2 ms<sup>[14](https://bbs.robomaster.com/article/1941627) [15](https://bbs.robomaster.com/article/1941956)</sup> |

Teams disagree on whether the network should see past sensor data. EGA feeds in five past frames, while South China Tiger uses none to save time and computing<sup>[1](https://bbs.robomaster.com/article/1940342) [2](https://bbs.robomaster.com/article/1942489)</sup>. Start without history because it is simpler.

## When the real robot misbehaves

- **Shakes:** add more delay variation in training<sup>[2](https://bbs.robomaster.com/article/1942489)</sup>.
- **Drifts:** build policy inputs and compute torques on the microcontroller, not in Python on a Raspberry Pi<sup>[14](https://bbs.robomaster.com/article/1941627)</sup>. Running the policy there too helped South China Tiger's robot hold position<sup>[2](https://bbs.robomaster.com/article/1942489)</sup>.
- **Works only in simulation:** check joint order, zero points, directions, action scaling and default stance<sup>[16](https://bbs.robomaster.com/article/1946164)</sup>. Then check orientation data and output limits<sup>[2](https://bbs.robomaster.com/article/1942489)</sup>.
- **Never learns to jump:** reward following a reference jump, not only peak height<sup>[2](https://bbs.robomaster.com/article/1942489)</sup>.
- **Fails after a policy switch:** clear past inputs and the last action, and load the leg gains used in training<sup>[13](https://github.com/chushanxiaodaoshi/XYEGA_RM2026_WheelLeg_Infatry_RLdeploy)</sup>.
- **Follows old commands:** reject late or invalid actions and switch to a safe fallback<sup>[8](https://github.com/Alliance-Algorithm/rmcs_rl)</sup>.

Precise standing can take as long to tune as classical control, or longer<sup>[2](https://bbs.robomaster.com/article/1942489)</sup>.

## Sentry and aiming: try these later

| Use | Evidence so far | What to do |
|---|---|---|
| Sentry decisions | SentryWeave, simulation only: 561 ± 257 damage vs 380 ± 249 for rules, 20 matches each<sup>[17](https://github.com/yelle233/SentryWeave)</sup> | Let rules drive and only log RL proposals<sup>[17](https://github.com/yelle233/SentryWeave)</sup>. Then allow small goal changes, such as within 1.5 m<sup>[17](https://github.com/yelle233/SentryWeave)</sup> |
| Learning from match logs | Navigator (BNBU) matched human target choices 74.6% of the time; random choice 16.7%<sup>[18](https://bbs.robomaster.com/article/1936370)</sup> | Test in closed-loop matches; logs could not show it beats existing scripts<sup>[19](https://github.com/Harkerbest/RMUC-OfflineRL)</sup> |
| Aiming | RoboMasterGym has practice scenes but no RL algorithms<sup>[20](https://github.com/Yueyuanh/RoboMasterGym)</sup> | Avoid control from raw images; its author calls that impractical<sup>[20](https://github.com/Yueyuanh/RoboMasterGym)</sup> |

## Read next

- **[Wheel-Legged-Gym: RL training environments for wheel-legged robots](https://github.com/clearlab-sustech/Wheel-Legged-Gym)** `EN`: English starter code for wheel-legged training, with a task that covers closed-chain legs.
- **[RM2026 wheel-legged infantry reinforcement learning: training and deployment code](https://bbs.robomaster.com/article/1942489)**: Full 2026 account: motor matching, rewards, delay, networks, deployment, compute cost and timeline.
- **[DDT Lab: RL locomotion training for wheel-legged robots](https://github.com/DDTRobot/DDT_Lab)** `EN`: English Isaac Lab workflow with environment checks and signs of healthy training.
- **[RM2026 wheel-legged infantry: reinforcement learning policy deployment on STM32](https://github.com/chushanxiaodaoshi/XYEGA_RM2026_WheelLeg_Infatry_RLdeploy)**: Code and settings for running four wheel-legged policies on an STM32, with pitfalls.
- **[Reinforcement learning policy runner for RMCS robots (rmcs_rl)](https://github.com/Alliance-Algorithm/rmcs_rl)**: Deployment code with offline checks, stale-action rejection and fallback signals.
- **[RMUC-OfflineRL: tactical decision training on official RMUC 2026 game logs](https://bbs.robomaster.com/article/1936370)**: Honest results on learning tactics from RMUC 2026 logs, including what could not be proven.

<details><summary>Sources (20)</summary>

1. [RM2026 reinforcement learning control for a wheel-legged infantry](https://bbs.robomaster.com/article/1940342), EGA (Fudan University), 2026
2. [RM2026 wheel-legged infantry reinforcement learning: training and deployment code](https://bbs.robomaster.com/article/1942489), South China Tiger (South China University of Technology), 2026
3. [South China Tiger technical handover: shared code, boards and knowledge base](https://bbs.robomaster.com/wiki/50467823/1969855), South China Tiger (South China University of Technology), 2026
4. [DDT Lab: RL locomotion training for wheel-legged robots](https://github.com/DDTRobot/DDT_Lab), Direct Drive Technology (company), 2026
5. [mjlab: robot reinforcement learning with the Isaac Lab API on MuJoCo-Warp](https://github.com/mujocolab/mjlab), 2026
6. [Mechanical beginner tutorial 02: control basics and why hardware limits tuning](https://bbs.robomaster.com/article/1944677), AIM (University of Nottingham Ningbo China), 2026
7. [16-DOF four-wheel-legged robot: RL training, MuJoCo simulation and full design files](https://bbs.robomaster.com/article/1946179), HYNova (Shandong Huayu University of Technology), 2026
8. [Reinforcement learning policy runner for RMCS robots (rmcs_rl)](https://github.com/Alliance-Algorithm/rmcs_rl), Alliance (Nanjing University of Science and Technology), 2026
9. [RM2027 tunnel infantry plan: omni-wheel chassis with folding double-pitch gimbal](https://bbs.robomaster.com/wiki/104148053/2155905), Beijilong joint team (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
10. [RMUC 2026 and 2027 field builder for the MuJoCo simulator](https://github.com/ling37luo/rmuc-mujoco), 2027
11. [LimX TRON1 locomotion training in Isaac Lab, including a wheel-legged version](https://github.com/limxdynamics/tron1-rl-isaaclab), 2026
12. [Mastiff quadruped locomotion training in Isaac Lab with PPO](https://github.com/unnc-aim/Control-Quadruped-Isaaclab-Training), AIM Robotics (University of Nottingham Ningbo China), 2026
13. [RM2026 wheel-legged infantry: reinforcement learning policy deployment on STM32](https://github.com/chushanxiaodaoshi/XYEGA_RM2026_WheelLeg_Infatry_RLdeploy), Xingyun EGA (Fudan University), 2026
14. [Deploying reinforcement learning control on a wheel-legged infantry robot](https://bbs.robomaster.com/article/1941627), Xingyun EGA (Fudan University), 2026
15. [FPGA accelerator for wheel-legged reinforcement learning policies (experimental)](https://bbs.robomaster.com/article/1941956), DreamChaser (Beijing Institute of Technology), 2026
16. [ROS 2 sim2real control stack for a 16-DOF wheel-legged robot (Robocon 2026)](https://bbs.robomaster.com/article/1946164), HYNova (Shandong Huayu University of Technology), 2026
17. [SentryWeave: sentry decision making and offline RL for ROS 2](https://github.com/yelle233/SentryWeave), 2027
18. [RMUC-OfflineRL: tactical decision training on official RMUC 2026 game logs](https://bbs.robomaster.com/article/1936370), Navigator (Beijing Normal-Hong Kong Baptist University), 2026
19. [Offline reinforcement learning for match decisions from RMUC 2026 referee logs](https://github.com/Harkerbest/RMUC-OfflineRL), Navigator (Beijing Normal-Hong Kong Baptist University), 2026
20. [RoboMasterGym: Isaac Gym scenes for auto-aim and ore exchange](https://github.com/Yueyuanh/RoboMasterGym), 2025

</details>

<sub>Written from 154 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
