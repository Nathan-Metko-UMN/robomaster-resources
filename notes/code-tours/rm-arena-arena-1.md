# Code tour: Arena-1: RMUC match simulator for Python strategy agents, seasons 2027 and 2026

<!-- source: https://github.com/RM-Arena/Arena-1 -->
<!-- section: autonomy/simulation -->
<!-- about: PC simulator for RMUC 2027 and 2026 matches where Python strategies control the robots, with a Rust physics engine, browser viewer, replays and practice tools. -->

A PC match simulator, not robot firmware. A Rust engine using Rapier physics runs RMUC 2027 (5v5, default) or RMUC 2026 (6v6). Python strategies implement `act(obs, state)`. A FastAPI server and React viewer show matches and let a person drive. The README calls it Beta, `v0.8.0-beta.2`.

[Repository](https://github.com/RM-Arena/Arena-1) · 2027 · license: Source-available, non-commercial learning use only · commit `e70c1f0` of 2026-10-29 · [README notes](../repos/rm-arena-arena-1.md)

## How it runs

1. Setup: the README runs `python scripts/project.py setup`, then `python scripts/project.py run`. It needs Python, uv, Node.js, Bun and Rust. Normal users can download the desktop app instead.
2. Server: `serve()` in `rmuc_arena/server.py` starts uvicorn on 127.0.0.1:8765. `ArenaService` opens the data store, creates `referee.token` if it is missing and builds a 420 s preview `Match`.
3. Request: `StartRequest` in `rmuc_arena/server.py` takes red and blue strategies, seed, duration (1 to 420 s), map (`rmuc2027` or `rmuc2026`), lineups and `save_mp4`. With no strategies named, `DEFAULT_PAIRS` supplies them.
4. Engine: `simulation/src/main.rs` reads one JSON request per stdin line and answers on stdout. Ops are `config`, `init`, `step`, `snapshot`, `observations`, `observation`, `digest` and `finish`.
5. Observe: the `observations` op in `simulation/src/main.rs` returns a header of `controlled_ids`, then one raw line per policy. `simulation/src/vision.rs` tests whether a point is in a robot's camera view.
6. Decide: a policy such as `scripts/robot_policy_2027.py` builds a `Context`, calls `decide()` for each controlled robot, and returns commands keyed by slot plus its new `state`.
7. Check: `validate_actions()` in `rmuc_arena/action_protocol.py` rejects unknown fields, robots the policy does not own, and any robot action over 1 KiB. The error text gives 16 KiB as the team limit.
8. Rules: engine modules apply the actions. `simulation/src/pickup.rs` runs energy unit grabs, `simulation/src/structures.rs` armor plate geometry, and `simulation/src/penalties.rs` cards and overspeed locks.
9. Display: `rmuc_arena/server.py` sends snapshots to the browser up to 20 times a second and sends static data once per match. `frontend/src/main.tsx` mounts the React app that draws them.
10. Batch: `uv run --locked python -m rmuc_arena run --games 8 --workers 2 --trusted-local --output replays/demo` runs games from the command line. `python -m rmuc_arena env --num-envs 4 --compact` starts the reinforcement learning environment.

## Read in this order

| File | What is there |
|---|---|
| [`docs/agent_guides/en/`](https://github.com/RM-Arena/Arena-1/tree/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/docs/agent_guides/en) | English strategy guides, with a `2027/` subfolder. Start here. Contents were not checked for this tour. |
| [`scripts/robot_policy_2027.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/scripts/robot_policy_2027.py) | 2027 baseline policy for heavy robot, infantry, sentry and drone. Best example of `act(obs, state)`. |
| [`scripts/robot_preset_template.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/scripts/robot_preset_template.py) | Shorter single-robot policy for the 2026 roles: hero, engineer, infantry and drone. |
| [`scripts/robot_cards_2027.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/scripts/robot_cards_2027.py) | Chinese strategy cards: phases, rules, strengths and weaknesses of each 2027 preset. |
| [`rmuc_arena/action_protocol.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/rmuc_arena/action_protocol.py) | `ACTION_FIELDS`: every command field a strategy or human pilot may send, plus size checks. |
| [`rmuc_arena/server.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/rmuc_arena/server.py) | FastAPI server: match control, pilot input, submissions, training sessions, replays and video export. |
| [`rmuc_arena/author_client.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/rmuc_arena/author_client.py) | Command-line practice client copied into strategy workspaces: `status`, `test`, `results`, `replay`, `submit`. |
| [`simulation/src/main.rs`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/simulation/src/main.rs) | Engine process: JSON lines over stdin and stdout. |
| [`simulation/src/`](https://github.com/RM-Arena/Arena-1/tree/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/simulation/src) | Rust engine, 23 files. Also read for this tour: `penalties.rs`, `pickup.rs`, `structures.rs`, `vision.rs` and `training_scenario.rs`. |
| [`config/`](https://github.com/RM-Arena/Arena-1/tree/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/config) | Holds `rules.json`: maps, robot specs and rulebook limits. The file itself was not shown. |
| [`scripts/robot_designs.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/scripts/robot_designs.py) | 2026 robot hardware numbers: mass, wheels, suspension, legs, arms and battery. |
| [`scripts/robot_designs_2027.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/scripts/robot_designs_2027.py) | 2027 models 2711 to 2772, plus `DEFAULT_LINEUP_2027`. Ground robots derive from 2026 designs; the drone hangars are defined from scratch. |
| [`scripts/robot_compliance.py`](https://github.com/RM-Arena/Arena-1/blob/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/scripts/robot_compliance.py) | Checks each design against the 2026 and 2027 construction limits, with Chinese and English messages. |
| [`frontend/src/`](https://github.com/RM-Arena/Arena-1/tree/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/frontend/src) | React and three.js viewer. `aiming.ts` handles pilot target lock, `robotRig.ts` leg animation, `DeckBuilder.tsx` lineups. |
| [`experiments/sol_max_2027/`](https://github.com/RM-Arena/Arena-1/tree/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/experiments/sol_max_2027) | Experimental 2027 work, including the power rune shooting code in `rune_control.py`. |
| [`legacy/v2/`](https://github.com/RM-Arena/Arena-1/tree/e70c1f010edfd5d2b4454c6d5a21bee71c0baba4/legacy/v2) | Older engine with a simpler rule set and 7 robots per side. Reference only. |

## To run it on your robot

- This code does not run on a robot. To model your own, add a design in `scripts/robot_designs_2027.py`: `bare_mass_kg`, `chassis_size_m`, `wheel_radius_m`, `chassis_type`, `muzzle_speed_mps`, turret rates and battery.
- The engine takes designs from its own config: `simulation/src/training_scenario.rs` reads `config().robot_designs`. A Python design edit must reach that config first. The script that writes it was not shown.
- New ground models need their own `construction_inspection` record. `BUILTIN_2027_GROUND_MODELS` in `scripts/robot_compliance.py` covers only the built-in ones, and its comment says not to use it for new hardware.
- Each design names a GLB file in `asset`. `assets/blender/robot_specs.py` builds the 2026 meshes and hands 2027 designs to `season2027_robot()`, which a comment places in `season2027.py`. `RMUC_ROBOTS` limits which slots are built.
- Change the default 2027 team in `DEFAULT_LINEUP_2027` in `scripts/robot_designs_2027.py`: slot 1 is 2711, slot 3 is 2731, slot 4 is 2732, slot 6 is 2761 and slot 7 is 2771.
- Tune the baseline policy at the top of `scripts/robot_policy_2027.py`: `TACTIC`, `EVADE_RANGE` (2.2 to 3.2 m), `SPIN_RANGE_M` (8.0 m) and `SUPERCAP_RESERVE_J` (250 J).
- Ground camera view comes from `ground_camera_fov_deg` in the engine settings. `simulation/src/vision.rs` falls back to 100 degrees horizontal and 70 degrees vertical.
- The server port is the `port` argument of `serve()` in `rmuc_arena/server.py` (8765). If you change it, also change the proxy target in `frontend/vite.config.ts`; the dev server uses port 5173.

## Worth reusing

- `simulation/src/main.rs`: a line-based JSON protocol for driving the engine from another language. Depends on the `rmuc_sim` crate and `serde_json`.
- `scripts/robot_compliance.py`: 2027 limits for mass, size, battery, armor and launcher as Python data, with manual page numbers. Standard library only in the part shown.
- `unstick()` and `give_way()` in `scripts/robot_policy_2027.py`: stuck recovery and teammate avoidance. `unstick()` needs `wrap()` and `distance()` from the same file and a `memory` dict kept between calls.
- `rune_solution()` in `experiments/sol_max_2027/rune_control.py`: power rune lead with air drag. Needs `_motion_solution`, `_rotate` and `muzzle_speed`, which the file does not define.
- `pickPlate()` and `plateExposure()` in `frontend/src/aiming.ts`: armor plate choice by angle and visible area, with lock retention. `plateExposure()` needs the `Arena` type and `terrainHeight`.
- `outpost_overlap()` in `simulation/src/structures.rs`: drone collision with the outpost tower and its rotating armor. Depends on the engine's `Base` type.

## Watch out

- License: the README forbids commercial use and allows non-commercial learning only. Read `LICENSE` and `THIRD_PARTY_NOTICES.md` before copying code or assets.
- `--trusted-local` is meant for strategies you trust. The server's default `sandbox` value is `docker`. The README points to the development guide for isolated runs.
- Robot numbers are design choices, not measurements. `scripts/robot_designs_2027.py` says drone impact thresholds are simulation assumptions because the manual lists them as TBD.
- A design marked legal is not a passed inspection. `scripts/robot_compliance.py` lists gloss, edge radii, EMI, drop tests, mount force tests and referee wiring as not checked.
- `act()` in `scripts/robot_policy_2027.py` catches any exception raised while deciding for a robot and sends an empty action without logging it. A bug in your edits can look like a robot standing still.
- The two seasons differ in roles. 2027 merges hero and engineer into a heavy robot and adds a sentry, so check the season before reusing a 2026 policy.
- Do not add strategies to `examples/`. The README sends new and updated ones to the separate RM-Arena/Arena-Strategies repository.
- This tour is based on 29 of 118 text files, some cut short. `rmuc_arena/engine.py`, `simulation/src/lib.rs`, `physics.rs`, the strategy `sdk` and `config/rules.json` were not shown.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
