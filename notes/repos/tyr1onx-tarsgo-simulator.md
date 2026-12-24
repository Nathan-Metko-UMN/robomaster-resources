# TARS-Go tactical training simulator for RMUL and RMUC (Jilin University, season 2026)

<!-- source: https://github.com/Tyr1onX/tarsgo-simulator -->
<!-- section: strategy/operator-training -->
<!-- about: Python/Pygame desktop game from TARS-Go for teaching match tactics, with partial RMUL 2026, RMUC 2026 V1.4.0 and early RMUC 2027 rules and simplified direct damage. -->

Single-player Python/Pygame desktop game by the TARS-Go team for teaching new members tactics. The player commands robots against simple AI opponents in a 2v2 infantry sandbox, RMUL 2026, RMUC 2026 Regional V1.4.0 and an early RMUC 2027 scene. All official-rule scenes are partial and experimental.

[Repository](https://github.com/Tyr1onX/tarsgo-simulator) · Python · TARS Go (Jilin University) · 2026 · license: MIT · last change 2026-11-23

## What you need

- Python 3.11 or newer
- Pygame (installed from `requirements.txt`)
- Windows (first target platform) or macOS desktop
- No robot hardware is needed

## Build and run

1. Create the environment: `python -m venv .venv`
2. Activate it: `source .venv/bin/activate` on macOS, or `.venv\Scripts\Activate.ps1` in Windows PowerShell
3. Install dependencies: `python -m pip install -r requirements.txt`
4. Start the program: `python run_game.py`
5. RMUL 2026 scene: `python run_game.py --scenario configs/scenarios/rmul-2026-rules-lab.yaml`
6. RMUC 2026 scene: `python run_game.py --scenario configs/scenarios/rmuc-2026-region-rules-lab.yaml`
7. RMUC 2027 scene: `python run_game.py --scenario configs/scenarios/rmuc-2027-region-rules-lab.yaml`
8. Controls (RMUC 2026): left click or drag selects, right click moves, `E` local ammo, `F` remote ammo, `G` Energy Unit, `1`-`4` Tech Core, `Enter` confirm, `Q`/`W` D4 core, `D` debug view, `R` restart, `Esc` quit

## Where things are

| Path | What is there |
|---|---|
| [`run_game.py`](https://github.com/Tyr1onX/tarsgo-simulator/blob/main/run_game.py) | Entry point; takes `--scenario` with a YAML file |
| `src/tarsgo_simulator/core/` | Simulation and rule logic, independent of Pygame |
| `src/tarsgo_simulator/desktop/` | Pygame window, input and rendering |
| `configs/rules/` | Season and match rules in YAML |
| `configs/teams/` | Robot parameters per team in YAML |
| `configs/scenarios/` | Scene files passed to `--scenario` |
| `docs/rules/architecture.md` | How separate rule sets coexist |
| `docs/rules/rmuc-2026-v1.4.0.md` | Summary of the RMUC 2026 Regional rules used |
| `docs/rules/rmuc-2026-gap.md` | RMUC 2026 gap analysis |
| `docs/rules/rmul-2026-gap.md` | RMUL 2026 gap analysis |
| `docs/upstream-audit.md` | Code audit of the T-DT `rm_simulator` project at a fixed commit |
| [`tests/`](https://github.com/Tyr1onX/tarsgo-simulator/tree/main/tests) | Automated tests |

## Good to know

- Robots fire automatically when in range with a clear line of sight. In the 2026 scenes damage is direct, with no projectile flight or armor plate hit detection. RMUC 2026 uses 20 damage per 17 mm shot and 200 per 42 mm shot. It is not a tool for testing auto-aim or trajectory.
- In the 2026 scenes, barrel heat and chassis power settle at 10 Hz. A moving chassis is assumed to draw 5 W above its limit; an empty 60 J buffer stops movement for 5 s. This is a rules demonstration, not a motor or supercapacitor model.
- The RMUC 2026 scene covers economy, ammo purchase, experience levels, Tech Core D1-D4, terrain and fortress buffs, and drone air support. In the README, some lists of missing features are older than others, so check the gap document.
- Still missing in RMUC 2026: power rune, physical radar station and laser geometry, real base armor geometry, terrain physics, muzzle speed, and the 42 mm shielding and overfire cases.
- RMUC uses the official 28,000 x 15,000 mm field and RMUL a 12 m x 8 m field. Many zone shapes are approximations, and robot spawn points are not official.
- The RMUC 2027 scene follows rules V1.0.0: ground lineup, territory control, sentry projectiles against outpost and base, and result order. Air, dart and radar systems are only listed in the roster. Seeded replay without a window is available.
- The 2v2 infantry sandbox uses invented parameters, not official rules or real TARS-Go robot data, and has no economy, heat or power buffer. In the RMUL scene the AI does not buy ammo or actively manage heat or power.
- Rules, team parameters and scenes are YAML files, so start in `configs/` to adapt it. The program is local only: no network play, web or mobile version. The README is mainly in Chinese.
- MIT license; see also `THIRD_PARTY_NOTICES.md`. The README says no upstream T-DT code or assets were copied. GitHub Actions attempts Windows `.exe` and macOS `.app` builds as workflow artifacts; they are unsigned.

## Known problems and fixes

- **How much of the RMUC 2026 V1.4.0 rulebook does the simulator really cover?** Author's audit of 38 units (before later fixes): rule logic 1 complete, 26 partial, 5 missing; the rest out of scope or not applicable. Matrix: docs/rules/rmuc-2026-v1.4.0-coverage.md. Do not treat results as official. ([issue 85](https://github.com/Tyr1onX/tarsgo-simulator/issues/85))
- **Are the simulator's firing intervals (17mm 0.05 s, 42mm 0.50 s) official RMUC 2026 values?** No. V1.4.0 defines no general interval between shots. Both values come from lab_projectile_physics.simulator_approximation and are simulation assumptions only. ([issue 85](https://github.com/Tyr1onX/tarsgo-simulator/issues/85))
- **Does the RMUC 2026 field model include high ground, roads, tunnels and slopes?** Not as of PR #89. The field is a flat 28 x 15 m plane with base and outpost footprints. The manual lacks full position data for inner modules, so paths and sight lines may cross terrain that is not modelled. Gaps are in the field YAML deferred list. ([issue 85](https://github.com/Tyr1onX/tarsgo-simulator/issues/85))
- **How exact are RFID and zone detection in the 2026 mode?** Approximate. A card read fires on entering the zone drawn in Figure 5-23; card edges, dead zones and read delay are not modelled. Zones are checked at the end position of each tick, so a fast robot crossing a zone within one tick is missed. ([issue 85](https://github.com/Tyr1onX/tarsgo-simulator/issues/85))
- **What works in the RMUC 2027 V1.0.0 mode, and what is missing?** Done: legal ground lineup (heavy x1, infantry x2, sentry x1), territory control, outpost and base combat, control degree and winner settlement (PRs #106, #108, #109, #110). P3 and later, including economy and exchange, were not started. ([issue 103](https://github.com/Tyr1onX/tarsgo-simulator/issues/103))
- **How is an RMUC 2027 V1.0.0 match decided, compared with 2026?** Per the issue, citing 5.8: base destruction settles it at once. At 420 s compare total control degree, then team attack damage, then total remaining HP, then draw. Do not reuse the 2026 check of base HP first. ([issue 107](https://github.com/Tyr1onX/tarsgo-simulator/issues/107))
- **Which 2027 base and outpost values does the simulator use?** Base 10000 HP, outpost 1000 HP. An outpost is rebuilt at 500 HP only when full control changes sides. The base has 100% defense against attack damage while its team fully controls its own outpost territory. ([issue 107](https://github.com/Tyr1onX/tarsgo-simulator/issues/107))
- **Why could a match replay differ after reset() even with a fixed AI seed?** The energy mechanism and outpost used an increasing generation counter as random input. PR #102 added an explicit seed plus headless record and verify commands. A 420 s, 60 Hz match with seed 42 then matched at all 25,201 checkpoints. ([issue 103](https://github.com/Tyr1onX/tarsgo-simulator/issues/103))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
