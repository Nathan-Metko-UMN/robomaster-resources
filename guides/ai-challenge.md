# AI Challenge (RMUA, ICRA)

[Home](../README.md) › [Guides](README.md)

**In short:** In RMUA 2026, the latest AI Challenge covered here, you submit a program that flies a simulated drone; you do not build a robot<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup>. Teams rank by gates passed in order, then by time, and hitting any rigid object ends the run<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup>. Start with a planner (chooses the path) plus a controller (follows it), because you can test each part alone. First goal: a slow, clean flight through segment 1, the minimum for awards<sup>[2](https://bbs.robomaster.com/wiki/20204847/809873)</sup>.

## What to do, in order

The steps follow the 2026 rules. Check the current manual first, because the task changes between seasons.

1. **Install the official simulator.** It was tested on Ubuntu 20.04, ROS Noetic (software that passes data between programs) and an RTX 3090 Ti<sup>[3](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator)</sup>.
2. **Submit a minimal Docker image early.** This is your program packed with everything it needs. It must start by itself, keep running and open no windows<sup>[4](https://github.com/HNUYueLuRM/RMUA-livo-ego) [5](https://github.com/RoboMaster/IntelligentUAVChampionshipBase)</sup>.
3. **Write velocity control.** The sample code has none, so build it with the simulator's `VelCmd` message files<sup>[6](https://github.com/cliche71/rmua2026)</sup>.
4. **Pass segment 1, then segment 3.** Segment 3 earned RMB 2,000 before tax in 2026<sup>[2](https://bbs.robomaster.com/wiki/20204847/809873)</sup>.
5. **Add flight without GPS.** Factory sections have no GPS signal<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup>.
6. **Add gauge reading.** In the factory, find the one device of 20 with three red lights and report its value, 0 to 50<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup>.
7. **Cut time last.** Gates rank before time<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup>.

## Which code to study first

- **Planner and controller:** Fly me2the Moon (Beijing Institute of Technology) shares a full racing stack<sup>[7](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM)</sup>. Read this first.
- **Reinforcement learning (training by trial and error):** an entry listed as a national first prize winner shares its simulator and training code<sup>[8](https://github.com/HITSZcjh/rmua_rl)</sup>. Two graphics cards are advised for running neural networks with the simulator<sup>[3](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator)</sup>.

We found no measured comparison of the two.

## RMUA 2026 limits to design around

| Item | Value |
|---|---|
| Time per segment, 1 to 6 | 180, 180, 180, 200, 220, 200 s<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |
| Start | Leave the start zone within 30 s<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |
| Leaving the road | Over 2 s total in the force field outside it fails the run<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |
| GPS | 10 Hz; errors up to 0.1 m and 0.2 rad<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |
| Stereo cameras (measure depth) | Front and rear, 960x720, 20 Hz<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |
| Other sensors | LiDAR (laser scanner) 10 Hz, 30 m; IMU (motion sensor) 100 Hz<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |
| Commands | Motor or velocity, up to 100 Hz<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |
| Submission | Image under 15 GB, ten per day<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup> |

## How to test and fix common failures

Change the random seed, the number passed to the start script, to get a different configuration<sup>[3](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator)</sup>. Record the spread as well as the average: one learned policy for DJI's EP robot averaged 384.09 points over 20 simulated runs but ranged from -98.28 to 714.7<sup>[9](https://github.com/Jincate/COG)</sup>.

- **Crashes end every debug run:** set `IgnoreAllHitCollision` and `IgnoreOverTime` to true in `GameConfig.json`<sup>[3](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator)</sup>. Set both back to false before you judge a run.
- **Image cannot connect:** remove `ROS_IP` and `ROS_MASTER_URI` from its startup files<sup>[5](https://github.com/RoboMaster/IntelligentUAVChampionshipBase)</sup>.
- **Works only at home:** use only the topics (ROS data streams) named in the manual; the server opens no others<sup>[5](https://github.com/RoboMaster/IntelligentUAVChampionshipBase)</sup>.
- **Commands ignored:** send only motor or only velocity commands. The first type received is fixed for the match<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup>.
- **Drone flips under motor control:** check the motor order: 0 front right, 1 rear left, 2 front left, 3 rear right<sup>[6](https://github.com/cliche71/rmua2026)</sup>.
- **Timing drifts:** use IMU timestamps, because simulator and computer clocks differ<sup>[3](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator)</sup>.
- **Gauge report fails:** a wrong reading ends the run<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873)</sup>. The rules name a ROS topic but the simulator guide names a service (request and reply), so confirm which applies<sup>[1](https://bbs.robomaster.com/wiki/20204847/809873) [3](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator)</sup>.

## Older events: do not mix up their advice

| Event | Task | Watch out for |
|---|---|---|
| ICRA Sim2Real, 2022 to 2024 | Write code in a simulator; it then runs on a real EP robot<sup>[10](https://github.com/AIR-DISCOVER/ICRA-RM-Sim2Real) [11](https://github.com/AIR-DISCOVER/ICRA-RM-Sim2Real-Baseline) [12](https://github.com/IRobot-Algorithm/IRobot-Sim2Real-2024)</sup> | Keep the 5.6 CPU and 8192 MB limits while developing (2023, 2024)<sup>[11](https://github.com/AIR-DISCOVER/ICRA-RM-Sim2Real-Baseline) [12](https://github.com/IRobot-Algorithm/IRobot-Sim2Real-2024)</sup> |
| UAV positioning, 2023 | Estimate a drone's position and angle from camera and IMU data<sup>[13](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge)</sup> | Each answer is due within 70 ms of its image<sup>[13](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge)</sup> |
| ICRA 2019 | One or two automatic robots fight on a 5 m x 8 m field<sup>[14](https://bbs.robomaster.com/article/5573)</sup> | Only the official robot was allowed<sup>[14](https://bbs.robomaster.com/article/5573)</sup> |

## Read next

- **[RMUA 2026 University AI Challenge Competition Rules V1.0.0](https://bbs.robomaster.com/wiki/20204847/809873)**: Read first: full RMUA 2026 rules with course, sensors, scoring, failure conditions and submission limits.
- **[Official RMUA 2026 autonomous drone racing simulator](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator)**: Official 2026 simulator for step 1: setup, topics, drone parameters and debugging settings.
- **[Official starter kit for the RMUA autonomous drone racing contest](https://github.com/RoboMaster/IntelligentUAVChampionshipBase)**: Official starter kit for step 2: sample code and the steps to build and export a submission image.
- **[Autonomous drone racing stack for RMUA 2025 and 2026](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM)**: Racing code with a controller, planner and state machine to study as a first architecture.
- **[RMUA 2026 drone navigation with reinforcement learning (national first prize)](https://github.com/HITSZcjh/rmua_rl)**: Entry listed as a national first prize winner, with simulator, reinforcement learning code and deployment files.
- **[ICRA 2023 RoboMaster Sim2Real Challenge client baseline](https://github.com/AIR-DISCOVER/ICRA-RM-Sim2Real-Baseline)** `EN`: Only for Sim2Real: English 2023 baseline for the EP robot, with container limits and build steps.

<details><summary>Sources (14)</summary>

1. [RMUA 2026 University AI Challenge Competition Rules V1.0.0](https://bbs.robomaster.com/wiki/20204847/809873), 2025
2. [RMUA 2026 University AI Challenge Participant Manual V1.0.0](https://bbs.robomaster.com/wiki/20204847/809873), 2025
3. [Official RMUA 2026 autonomous drone racing simulator](https://github.com/RoboMaster/IntelligentUAVChampionshipSimulator), 2026
4. [RMUA 2026 drone simulator in Docker, with setup guide](https://github.com/HNUYueLuRM/RMUA-livo-ego), YueLu (Hunan University), 2026
5. [Official starter kit for the RMUA autonomous drone racing contest](https://github.com/RoboMaster/IntelligentUAVChampionshipBase), RoboMaster (official), 2026
6. [RMUA 2026 drone racing entry with a gate detection model](https://github.com/cliche71/rmua2026), 2026
7. [Autonomous drone racing stack for RMUA 2025 and 2026](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM), Fly me2the Moon (Beijing Institute of Technology), 2026
8. [RMUA 2026 drone navigation with reinforcement learning (national first prize)](https://github.com/HITSZcjh/rmua_rl), 2026
9. [EP Robot Navigation and Confrontation with Deep Reinforcement Learning (COG 2022 Sim2Real)](https://github.com/Jincate/COG), 2023
10. [ICRA 2022 RoboMaster University Sim2Real Challenge kit](https://github.com/AIR-DISCOVER/ICRA-RM-Sim2Real), 2022
11. [ICRA 2023 RoboMaster Sim2Real Challenge client baseline](https://github.com/AIR-DISCOVER/ICRA-RM-Sim2Real-Baseline), 2023
12. [Xidian IRobot code for the 2024 Sim2Real Challenge (RoboMaster EP)](https://github.com/IRobot-Algorithm/IRobot-Sim2Real-2024), IRobot (Xidian University), 2024
13. [Intelligent UAV Championship positioning challenge: dataset and scoring node](https://github.com/SJTU-ViSYS/IUAVC-Positioning-Challenge), ViSYS (Shanghai Jiao Tong University), 2023
14. [ICRA 2019 RoboMaster AI Challenge Rules Manual V1.0](https://bbs.robomaster.com/article/5573), 2019

</details>

<sub>Written from 183 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
