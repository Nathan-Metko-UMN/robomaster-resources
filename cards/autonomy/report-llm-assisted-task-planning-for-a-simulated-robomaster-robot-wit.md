# Report: LLM-assisted task planning for a simulated RoboMaster robot with checked skills (2026)

<!-- source: https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning -->
<!-- section: autonomy/decision -->
<!-- about: Short report on an LLM planner that drives a simulated RoboMaster robot through validated skills, A* navigation and capped failure recovery. -->

A 4-page report, dated September 2026, by a single author with no team named. An LLM turns plain-language requests into checked skill calls for an omnidirectional RoboMaster robot in Webots R2025a with ROS 2 Humble. Simulation only; it is not tied to a competition season or match rules.

[Chinese PDF](https://raw.githubusercontent.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning/main/report.pdf) · [Repo](https://github.com/Jianqu0817/LLM-Assisted-Mobile-Robot-Task-Planning) · 4 pages

## Key points

- The LLM can only call three skills: navigate_to, follow_waypoints and stop. A six-part validator checks plan length, whitelist, JSON schema, workspace, preconditions and retry limits before anything runs, so safety does not rest on the prompt.
- Each skill returns success, a reason and elapsed time. Recovery then picks one of four actions: retry, back up and retry, replan with the LLM, or stop and report. Retry and replan counts are capped.
- The LLM gets only a structured failure summary, never raw laser or GPS data. The author's reasoning: a bare 'failed' hides the cause, while raw sensor data adds uncertainty and risk.
- Results: 5 of 5 normal or recoverable tasks succeeded, 2 of 2 invalid plans were rejected before execution, and 2 of 2 unrecoverable cases stopped safely. Successful tasks averaged 8.65 s with about 0.081 m final position error.
- Admitted bug: the prompt hard-coded a workspace of +/-1.5 m that did not match the real bounds, so the LLM returned empty plans. The fix was to generate the prompt, tool schema and validator limits from one shared definition.
- Position and heading use PID at 20 Hz, because pure proportional control left steady-state error. The reference controller also assumed a 0.26 m wheel radius against 0.06 m in the URDF, so check model constants before tuning.
- A* was changed to add cost near walls, block cells within 0.15 m of obstacles and keep clearance when simplifying paths. Paths grew about 4.6% on average, while minimum clearance rose from about 0.02 m to 0.25-0.30 m.
- Local safety layer: stop for an obstacle within 0.1 m ahead or a gap under 0.3 m, push sideways when side clearance is under 0.30 m, and slow to as little as 25% speed in narrow lanes. Values were hand-tuned.
- The map comes from exact object geometry read from the simulator, because laser mapping was incomplete and unstable. The author says this usually cannot be done on a real robot, which would need SLAM.
- Other limits: the narrow-gap test used artificial scan data, there is no odometry topic, moving obstacles are not handled, and one LLM replanning call can take tens of seconds.

## Where to look

| Pages | Topic |
|---|---|
| 1 | System layers, skill interface, named locations and workspace |
| 1-2 | PID control, speed calibration and wheel radius error |
| 2 | Map generation and A* changes with clearance results |
| 2-3 | Local obstacle, narrow-gap and wall safety rules |
| 3 | LLM prompt, validator and bounded recovery |
| 3-4 | Test platform and results for scenarios A1-A11 |
| 4 | Limitations, next steps and conclusion |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
