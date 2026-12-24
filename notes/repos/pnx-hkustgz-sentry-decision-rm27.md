# sentry_decision_RM27: sentry decision module, PnX (HKUST Guangzhou), season 2027

<!-- source: https://github.com/PnX-HKUSTGZ/sentry_decision_RM27 -->
<!-- section: autonomy/decision -->
<!-- about: PnX (HKUST Guangzhou) 2027 sentry decision module on ROS 2 Jazzy and BehaviorTree.CPP v4, with Docker setup, local referee simulation and web panel. -->

Decision software for the 2027 sentry by PnX (HKUST Guangzhou). It merges referee system, perception and navigation data, then outputs navigation goals, a TaskState and resource exchange commands. It is a rewrite of the team's older sentry_DecisionMaking repository and appears to be still in development.

[Repository](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27) · C++ · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2027 · license: not stated · last change 2026-12-08 · **[Code tour](../code-tours/pnx-hkustgz-sentry-decision-rm27.md)**

## What you need

- Ubuntu 24.04 with ROS 2 Jazzy as the target system
- Docker for building and testing on any other host system
- colcon and ament_cmake
- BehaviorTree.CPP v4
- rclcpp
- rosbridge (for the web panel)
- yaml-cpp
- Optional: X11 display access for RViz or Gazebo windows

## Build and run

1. Build the image once, from the repository root: `docker build -f docker/Dockerfile -t sentry_decision_rm27:jazzy .`
2. Build the workspace: `docker run --rm -v "$PWD":/ws -w /ws --entrypoint /ws/docker/entrypoint.sh sentry_decision_rm27:jazzy build`
3. Build and run the tests: use the same `docker run` command with `test` in place of `build` at the end.
4. Try the local simulation (referee, Task layer, web panel): `tools/demo.sh --build` the first time, then `tools/demo.sh`.
5. Run the simulation without the web panel or any windows: `tools/demo.sh --headless`
6. Simulate with the real navigation container: `tools/demo.sh --with-nav`, optionally adding `--nav-viz` or `--gazebo`. If windows do not appear, run `xhost +SI:localuser:root`.
7. Run the node on live ROS topics: in the container, `source /ws/.docker-build/install/setup.bash`, then `ros2 run sentry_decision_bringup task_node`. The README has the full `docker run` line.

## Where things are

| Path | What is there |
|---|---|
| `docs/OVERVIEW.md` | Project overview and design ideas; the README says to read this first |
| `docs/ARCHITECTURE.md` | Technical architecture, treated as the single source of truth |
| `docs/USAGE.md` | Command reference and parameters for each entry point |
| `docs/SIMULATION.md` | Simulation, scenario scripts, web panel and field calibration |
| `docs/INTERFACES.md` | Interface contract between auto-aim and the decision module |
| `docs/BELIEF.md` | WorldState field dictionary and rules for when a value is valid |
| [`config/`](https://github.com/PnX-HKUSTGZ/sentry_decision_RM27/tree/main/config) | External parameters: profiles, maps, policies and simulation settings |
| `src/sentry_decision_core/` | Data contracts, belief state, arbitration and logging |
| `src/sentry_decision_io/` | ROS input/output adapters and decision state publishing |
| `src/sentry_decision_sim/` | Referee simulation, scenario scripts and fake navigation |
| `src/sentry_decision_bringup/` | task_node, configuration loading and launch files |
| `docs/ROADMAP.md` | Development phases, their order and acceptance criteria |

## Good to know

- No license is granted yet: the README lists it as undecided. Ask the team before reusing code.
- The README gives no match results, test results or statement of which features are finished. Check docs/ROADMAP.md and docs/CHANGELOG.md for status.
- This module only makes decisions. Navigation and auto-aim are separate software that you must supply and connect.
- The local simulation includes a referee and fake navigation, so the decision logic can be tried without a robot.
- The `--with-nav` mode depends on a second repository for navigation. The README does not link to it or explain its setup.
- The layered design follows the decision package of another project, navi_minco_bit (`src/decision`).
- To adapt it, start with the profiles, maps and policies in config/ and the message packages `sentry_interfaces` and `sentry_decision_msgs`. The README does not give a porting guide.
- The README does not state onboard computer requirements or how to start the node automatically on a robot.
- The README is in Chinese. This note is based on the README and top-level file list; the linked docs and source code were not read.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
