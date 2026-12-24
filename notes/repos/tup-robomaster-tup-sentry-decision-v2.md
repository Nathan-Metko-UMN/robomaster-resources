# TUP Sentry Decision V2: ROS 2 weighted decision node (Shenyang Aerospace University, 2024)

<!-- source: https://github.com/tup-robomaster/TUP-Sentry-Decision-V2 -->
<!-- section: autonomy/decision -->
<!-- about: C++ ROS 2 node that picks a sentry's next actions from weighted predefined decisions, using UART game state and tf2 position; the README explains the logic but not how to build it. -->

A C++ ROS 2 node from team TUP that chooses what a sentry does during a match. Each loop it reads game state over UART and robot position from tf2, picks a predefined decision by weight, and runs its actions in order from a queue. The README covers only the logic, so completeness is unclear.

[Repository](https://github.com/tup-robomaster/TUP-Sentry-Decision-V2) · C++ · TUP (Shenyang Aerospace University) · 2024 · license: GPL-3.0 · last change 2024-05-17

## What you need

- ROS 2 with the C++ client library rclcpp (distribution not stated)
- tf2, with a transform available between `base_link` and `map`
- A source of UART messages carrying the game state
- Predefined waypoints and predefined decisions for the field

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/TUP-Sentry-Decision-V2/blob/main/README.md) | Chinese description of the decision loop, step by step; no setup instructions |
| [`src/`](https://github.com/tup-robomaster/TUP-Sentry-Decision-V2/tree/main/src) | Source code; the only code folder at the top level |
| [`LICENSE`](https://github.com/tup-robomaster/TUP-Sentry-Decision-V2/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- The README gives no build steps, launch command, ROS 2 version, dependency list or configuration format. Expect to work these out from `src/`.
- The loop runs at a fixed rate set by `local_rate_`. If no UART message is available, or the match is not in its started stage, it logs a warning and skips that cycle.
- The current waypoint is found from the distance between the robot and each predefined waypoint. Position and waypoint ID are stored on a shared blackboard that `makeDecision()` reads.
- A decision is a list of actions. When no task is running, all actions of the chosen decision are added to a queue and executed in order; completed and canceled tasks are handled separately.
- It may switch decisions when the current one outweighs the previous one, when the current task failed or was canceled, or when it succeeded and the node is waiting on task completion.
- Localization is not described as part of this node: it needs another source for the `base_link` to `map` transform. Another robot would also need matching UART data and its own waypoints and decisions.
- The README reports no test or match results and lists no known problems.
- Licensed under GPL-3.0: distributed versions that include this code must also be offered under GPL-3.0 with source.
- The repository was created 2024-03-06 and last changed 2024-05-17.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
