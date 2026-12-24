# Sentry decision making

[Home](../README.md) › [Guides](README.md)

**In short:** The sentry is the robot that must drive and shoot on its own. Many teams write its decisions as a behavior tree: a ranked set of conditions and actions, rechecked on every update, or "tick"<sup>[1](https://bbs.robomaster.com/wiki/431158/43238) [2](https://bbs.robomaster.com/wiki/2555052/115523) [3](https://github.com/Juice-cpu/ICBK_navigation)</sup>. Start with three rules: go home when weak, stop and shoot when an enemy is visible, otherwise take and patrol the objective<sup>[3](https://github.com/Juice-cpu/ICBK_navigation) [4](https://bbs.robomaster.com/article/1882897)</sup>. Test them against a fake referee system before you add chasing or learning<sup>[5](https://github.com/TARS-Go-Nav/tars_sentry_decision) [6](https://github.com/loong55/sentry_nav)</sup>.

## Write these rules first, in this order

Add and test one rule at a time. In the tree, going home outranks fighting, and fighting outranks patrol<sup>[3](https://github.com/Juice-cpu/ICBK_navigation)</sup>.

1. **Check the data.** SentryWeave (Qingdao University, 2027) holds if the match phase is over 2.0 s old. It stops if the robot's own position is over 0.5 s old<sup>[7](https://github.com/yelle233/SentryWeave)</sup>.
2. **Go home at one limit, leave at a higher one.** RCS (Xiamen University, 2026) uses 35% and 60% health, and 80 and 120 for ammo<sup>[8](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026)</sup>. COD (Liaoning) used 210 and 350 health points in RMUL 2026, the smaller league<sup>[4](https://bbs.robomaster.com/article/1882897)</sup>.
3. **Fight when healthy.** RCS cancels its driving goal, spins in place and lets auto-aim shoot. It keeps spinning for 5 s after a target or hit<sup>[8](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026)</sup>.
4. **Take the objective.** COD goes to the central bonus zone, pushes forward if its side owns it, and otherwise patrols there<sup>[4](https://bbs.robomaster.com/article/1882897)</sup>.
5. **Give up on blocked goals.** RCS fails a goal after 10 s, holds briefly while scanning, then tries a backup point<sup>[8](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026)</sup>.
6. **Add chasing last.** Hotpot (Sichuan University, 2025) drives to the nearest clear point on a 3 m circle around the enemy<sup>[9](https://github.com/PolarisXQ/SCURM_SentryNavigation)</sup>.

## Use a behavior tree unless one of these cases fits

| Option | When to choose it | What teams report | Watch out for |
|---|---|---|---|
| Behavior tree | Many tasks with priorities and fallbacks<sup>[10](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup> | Alliance (Nanjing) ticks 10 times per second<sup>[11](https://github.com/Alliance-Algorithm/rmcs-navigation)</sup> | Fast ticking loaded NEUQ's CPU; add a delay<sup>[12](https://bbs.robomaster.com/wiki/8552994/648413)</sup> |
| State machine (one step at a time) | Timed steps that must not be interrupted<sup>[10](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup> | Beijilong (Shenzhen) uses one for tunnels inside its 2027 tree<sup>[13](https://bbs.robomaster.com/wiki/104148053/2158238)</sup> | Give each state a normal exit, a failure exit and a timeout<sup>[10](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup> |
| Position scoring | Several firing spots compete | I Hiter (HIT, 2023) scores 1 to 3 m from the target highest<sup>[14](https://bbs.robomaster.com/article/9461)</sup> | Flipping between choices; Fengxinzi (Chengdu) plans switch cooldowns<sup>[15](https://bbs.robomaster.com/article/2002763)</sup> |
| Learned policy (trained in simulation) | Rules, simulator and auto-aim already work | One 2027 project claims 57.5% simulated wins; rules got 40.0%<sup>[16](https://github.com/biqibao112212-bot/rmuc2027-sentry-rl)</sup> | Only 4.0% simulated wins with 30% own aim against 65%<sup>[16](https://github.com/biqibao112212-bot/rmuc2027-sentry-rl)</sup> |

## Test without a match

1. Start by hand. TARS_Go (Jilin University, 2025) shares simple_rf, a fake referee window. Set match progress to 4 to start, then change any value<sup>[5](https://github.com/TARS-Go-Nav/tars_sentry_decision)</sup>.
2. Move to the Gazebo simulator. FJUT (Fujian) and RoboVigor run their trees there with fake referee data<sup>[6](https://github.com/loong55/sentry_nav) [17](https://github.com/no-more-human/robovigor-2027-sentry)</sup>.
3. Inject low health and hits<sup>[17](https://github.com/no-more-human/robovigor-2027-sentry)</sup>. Also cut the referee and position data.
4. Log inputs, scores and decisions so you can replay bad choices, as Fengxinzi plans<sup>[15](https://bbs.robomaster.com/article/2002763)</sup>.
5. Run long sessions. For 2027, RCS plans at least 5 rounds of 30 minutes<sup>[18](https://bbs.robomaster.com/wiki/79252748/1990235)</sup>.

## Handle referee data safely

The referee system sends health, ammo and match state. Details change by season, so check the current manual and protocol.

- Mark missing data as unknown, never as zero or full health<sup>[7](https://github.com/yelle233/SentryWeave)</sup>.
- If radar station data drops out, fall back to home defense<sup>[19](https://bbs.robomaster.com/article/2257379)</sup>.
- The 2026 ammo purchase field is a running total: to buy Y more after X, send X+Y<sup>[20](https://github.com/Zsdhak1/robomaster-custom-client)</sup>.
- In 2026, with 0 coins, a revive request blocks the ammo purchase in the same message<sup>[20](https://github.com/Zsdhak1/robomaster-custom-client)</sup>.
- In RMUC (the full championship) 2026 and 2027, the sentry picks a posture, such as move. Switching has a 5 s cooldown, and each posture weakens after 3 minutes of total use, so rotate them<sup>[21](https://bbs.robomaster.com/wiki/21739808/834898) [22](https://bbs.robomaster.com/wiki/103309542/2018340)</sup>.

## Avoid these mistakes

- **Untested logic:** SuperPower (Tongji) lost a key 2024 match after a stand-in rushed the code<sup>[23](https://bbs.robomaster.com/wiki/5433786/352903)</sup>. Freeze logic early and train a second developer.
- **Too much logic:** Nautilus (Wuhan) had a 2024 sentry that moved erratically<sup>[24](https://bbs.robomaster.com/wiki/5278504/344261)</sup>. Keep the tree small.
- **Manual retreat:** In 2023, an operator forgot to send IRobot's (Xidian) sentry back<sup>[25](https://bbs.robomaster.com/article/9444)</sup>. Make retreat automatic.
- **Navigation calls that crash the tree:** PolarBear (Shenzhen) and COD publish goals on a ROS topic (a one-way message) instead<sup>[26](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior) [4](https://bbs.robomaster.com/article/1882897)</sup>. Then judge arrival by the robot's measured position<sup>[6](https://github.com/loong55/sentry_nav)</sup>.
- **Two modules steering the gimbal (turret):** This happened at Langya (HUST)<sup>[27](https://bbs.robomaster.com/wiki/1201957/84789) [28](https://bbs.robomaster.com/article/9564)</sup>. Let one module decide who controls it.

## Read next

- **[RCS 2026 sentry stack: Nav2 navigation, auto-aim and decision making](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026)**: Start here: full 2026 sentry code with behavior tree thresholds, launch commands and troubleshooting.
- **[TARS_Go 2025 sentry decision code (ROS 2 behavior tree)](https://github.com/TARS-Go-Nav/tars_sentry_decision)**: 2025 behavior tree code with a fake referee window, so you can test decisions by hand.
- **[SMBU PolarBear 2025 sentry behavior tree](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior)**: Reusable ROS 2 behavior tree nodes with parameters, including attack position choice.
- **[SentryWeave: sentry decision making and offline RL for ROS 2](https://github.com/yelle233/SentryWeave)**: 2027 decision code with timeouts, unknown-data handling and radar-loss fallback rules.
- **[SCURM 2024 sentry navigation stack with Gazebo simulation](https://github.com/PolarisXQ/SCURM_Nav_Tutorial)** `EN`: English repository: 2024 sentry navigation stack with Gazebo simulation.
- **[RMUC 2027 sentry decision system trained with reinforcement learning](https://github.com/biqibao112212-bot/rmuc2027-sentry-rl)**: For later: a learned RMUC 2027 policy with simulated match results and stress tests.

<details><summary>Sources (28)</summary>

1. [RM2024 sentry algorithms: localization, Nav2 navigation, decisions, auto-aim](https://bbs.robomaster.com/wiki/431158/43238), FYT (Central South University), 2024
2. [Sentry robot plan: mapping, localization and terrain analysis choices](https://bbs.robomaster.com/wiki/2555052/115523), Hotpot / Huoguo (Sichuan University), 2025
3. [ICBK sentry navigation: Nav2, TEB and behavior tree for RM2026](https://github.com/Juice-cpu/ICBK_navigation), ICBK Icebreaker (Guangzhou Maritime University), 2026
4. [Complete sentry code for RMUL 2026: navigation, decisions, auto-aim and firmware](https://bbs.robomaster.com/article/1882897), COD (University of Science and Technology Liaoning), 2026
5. [TARS_Go 2025 sentry decision code (ROS 2 behavior tree)](https://github.com/TARS-Go-Nav/tars_sentry_decision), TARS_Go (Jilin University), 2025
6. [FJUT RM2026 sentry navigation with mapless exploration (Nav2)](https://github.com/loong55/sentry_nav), Fujian University of Technology (FJUT), 2026
7. [SentryWeave: sentry decision making and offline RL for ROS 2](https://github.com/yelle233/SentryWeave), 2027
8. [RCS 2026 sentry stack: Nav2 navigation, auto-aim and decision making](https://github.com/RCS-SENTRY/RCS_SENTRY_VISION2026), RCS (Xiamen University), 2026
9. [Sichuan University SCURM: Sentry Navigation Technical Solution (2025)](https://github.com/PolarisXQ/SCURM_SentryNavigation), 2025
10. [Beginner's guide to sentry navigation design (Zhejiang University, RM2026)](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md), Hello World (Zhejiang University), 2026
11. [rmcs-navigation: sentry navigation and decision system in C++ and Lua](https://github.com/Alliance-Algorithm/rmcs-navigation), Alliance (Nanjing University of Science and Technology), 2026
12. [Sentry behavior-tree pursuit and algorithm design (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/648413), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
13. [RM2027 sentry plan: swerve chassis, dual-yaw gimbal, stance switching](https://bbs.robomaster.com/wiki/104148053/2158238), Beijilong joint team (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
14. [Harbin Institute of Technology I Hiter RMUC 2023 Sentry Technical Report](https://bbs.robomaster.com/article/9461), 2023
15. [Fengxinzi 2027 sentry design: dual-yaw omni chassis with Mid-360 and Z-LIO](https://bbs.robomaster.com/article/2002763), Fengxinzi (Chengdu University of Information Technology), 2027
16. [RMUC 2027 sentry decision system trained with reinforcement learning](https://github.com/biqibao112212-bot/rmuc2027-sentry-rl), 2027
17. [RoboVigor RMUL 2027 sentry stack on two Jetson Orin Nanos](https://github.com/no-more-human/robovigor-2027-sentry), 2027
18. [RCS 2027 sentry design: gimbal and chassis options for tunnel passage](https://bbs.robomaster.com/wiki/79252748/1990235), RCS (Xiamen University), 2027
19. [SentryWeave: sentry decision making with offline RL in NumPy](https://bbs.robomaster.com/article/2257379), WEILAI (Qingdao University), 2027
20. [RoboMaster 2026 University Series Communication Protocol V1.3.1 (May 19, 2026)](https://github.com/Zsdhak1/robomaster-custom-client), 2026
21. [RMUC 2026 rule change analysis by PIP](https://bbs.robomaster.com/wiki/21739808/834898), PIP (Beijing University of Technology), 2026
22. [RM2027 sentry plan with review of 2026 navigation failures](https://bbs.robomaster.com/wiki/103309542/2018340), IRobot (Xidian University), 2027
23. [SuperPower review of 2024 season problems, root causes and fixes](https://bbs.robomaster.com/wiki/5433786/352903), SuperPower (Tongji University), 2025
24. [Nautilus review of 2024 season failures and root causes](https://bbs.robomaster.com/wiki/5278504/344261), Nautilus (Wuhan Institute of Technology), 2025
25. [Xidian University IRobot: Technical Report (2023)](https://bbs.robomaster.com/article/9444), 2023
26. [SMBU PolarBear 2025 sentry behavior tree](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_behavior), PolarBear (Shenzhen MSU-BIT University), 2025
27. [Langya notes on 42 mm three-friction-wheel shooter and spring dart launcher](https://bbs.robomaster.com/wiki/1201957/84789), Langya (Huazhong University of Science and Technology), 2025
28. [HUST Langya (Wolf Fang): RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9564), 2023

</details>

<sub>Written from 223 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
