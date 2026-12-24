# Code tour: rm_simulator: 2D RMUL 2026 3v3 match simulator, T-DT, Northeastern University

<!-- source: https://github.com/T-DT-Algorithm-2026/rm_simulator -->
<!-- section: strategy/gameplay -->
<!-- about: Python/Pygame 2D simulator of RMUL 2026 3v3 matches for trying tactics alone or over LAN, with economy, revival, pathfinding and a headless server. -->

Python/Pygame top-down simulator for trying 3v3 tactics under RMUL 2026 rules V1.2.0, on a Windows or Linux PC. It has a single-player app, a LAN app and a headless server. The core rules, pathfinding and networking are written and have a test script, but several config keys and rules do not act as documented.

[Repository](https://github.com/T-DT-Algorithm-2026/rm_simulator) · TDT (Northeastern University, China) · 2026 · license: MIT · commit `a95c206` of 2026-01-17 · [README notes](../repos/t-dt-algorithm-2026-rm-simulator.md)

## How it runs

1. `constants.py` reads `config.yaml` once at import and turns it into module constants such as `ROBOT_STATS`, `HIT_RATE` and `GOLD_SCHEDULE`. The map, robot, combat and game state modules import from here.
2. `main.py`: `Game` opens a 1200 x 950 px window (0.1 px per mm plus a 150 px panel) and uses `assets/map.png` if present. `GameRenderer` draws the map, robots and panel.
3. `game_map.py`: `GameMap` fills a 240 x 160 grid of 50 mm cells with terrain and height, from the image or from `_generate_default()`. It answers `can_move_to`, `has_line_of_sight` and zone queries.
4. `game_state.py`: `GameState` creates a hero, infantry and sentry per team. `start_game()` jumps from `PREP` straight to `BATTLE` with 300 s on the clock.
5. `main.py`: a right click calls `Robot.set_move_target()` in `robot.py`, which starts a thread running `JPS.find_path()` from `pathfinding.py` on a 100 mm grid with walls inflated for robot size.
6. `game_state.py`: `GameState.update(dt)` advances the clock, pays gold, calls `Robot.update()` for motion, heat and revival, then handles the control zone, supply zones and the win check.
7. `combat.py`: `CombatSystem.update()` picks a target per robot within 6000 mm and line of sight (manual target first, then hero, infantry, sentry). `process_shot()` rolls the hit rate and applies damage at once.
8. `server.py`: `HeadlessServer` runs the same state and combat code at about 100 Hz, starts when both teams have a player, applies client commands and broadcasts `FULL_STATE` at 30 Hz.
9. `network.py`: messages are JSON with a 4-byte big-endian length prefix over TCP 25565. UDP 25566 handles LAN discovery. `deserialize_game_state()` writes received state into the local `GameState`.

## Read in this order

| File | What is there |
|---|---|
| [`config.yaml`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/config.yaml) | Match time, field size, robot stats, gold, victory points, revival, terrain and colors. Lengths in mm, robot speeds in mm/s, `shoot_speed_limit` in m/s, `shoot_interval` in ms. |
| [`constants.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/constants.py) | Loads the YAML with fallback defaults. Also holds values fixed in code: `can_climb`, `bullet_type`, `shoot_speed_limit`, `INFANTRY_VARIANTS`. |
| [`robot.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/robot.py) | `Robot` base class and `HeroRobot`, `InfantryRobot`, `SentryRobot`: HP, heat, shooting, climbing, revival, path following. |
| [`game_state.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/game_state.py) | `GameState` and `TeamState`: clock, gold, control zone, supply healing, death penalty, winner decision, event log. |
| [`game_map.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/game_map.py) | `GameMap`: image loader, built-in default map, collision, line of sight, zones, spawn points, map drawing. |
| [`combat.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/combat.py) | `CombatSystem` for targeting and damage; `SentryAI` for patrol. A `Bullet` class is defined, but nothing in this file creates one. |
| [`pathfinding.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/pathfinding.py) | `InflatedMap`, `AStar`, `JPS` (the one robots use) and `PathfindingManager`, a thread-pool version with a 0.1 s cooldown. |
| [`main.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/main.py) | Single-player entry: `GameRenderer`, `Game`, mouse and keyboard handling. The middle of `Game` was cut from the source I read. |
| [`network.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/network.py) | `MessageType`, `NetworkMessage`, `ServerDiscovery`, `ServerBroadcaster`, `GameServer`, client and state serialization. The middle part was cut from the source I read. |
| [`server.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/server.py) | `HeadlessServer`: match server without a window. Options `--name` and `--port`. |
| [`main_online.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/main_online.py) | LAN client with a built-in server, according to the README. Its source was not in what I read. |
| [`test_game.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/test_game.py) | 29 tests with a small custom runner. Run `python test_game.py`; the exit code is 1 on failure. |
| [`build.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/build.py) | Writes three PyInstaller spec files and builds the standalone, online and server programs. |
| [`.github/workflows/build.yml`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/a95c2060ebd461cda3614fe45c0e28735b6f26f4/.github/workflows/build.yml) | Runs tests on pushes and pull requests to main. Builds on `v*` tags or manual runs; publishes a release on tags only. |

## To run it on your robot

- Robot stats: edit `robots` in `config.yaml` for hero and sentry HP, heat, speed, fire interval and hit rate. For infantry HP and heat, edit `INFANTRY_VARIANTS` in `constants.py` instead.
- Hit rates in `config.yaml` are flat guesses per robot type: hero 0.7, infantry 0.5, sentry 0.7. Replace them with your own measured rates before drawing tactical conclusions.
- Field: put a 240 x 160 px image at `assets/map.png`. `_color_to_terrain()` in `game_map.py` needs exact gray RGB values: 0 wall, 100 control zone, 150 highland, 200 supply zone. Other colors become ground.
- Check that `assets/map.png` exists in your clone. The README names it, but it is not in the file list I read. Without it, `_generate_default()` in `game_map.py` builds a hard-coded map.
- If the field changes, also update `field` and `spawn_positions` in `config.yaml` (mm) and the sentry patrol points hard-coded in `_init_sentry_ai()` in `server.py`.
- New rules: gold times, comeback gold, victory points and revival times are in `config.yaml`. The 2 s control zone release is hard-coded in `game_state.py`, and the 4.0 s 42 mm rule in `combat.py`.
- Ammo price: the server's `_buy_ammo_for_robot()` and the buy key in `main.py` hard-code 100 rounds of 17 mm or 10 of 42 mm (100 gold on the server). Changing `ammo_exchange` in `config.yaml` does not affect them.
- Team size and robot types are fixed at hero, infantry and sentry. Adding one means editing `RobotType` and the stat tables in `constants.py`, `_init_robots()` in `game_state.py` and the label map in `main.py`.

## Worth reusing

- `AStar`, `JPS` and `InflatedMap` in `pathfinding.py`: grid planner with obstacle inflation and height limits. Needs numpy, `constants.py`, `game_map.py` and a robot object with `can_climb` and `height_level`.
- `GameState` with `CombatSystem`: rules engine that runs without a window. For batch trials, note that `set_move_target()` plans in a thread with a 0.1 s wall-clock cooldown. Needs numpy, Pillow and PyYAML.
- `ServerDiscovery` and `ServerBroadcaster` in `network.py`: UDP LAN discovery using only the Python standard library.
- `NetworkMessage` in `network.py`: small length-prefixed JSON message format, standard library only.
- `GameMap` in `game_map.py`: turns a gray-coded image into terrain and height grids. Needs numpy, Pillow and `constants.py` (PyYAML); Pygame is imported only for drawing.

## Watch out

- Some `config.yaml` keys do nothing. `can_climb`, `bullet_type` and `shoot_speed_limit` are fixed in `constants.py`, although the README says to edit `can_climb`. `INFANTRY_VARIANTS` overrides infantry HP and heat.
- Packaged builds read the `config.yaml` bundled inside the executable (`sys._MEIPASS`), so a copy placed beside the program is ignored. Run from source or rebuild to change settings.
- The README table is out of date: it lists 90% hit rate for all robots and 2 hero shots/s. `config.yaml` has 70/50/70% and a 2000 ms hero interval, which is 0.5 shots/s.
- The sentry never runs out: `can_shoot()` in `robot.py` skips the ammo check for it, so it keeps firing at 0 rounds. Its patrol AI is off by default because `sentry_manual_control` is `true`.
- Supply healing is cut to a whole number each tick. A 350 HP robot heals 1 HP per tick at 60 Hz, about 60 HP/s instead of 87.5, and 0 when a tick is under about 11.4 ms, which the server's 10 ms loop can reach.
- Shots hit instantly with a fixed chance at any range up to 6 m. If shooter and target are at different heights, `has_line_of_sight()` ignores walls. Hero hits do no damage if the enemy hero last fired over 4 s ago.
- Robots can jump. If a new order comes within 0.1 s of the last, or no path is found, the old path stays; at its end `update_movement()` sets the position to the new target. The cancel flag is reset at once, so it stops nothing.
- `server.py` resets only when players leave, not when time or victory points run out. On a forfeit it sets `remaining_time`, but the clock is `game_time`. Either client can pause, and it listens on all network interfaces.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
