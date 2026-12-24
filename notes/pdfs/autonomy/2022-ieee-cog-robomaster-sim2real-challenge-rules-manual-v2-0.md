# 2022 IEEE CoG RoboMaster Sim2Real Challenge: Rules Manual V2.0

<!-- source: https://github.com/DRL-CASIA/COG-sim2real-challenge -->
<!-- section: autonomy/simulation -->
<!-- about: Rules of a 2022 contest that moved AI navigation and combat from a Unity simulator to a real RoboMaster EP, with useful notes on sim-to-real gaps. -->

Rules for a 2022 contest run by the Institute of Automation, Chinese Academy of Sciences, separate from the normal RoboMaster season. Teams train AI in a Unity simulator and organizers run it on a real RoboMaster EP. The contest is over; its value now is the simulator setup and the sim-to-real notes.

[Chinese PDF](https://raw.githubusercontent.com/DRL-CASIA/COG-sim2real-challenge/main/2022%20CoG%20RoboMaster%20Sim2Real%20Challenge%20Rules-CN-v2.0.pdf) · [Repo](https://github.com/DRL-CASIA/COG-sim2real-challenge) · 14 pages · Institute of Automation, Chinese Academy of Sciences (DRL-CASIA) · 2022

## Key points

- Task: in 3 minutes a fully autonomous EP robot activates 5 randomly placed target blocks in order A to E, then fights a defending robot that stays inactive until all five are done. The field is 8.08 x 4.48 m and uses the RMUA layout.
- Activating a block needs all of: distance under 1 m, no obstacle in between, robot heading within 30 degrees of the line to the block, and correct order.
- Combat: both robots start with 800 HP, fire at 1 Hz, lose 100 HP per hit and have 24 shots each. Extra fire commands are ignored.
- Score = 60N + 0.5A(D + H) - T - 10K. N is blocks activated, A is 1 once the defender is active, D is damage dealt, H is own HP left, T is time in seconds and K is twice the collision time. Each second of contact therefore costs 20 points.
- Track 1 inputs: camera, LiDAR, own position, block positions and states, and enemy position. Track 2 inputs: camera and block positions, with no LiDAR, own position or enemy position listed. Both get HP and ammo counts. Too few teams submitted to track 2, so only track 1 had prizes.
- Real robot: RoboMaster EP infantry with a Slamtec RPLiDAR S2 and a Jetson Xavier NX. Simulator: Unity 2020.3.12, with a Python interface and baseline algorithms on the DRL-CASIA GitHub page.
- Noise added in stage 1 tests: a uniform 0.5 m position offset fixed per episode, 0.1 m uniform position noise per step, and 0.05 m LiDAR noise. The training interface itself gives clean data, so teams had to plan for this.
- The stage 2 simulator drops strict time sync: it repeats the last action until a new one arrives and stops the robot after a gap over 0.5 s. Inference time counts in the score, and a returned state reflects the previous action, not the current one.
- Stage 2 also exposes friction, robot mass, wheel inertia, motor constants and PID values at reset, and adds velocity feedback to the observations.
- Known sim-to-real gaps: wheel slip is not simulated, and the real floor mixes high-friction rubber with some low-friction glass. Real LiDAR runs near 10 Hz and the camera at 30 Hz at most, against up to 50 Hz in simulation.
- Real LiDAR data can contain Inf or NaN values and needs cleaning first. Its sampling angles can also be off by about 0.12 degrees compared with the simulator.
- Stage 2 entry needed an average of at least 3 blocks per run. Code ran on the real robot only if average collision time in an easy test was under 20 s, and staff stopped runs that passed 20 s of total contact.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Change log, V1.3 to V2.0 |
| 4-5 | Task and the two tracks |
| 5-7 | Field, start positions, target blocks |
| 7-8 | Simulator, real robot hardware, data interface, noise levels |
| 8-10 | Stage 2 simulator changes and action timing |
| 10 | Sim-to-real gaps: slip, LiDAR, collisions, images |
| 10-11 | Activation, combat and scoring rules |
| 11-13 | Contest stages, test procedure and schedule |
| 13-14 | Entry rules and prizes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
