# Artinx Simulator: 2D RMUC 2026 match simulator for sentry tactics, ARTINX (SUSTech)

<!-- source: https://github.com/SnowStain/Artinx_Simulator_for_RM26UC -->
<!-- section: autonomy/simulation -->
<!-- about: Python 2D simulator of full RMUC 2026 matches by ARTINX (SUSTech), with behavior tree robots, referee rules and map and behavior editors for testing sentry tactics. -->

Top-down 2D Python simulator of a full red versus blue RMUC 2026 match, made to test sentry decisions and team tactics. Hero, engineer, infantry and sentry units run behavior trees under simulated referee rules; the sentry ranks 15 decisions. Matches can be saved and reloaded. The author says its practical value is still unproven.

[Repository](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC) · Python · ARTINX (Southern University of Science and Technology) · 2026 · license: not stated · last change 2026-04-19

## What you need

- Windows PC (setup scripts are .bat files; no Linux or macOS steps given)
- Python 3.12 or 3.13
- pygame-ce
- NumPy (map channels are stored as .npy files)
- moderngl and glcontext (in requirements.txt)
- MSVC Build Tools, only if moderngl or glcontext has no wheel for your Python version

## Build and run

1. Run `setup_windows_env.bat 3.13` (or `3.12`, or the full path to a python.exe). It deletes any old `.venv`, rebuilds it and installs all dependencies.
2. Manual alternative: `py -3.13 -m venv .venv`, then `.venv\Scripts\python.exe -m pip install -r requirements.txt`.
3. Start the simulator with `.venv\Scripts\python.exe simulator.py` or double-click `start.bat`. Do not use the global `python` or `pip`.
4. In a match: P pauses or resumes, F5 saves, F9 loads. Click a unit card to see its path, next 3 likely decisions and decision weights.
5. Edit facilities, terrain grid and map presets with `.venv\Scripts\python.exe terrain_editor.py` or `start_terrain_editor.bat`.
6. Edit decision conditions, time windows and task areas with `start_behavior_editor.bat`. Results are saved as `behavior_presets/*.json`.
7. Export the 3D map with `.venv\Scripts\python.exe build_robot_venue_map_asset.py --input maps/basicMap/map.json`, or press Ctrl+E in the terrain editor.

## Where things are

| Path | What is there |
|---|---|
| [`simulator.py`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/blob/main/simulator.py) | Main program entry point |
| `control/ai_controller.py` | Robot AI: decisions, navigation targets and decision output for the display |
| `control/behavior_trees/` | One BehaviorTree.CPP-style XML file each for sentry, infantry, hero and engineer |
| `rules/rules_engine.py` | Shooting, ammo, barrel heat and resupply rules; the folder also covers respawn, economy and power rune |
| `core/game_engine.py` | Match engine; the folder also holds configuration and the main loop |
| [`physics/`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/tree/main/physics) | Movement, collision and terrain transitions |
| [`map/`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/tree/main/map) | Map manager, facilities, path search and grid |
| [`rendering/`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/tree/main/rendering) | Match display, unit detail panel, sidebar and terrain overview |
| [`behavior_editor.py`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/blob/main/behavior_editor.py) | Separate editor for behavior tree conditions and task areas |
| [`terrain_editor.py`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/blob/main/terrain_editor.py) | Separate editor for terrain, facilities and map presets |
| [`CommonSetting.json`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/blob/main/CommonSetting.json) | Local settings that override `config.json` |
| [`examples/`](https://github.com/SnowStain/Artinx_Simulator_for_RM26UC/tree/main/examples) | Samples for navigation obstacle queries and incremental facility rebuilds |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- `CommonSetting.json` overrides `config.json`, and many AI and rule tuning values live there. Check it first when behavior does not match the code defaults.
- The map is a 0.05 m grid with separate layers for height, terrain type, movement blocking and vision blocking. Navigation tries a straight line first, then A* search, and splits the route into small waypoints.
- Line of sight uses Bresenham ray casting on the grid. Auto-aim range defaults to 8 m, with penalties for movement, spinning and distance.
- Rules modeled include 17 mm and 42 mm ammo, barrel heat, power and cooling modes, coins, resupply, respawn, ore exchange, power rune, terrain buffs and radar station marks. A hero without ammo cannot fire or lob shot.
- The README does not describe a drone or dart unit, a link to real robot code, or any comparison with real matches. Treat results as tactical estimates.
- The XML trees follow ROS2 / BehaviorTree.CPP style, but the README does not say they run unchanged on a real sentry.
- `simulator_3d.py` and `start_3d_simulator.bat` are in the file list, but the README does not explain them. `SIMULATOR_README.md` was not reviewed for this note.
- Built by vibe coding (AI-generated code) according to the author. Created 2026-03-27, last changed 2026-04-19. The README is in Chinese, as are the decision labels it lists.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
