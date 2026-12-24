# rmcs-navigation: sentry navigation and decision system, Alliance (NJUST), 2026

<!-- source: https://github.com/Alliance-Algorithm/rmcs-navigation -->
<!-- section: autonomy/decision -->
<!-- about: Sentry navigation and match decision plugin for the RMCS control system, using Nav2 for path planning and hot-reloadable Lua scripts for decisions; the guide is unfinished. -->

Autonomous navigation and match decision system for a RoboMaster sentry, by the Alliance team (Nanjing University of Science and Technology). It runs as a plugin of the team's RMCS control system, uses ROS Nav2 for path planning, and scripts decisions in Lua. The code covers many match behaviors, but the guide is unfinished.

[Repository](https://github.com/Alliance-Algorithm/rmcs-navigation) · Lua · Alliance (Nanjing University of Science and Technology) · 2026 · license: BSD-2-Clause · last change 2026-12-18

## What you need

- RMCS control system (Alliance-Algorithm/RMCS), which provides the runtime and robot context
- ROS 2 with the Nav2 stack (versions not stated in the README)
- Modern C++ compiler and CMake (versions not stated in the README)
- Lua runtime (version not stated in the README)

## Build and run

1. Set up RMCS first; this package loads into it as a plugin. The README gives no build commands for either.
2. In the RMCS bringup package, create `rmcs_bringup/config/navigation.yaml` and list the component `rmcs::navigation::Navigation -> rmcs_navigation` under `rmcs_executor` (example `update_rate`: 1000.0).
3. In the same file, set the `rmcs_navigation` parameters: `decision` (e.g. `fast-push-output`), `command_vel_name` (`/cmd_vel_smoothed`), `endpoint` (`main`), `enable_goal_topic_forward` (`true`).
4. Start it with `ros2 launch rmcs_bringup rmcs.launch.py robot:=navigation`.
5. To test without a referee system, inject values: `local-context game_stage started`, `local-context robot_health 350`, `local-context robot_bullet 200`.
6. For bench tests, use the `test` endpoint and bind a remote control switch edge to one small task, as in the README example.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/rmcs-navigation/blob/main/README.md) | Architecture, sample configuration, launch command and decision framework (Chinese, unfinished) |
| [`src/cxx/component.cc`](https://github.com/Alliance-Algorithm/rmcs-navigation/blob/main/src/cxx/component.cc) | C++ component source; the component supplies robot and referee state, motion control and the Lua runtime |
| [`src/lua/endpoint/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/src/lua/endpoint) | Decision entry points: `main.lua` for matches, `test.lua` for experiments, plus `mock`, `rmuc`, `train`, `template` and others |
| [`src/lua/intent/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/src/lua/intent) | High-level goals: attack base, outpost or power rune, cruise in several zones, resupply |
| [`src/lua/action.lua`](https://github.com/Alliance-Algorithm/rmcs-navigation/blob/main/src/lua/action.lua) | Action layer that tasks call; it wraps runtime state and the low-level API |
| [`src/lua/blackboard.lua`](https://github.com/Alliance-Algorithm/rmcs-navigation/blob/main/src/lua/blackboard.lua) | Shared match and robot state used by the decision scripts |
| [`src/lua/util/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/src/lua/util) | Scheduler, state machine, edge trigger, clock and math helpers |
| [`config/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/config) | `motion.yaml`, `motion.xml` and `sensor.yaml` |
| [`launch/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/launch) | Launch files: motion, recall, sensor and static |
| [`maps/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/maps) | Map files, including `rmuc.yaml`, `rmul.yaml` and `empty.yaml` |
| [`doc/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/doc) | `adjustment-navigation.md` and the call chain diagram `call-chain.drawio` |
| [`test/`](https://github.com/Alliance-Algorithm/rmcs-navigation/tree/main/test) | Lua tests for the clock, state machine, map, order, scheduler and utilities, plus a C++ scanning test |

## Good to know

- Not standalone: it depends on RMCS for runtime and robot state. A team on another control stack would have to replace the C++ component that feeds Lua.
- Decision layers: an endpoint watches the match and picks an intent, the intent runs tasks in order, tasks call `action`, and `action` calls the low-level `api`. State is shared through `blackboard`.
- Lua scripts support hot reload. Coroutines let a task block, for example until the robot reaches a point, while other tasks keep running.
- An endpoint must expose `blackboard`, `on_init`, `on_tick` (10 Hz) and `on_control` (callback for Nav2 control messages). `on_exit` is optional.
- Fake referee data goes through FIFOs under `/tmp/rmcs-navigation/context/`, so no ROS topic is needed for local tests.
- The README names two decision strategies: `fast-push-output` (rush the outpost) and `kill-robots` (prioritize destroying robots).
- The README ends with a to-do marker. It gives no build steps, dependency versions, sensor models, localization method or measured results.
- Another robot or field will probably need changes in `config/`, `maps/` and `src/lua/map/`. The README does not cover tuning; `doc/adjustment-navigation.md` may, judging by its name (contents not checked).
- License: BSD-2-Clause. Repository created 2025-12-09, last changed 2026-12-18.

## Known problems and fixes

- **How does the sentry recover when localization drifts or is lost?** Relocalization is in a separate repository, Alliance-Algorithm/rmcs-relocation; motion tests on the real robot were still to do. Planned drift checks: odometry covariance, position moving while still, impossible jumps, position outside the field. ([issue 9](https://github.com/Alliance-Algorithm/rmcs-navigation/issues/9))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
