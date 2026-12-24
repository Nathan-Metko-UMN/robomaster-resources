# SentryStateMPC: sentry posture selection by MPC, Python simulation (ECUST Origin, 2026)

<!-- source: https://github.com/ECUST-Origin-Sentry-Team/SentryStateMPC -->
<!-- section: autonomy/decision -->
<!-- about: Python simulation of a 2026 sentry that uses model predictive control to choose attack, defense or move posture, with duel statistics and plots, by ECUST Origin. -->

Python scripts from the East China University of Science and Technology sentry team that choose attack, defense or move posture for a 2026 season sentry using model predictive control. A simulator tests the choices in timed runs or repeated duels. The README describes simulation only, with no robot deployment.

[Repository](https://github.com/ECUST-Origin-Sentry-Team/SentryStateMPC) · Python · Origin (East China University of Science and Technology) · 2026 · license: not stated · last change 2026-02-26

## What you need

- Python (version not stated)
- Python packages are not listed; there is no requirements file

## Build and run

1. Endless run with live plots, restarting when the sentry dies: `python sentry_simulator.py`
2. Fixed 60 s run with plots: `python sentry_simulator.py --time 60`
3. Fixed 60 s run without plots, for batch use: `python sentry_simulator.py --no-viz --time 60`
4. 100 duels, each until the sentry or the enemy dies: `python sentry_simulator.py --duel 100 --seed 0 --no-viz --duel-quiet`
5. 1000 duels with exports: `python sentry_simulator.py --duel 1000 --seed 0 --no-viz --duel-quiet --duel-csv duel_results_1000.csv --duel-plot duel_summary_1000.png`
6. To change the setup, edit `SimConfig` (field size, time step, sensor and lock range, speeds) and `SentryParams` (HP, heat limit, cooling, power limit, switch cooldown).

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/ECUST-Origin-Sentry-Team/SentryStateMPC/blob/main/readme.md) | Model equations, cost terms, simulator commands and parameter meanings (Chinese) |
| [`sentry_simulator.py`](https://github.com/ECUST-Origin-Sentry-Team/SentryStateMPC/blob/main/sentry_simulator.py) | Simulator with live plots, timed and duel modes, CSV and PNG export |
| [`sentry_mpc_detailed.py`](https://github.com/ECUST-Origin-Sentry-Team/SentryStateMPC/blob/main/sentry_mpc_detailed.py) | Not described in the README; by its name, the detailed MPC implementation |
| [`mpc_full_autonomous_test.py`](https://github.com/ECUST-Origin-Sentry-Team/SentryStateMPC/blob/main/mpc_full_autonomous_test.py) | Not described in the README; by its name, a test of fully autonomous MPC decisions |

## Good to know

- The state is posture, HP, barrel heat, time in posture and switch cooldown. The controller simulates the possible actions and picks the lowest total cost. The README does not give the horizon length or the cost weights.
- Modeled posture effects: defense takes 50% damage, other postures 125%. Attack cools the barrel at 3x the base rate, other postures at 0.33x. Defense has a chassis power factor of 0.5.
- A posture can change once every 5 s. After 180 s in one posture it weakens: defense then takes 75% damage and attack cooling drops to 2x. The cost function adds 500 past 180 s.
- Four costs are summed: HP lost (weighted more at low HP), shots missed because of heat, low chassis power when travel is needed, and staying in a posture too long.
- Predictions are simple rules: 200 damage/s if a visible enemy is under 3 m, 50 beyond 8 m, 0 if none is seen. Aim lock means 300 heat/s of fire demand. The README gives no value for 3 to 8 m.
- On a robot, the predictor would need enemy visibility and distance, aim-lock status and distance to the navigation target. The README describes no ROS, referee system or embedded interface.
- The simulator also models barrel lockout above the heat limit, permanent lockout at 100 above it, and a 5 s chassis power cut when buffer energy runs out. The controller cannot see enemy HP.
- The README reports no win rates or other measured results. Duel mode outputs kills, deaths, round length, switch count, posture share, lockout time and average heat, so you must run it yourself.
- No license is stated, so ask the team before reusing the code. Check the posture multipliers and limits against the current rules; the last change was 2026-02-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
