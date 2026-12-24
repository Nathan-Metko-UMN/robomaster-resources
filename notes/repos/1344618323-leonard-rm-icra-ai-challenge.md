# Leonard ICRA 2019 RoboMaster AI Challenge: ROS stack for fully automatic robots

<!-- source: https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ICRA 2019 AI Challenge ROS Kinetic stack in C++ with AMCL, Lazy Theta* and TEB planning, armor plate detection and behavior tree decisions; no build guide. -->

C++ ROS packages for the ICRA 2019 RoboMaster AI Challenge, where four fully automatic robots shoot at each other in an arena. Covers localization, path planning, armor plate detection and decisions. This is the final post-competition version, dated 2019-05-28, with known bugs listed. The team is not named.

[Repository](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge) · C++ · 2019 · license: not stated · last change 2020-04-08

## What you need

- ROS Kinetic
- C++ toolchain (version not stated)
- A2 lidar, one per robot
- Two cameras per robot, front and rear (models not stated); the rear one helps localization at the ammo supply station
- Embedded controller running the robot's own firmware (not described in the README)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/blob/master/README.md) | Chinese overview, change log, bug list and suggested future work |
| [`leonard_decision/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/leonard_decision) | Behavior tree decision package, completed 2019-05-04 |
| [`robots_detection/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/robots_detection) | Detection of enemy armor plates from optical features |
| [`roborts_localization/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/roborts_localization) | AMCL localization, plus the SupplyPid action that corrects pose from the AprilTag transform |
| [`roborts_planning/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/roborts_planning) | Path planning: Lazy Theta* global planner and TEB local planner |
| [`roborts_base/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/roborts_base) | TurnAngle action for fast turns to a set angle, and test_refree_node, which simulates the referee system server |
| [`apriltags2_ros/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/apriltags2_ros) | AprilTag detection, meant for alignment at the ammo supply station |
| [`roborts_bringup/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/roborts_bringup) | Not described in the README; by its name, the place to look for launch files |
| [`roborts_costmap/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/roborts_costmap) | Not described in the README; by its name, the costmap used for planning |
| [`roborts_msgs/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/roborts_msgs) | Not described in the README; by its name, shared ROS message definitions |
| [`sub_cam/`](https://github.com/1344618323/Leonard_RM_ICRA_AI_Challenge/tree/master/sub_cam) | Not described in the README; possibly the second camera's code |

## Good to know

- The README gives no build steps, launch commands, dependency list, wiring or calibration instructions. Expect to work these out from the packages.
- AprilTag detection needs a white border around the tag to be reliable. The supply station tags at the match had none, so the final decision code aligns with the station through the planner instead. The authors say their large ammo magazine helped.
- Known bug: `leonard_decision` resupplies only once in the first minute. The authors suspect the main robot's firmware adds 40 projectiles by default in the 5 s preparation period, which the blackboard counts as a resupply. The cause is not confirmed.
- Known bug: when looking for red armor plates, `robots_detection` is confused by yellow sunlight and the robot fires at nothing.
- The TurnAngle action exists because rotating through the planner was slow. `test_refree_node` stands in for the referee system by simulating supply station and buff zone commands, so it may help with bench tests.
- Collisions between the two allied robots were a major problem. The authors list multi-robot planning and cooperation as future work.
- Network trouble at the event: the official router changed IP addresses easily and had high latency, and the team's own router could not connect from outside the closed arena. They advise buying a good high-power router.
- For simulation and reinforcement learning, the authors link a separate 2D simulator: https://github.com/LoveThinkinghard/RoboMaster-AI-Challenge-Simulator-2D
- No license is stated, so reuse terms are unclear. The last repository change was 2020-04-08, and the code targets the 2019 AI Challenge.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
