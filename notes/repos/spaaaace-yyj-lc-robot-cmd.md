# lc_robot_cmd: sentry navigation decision node (ROS 2, Nav2), team not known, season 2026

<!-- source: https://github.com/Spaaaace-yyj/lc_robot_cmd -->
<!-- section: autonomy/decision -->
<!-- about: Early-stage ROS 2 C++ package for sentry navigation decisions, planned as a state machine calling Nav2 for point capture, retreat and chasing. -->

A small C++ ROS 2 package meant to decide where a sentry drives, using a finite state machine that calls Nav2 actions. The README is a design plan with goals and test targets; it reports no finished features or test results. The LC team is not identified further.

[Repository](https://github.com/Spaaaace-yyj/lc_robot_cmd) · C++ · 2026 · license: not stated · last change 2026-01-12

## What you need

- ROS 2 with Nav2 (versions not stated)
- Sentry with two onboard computers: one for navigation, one for auto-aim
- Referee system data (match start, robot health)
- Auto-aim software that can send the target's motion state to the navigation computer

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Spaaaace-yyj/lc_robot_cmd/blob/main/README.md) | Design goals, state machine idea, and two development stages with test targets (Chinese) |
| [`src/`](https://github.com/Spaaaace-yyj/lc_robot_cmd/tree/main/src) | C++ source; individual files were not listed for this note |
| [`include/`](https://github.com/Spaaaace-yyj/lc_robot_cmd/tree/main/include) | C++ headers |
| [`package.xml`](https://github.com/Spaaaace-yyj/lc_robot_cmd/blob/main/package.xml) | ROS package manifest; check here for dependencies |
| [`CMakeLists.txt`](https://github.com/Spaaaace-yyj/lc_robot_cmd/blob/main/CMakeLists.txt) | Build configuration; check here for executable names |

## Good to know

- Planned behaviors: drive from base to the scoring point when the referee system signals match start, and return home when health falls below a threshold. No threshold value is given.
- Planned chase mode: when auto-aim locks a target, stop spinning, face the enemy, and set navigation goals at a fixed distance from it. The distance is not given.
- Stage 1 target: wrap the Nav2 action calls and state switching, then shuttle between points A and B with a pause at B, in simulation and on the real robot.
- Stage 2 target: switch from patrol to chase and then back to patrol or home. The README ties this to the complete-form review requirement.
- Planned data path: the navigation computer sends its messages to the auto-aim computer, which merges the data and writes it to the serial port. Target motion state comes back the other way.
- The author chose a state machine because of limited time and the learning effort, and recommends moving to a behavior tree later.
- The README gives no build steps, launch command, parameters, message definitions, or ROS 2 version. The source code was not reviewed for this note, so how much of the plan is implemented is unknown.
- No license is stated. The repository was created and last changed on the same day, 2026-01-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
