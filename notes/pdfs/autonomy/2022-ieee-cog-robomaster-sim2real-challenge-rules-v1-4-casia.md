# 2022 IEEE CoG RoboMaster Sim2Real Challenge Rules V1.4 (CASIA)

<!-- source: https://github.com/LarryZhangqwq/sim2real_challenge -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Rules of a 2022 sim-to-real AI contest on RoboMaster EP robots: tasks, tracks, sensor noise, scoring and schedule. -->

Rule manual, V1.4 of May 2022, for an AI contest run by the Institute of Automation, Chinese Academy of Sciences. Teams train in Unity and organizers run the code on real RoboMaster EP robots. The schedule ended in August 2022, and the contest is separate from RMUC and RMUL.

[Chinese PDF](https://raw.githubusercontent.com/LarryZhangqwq/sim2real_challenge/main/2022%20CoG%20RoboMaster%20Sim2Real%20Challenge%20Rules-CN-v1.4.pdf) · [Repo](https://github.com/LarryZhangqwq/sim2real_challenge) · 11 pages · Institute of Automation, Chinese Academy of Sciences (organizer) · 2022

## Key points

- Task: in a 3-minute run, a fully autonomous EP robot activates five randomly placed target blocks in A to E order, then fights a defending robot that stays inactive until all five are done.
- Track 1 gives camera images, LiDAR, the robot's own position, block positions and status, and the enemy's position, health and ammo. Track 2 lists images, block positions, health and ammo, but no LiDAR or own position. Page 5 omits enemy position for Track 2, while page 7 says it is known during combat.
- A block activates only if the robot is under 1 m away, has a clear line to it, faces it within 30 degrees, and has already activated the earlier letters.
- The field is 8.08 x 4.48 m and reuses the RMUA layout. The five blocks and the defending robot act as randomly placed obstacles of 30 x 30 x 40 cm.
- Combat: each robot starts with 800 health, loses 100 per hit, fires at 1 Hz and has 24 shots. Fire commands beyond 24 are ignored.
- Score = 60N + 0.5A(D + H) - T - 10K. N is blocks activated, A is 1 once the enemy is active, D is damage dealt, H is health left, T is seconds used, and K is twice the continuous collision time.
- Collisions are costly: each second of contact removes 20 points, up to 3600. Activating all five blocks earns only 300, and combat at most 800.
- The training interface gives exact poses and clean LiDAR, but testing adds noise: a uniform 0.5 m position offset fixed per episode, 0.1 m uniform noise per step, and 0.05 m LiDAR noise. Policies must be trained to tolerate this.
- The simulator is built on Unity 2020.3.12. The environment, baseline algorithms, dependency list and an api_test.py example are said to be on GitHub at DRL-CASIA/COG-sim2real-challenge.
- Reaching the real-robot stage required an average of at least 3 activated blocks per test run, then selection by score. Teams got robot data and video back to refine their code.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Changes from V1.3 to V1.4 |
| 4 | Task overview and EP robot |
| 5 | Inputs for the two tracks, field size |
| 6-7 | Field diagrams, start positions, target tags |
| 7-8 | Unity simulator, data interface, test noise |
| 8-9 | Activation conditions and combat rules |
| 9 | Scoring formula with worked example |
| 9-10 | Stages, advancement standard, schedule |
| 11 | Team eligibility, registration, prizes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
