# RMUC-OfflineRL (sihp3285-cell): radar-station policy that directs the sentry, RMUC 2027

<!-- source: https://github.com/sihp3285-cell/RMUC-OfflineRL -->
<!-- section: autonomy/learning -->
<!-- about: Python reinforcement-learning project for RMUC 2027 in which a radar-station policy sends movement coordinates to the sentry, with training, protocol decoding and simulated match evaluation. -->

Python project in which a radar-side policy outputs continuous map coordinates and the sentry's lower-level control carries them out. It covers training, targeted validation and full-match simulation, plus offline training on public 2026 match logs. The README names no team and reports no use on a real robot.

[Repository](https://github.com/sihp3285-cell/RMUC-OfflineRL) · Python · 2027 · license: MIT (code only; match data is under DJI RoboMaster terms) · last change 2026-12-14

## What you need

- Python 3.10 or 3.11 for the project and its tests
- Packages in `requirements.txt`
- PyTorch build matching your GPU driver, installed first in the virtual environment if you want GPU
- Arena simulation engine, needed for full-match evaluation
- Demonstration data, model checkpoints and evaluation records, depending on the entry point
- Only the Python 3 standard library for the replay check

## Build and run

1. From the repository root, create an environment: `python3.11 -m venv .venv`, then `source .venv/bin/activate`.
2. For GPU use, install the matching PyTorch build first. Then run `python -m pip install -r requirements.txt` and `python -m pip check`.
3. Run the protocol test: `python -m unittest discover -s tests -p 'test_protocol27.py'`. It should end with `OK`.
4. Run the task tests as separate processes: `python -m unittest discover -s tests/goal_contract7`, then `python -m unittest discover -s tests/recovery_supervisor7`.
5. Check input wiring without a full match: `PYTHONPATH=. python rm_runs/sentryweave_paired_arena_20261124/run.py --smoke`.
6. Optional replay check: `python3 skills/replay-audit/scripts/check.py <replay.json>`. `issues=0` means x and y array lengths match the declared frame count.
7. For training, follow `docs/TRAINING_SOP.md`. Entry points are `rm_rl/goal_contract7/run.py`, `scripts/arena/train_recovery_online.py` (recovery PPO) and `scripts/run_all.sh` (offline training on 2026 logs).

## Where things are

| Path | What is there |
|---|---|
| [`AGENTS.md`](https://github.com/sihp3285-cell/RMUC-OfflineRL/blob/main/AGENTS.md) | Repository conventions; the README tells new developers to read it |
| [`HANDOVER_2026-12-14.md`](https://github.com/sihp3285-cell/RMUC-OfflineRL/blob/main/HANDOVER_2026-12-14.md) | Latest dated handover note |
| `docs/TRAINING_SOP.md` | Training procedure |
| `docs/RADAR_8192_REPAIR_INPUT_AUDIT_20261124.md` | Item-by-item check of baseline inputs against the communication protocol |
| `rm_rl/goal_contract7/run.py` | Continuous-coordinate training and curriculum continuation |
| `rm_rl/waypoint/protocol27.py` | 2027 telemetry protocol decoding |
| `rm_rl/recovery_supervisor7/run.py` | Full-match runner for the current baseline |
| `rm_rl/radar_stability/runtime.py` | Local entry point for the stable version |
| `rm_runs/sentryweave_paired_arena_20261124/plan.json` | Authoritative list of baseline weights and configuration |
| `rm_runs/radar_baseline_benchmark_20261124/REPORT.md` | Measured timing and disconnection report |
| `scripts/arena/` | Recovery training, motion and stop validation, benchmarks |
| [`tests/`](https://github.com/sihp3285-cell/RMUC-OfflineRL/tree/main/tests) | Protocol and task regression tests |

## Good to know

- The current baseline, called "8192 + repair", combines a frozen 334-dimension chase network, a 366-dimension recovery network and rule-based scheduling. Rules handle resupply confirmation and the return to position.
- The stable version keeps the baseline weights and adds first-tick scheduling, degraded operation on link problems, no-progress detection and expiry of old targets.
- The GitHub release has its own README at commit `aa12900`, with two standalone run entry points, example checkpoint paths and regression tests. Compare it with the main branch before starting.
- The README gives no win rates, latency or other results; it links to reports instead. Those reports were not read for this note.
- Full experiments need matching data, runtimes and weights. The README does not say where to get the Arena engine or checkpoints, so confirm they are available before planning work.
- The sample replay named in the README, `viz/replays/aux_noair_demo.json`, is not in Git. Supply your own JSON file in the same format.
- Test modules that depend on different Arena runtime versions must run in separate Python processes. Training and evaluation should each use their own run directory.
- The GitHub description (161-dimension tactical policy trained on public match logs) differs from the README, which now centers on 2027 radar coordinate decisions.
- Derived from Harkerbest/RMUC-OfflineRL (MIT). GitHub reports this fork's license as NOASSERTION, and match data copyright belongs to DJI / the RoboMaster organizing committee. Read `LICENSE` and `THIRD_PARTY_NOTICES.md`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
