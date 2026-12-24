# rm_simulator: 2D RMUL 2026 3v3 match simulator, TDT (Northeastern University, China)

<!-- source: https://github.com/T-DT-Algorithm-2026/rm_simulator -->
<!-- section: strategy/gameplay -->
<!-- about: 2D Pygame simulator from T-DT for trying RMUL 2026 3v3 tactics, single-player or over LAN, with robot stats and rules editable in a YAML file. -->

A Pygame top-down tactics simulator for the RMUL 2026 3v3 match, by T-DT. Each side has a hero, an infantry and a sentry, commanded like units in a real-time strategy game. It covers victory points, economy, revival and sentry AI, with single-player and LAN versions. It does not run on a robot.

[Repository](https://github.com/T-DT-Algorithm-2026/rm_simulator) · Python · TDT (Northeastern University, China) · 2026 · license: MIT · last change 2026-01-17 · **[Code tour](../code-tours/t-dt-algorithm-2026-rm-simulator.md)**

## What you need

- Windows or Linux PC for the prebuilt executables (no dependencies to install)
- Python 3.11 to run from source (conda environment suggested)
- Python packages in `requirements.txt`
- PyInstaller, only to build executables
- For online play: two PCs on one LAN, or a server both can reach
- Open ports for online play: TCP 25565 (game) and UDP 25566 (discovery)

## Build and run

1. Quickest start: download `rm_simulator-windows.exe` or `rm_simulator-linux` from the Releases page. The LAN version is `rm_simulator_online-windows.exe` or `rm_simulator_online-linux`.
2. From source: `git clone https://github.com/T-DT-Algorithm-2026/rm_simulator.git`, `cd rm_simulator`, `conda create -n rm_simulator python=3.11 -y`, `conda activate rm_simulator`, `pip install -r requirements.txt`.
3. Start `python main.py` for single-player or `python main_online.py` for LAN play. `python server.py --name "room" --port 25565` runs a server with no GUI (prebuilt: `rm_simulator_server-linux`).
4. LAN play: the host creates a room, enters room and player names and starts the server. The other player joins from the LAN list or by IP. The first to connect is red, the second blue.
5. Keys: `SPACE` start, `P` pause, `1-3` select robot, `Q` buy ammo (in supply zone), `S` stop, `ESC` deselect or menu. Single-player only: up/down arrows change speed, `R` resets.
6. Mouse: left click or drag selects, Ctrl+left click adds robots, right click moves the selection by A* pathfinding, Shift+left click on an enemy sets the priority target.
7. Edit `config.yaml` to change robot stats and rules, for example `max_hp`, `hit_rate`, `can_climb` and `sentry_manual_control`.
8. Build executables: `pip install pyinstaller`, then `python build.py all` (or `standalone`, `online`, `server`). Output goes to `dist/`. On Windows you can run `build_windows.bat`. Tests: `python test_game.py`.

## Where things are

| Path | What is there |
|---|---|
| [`config.yaml`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/config.yaml) | Game parameters: robot stats and rule values; edit this first |
| [`main.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/main.py) | Entry point for the single-player version |
| [`main_online.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/main_online.py) | Entry point for the LAN version, with a built-in server |
| [`server.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/server.py) | Standalone command-line server |
| [`game_state.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/game_state.py) | Match state management |
| [`combat.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/combat.py) | Combat system and sentry AI |
| [`pathfinding.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/pathfinding.py) | A* pathfinding |
| [`game_map.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/game_map.py) | Map system |
| [`assets/`](https://github.com/T-DT-Algorithm-2026/rm_simulator/tree/main/assets) | Contains `map.png`, the field image |
| [`robot.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/robot.py) | Robot class definitions |
| [`network.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/network.py) | Network communication for online play |
| [`test_game.py`](https://github.com/T-DT-Algorithm-2026/rm_simulator/blob/main/test_game.py) | Unit tests |

## Good to know

- Rules follow the RMUL 2026 rule manual V1.2.0. Check stats and rules against the current manual before relying on results.
- Default stats: hero 350 HP, 200 damage, 2 shots/s; infantry 350 HP, 20 damage, 10 shots/s; sentry 400 HP, 20 damage, 20 shots/s with 750 starting rounds. Hero and infantry start with no ammo.
- Combat is simplified: shots are fired automatically within 6 m at a default 90% hit rate, with targets ranked hero, infantry, sentry. The README does not mention modeling barrel heat, power limits or projectile spread.
- Each side starts with 200 victory points. Holding the control zone costs the opponent 1 point/s (it lapses 2 s after leaving); each destroyed robot costs its own side 20. Win by taking the opponent to 0 or leading at time-up; ties go to damage, then total HP.
- Economy: 200 starting coins plus income every minute, and 200 extra when 70 or 140 points behind. 100 coins buy 100 rounds of 17 mm or 10 of 42 mm. The sentry cannot buy ammo.
- Revived robots are invincible for up to 30 s but cannot shoot or capture the control zone until they reach their own supply zone.
- Map scale is 0.05 m per pixel and robots are 0.5 m in diameter. By default only infantry can climb the high ground, with a 0.2 s delay. Walls block shots.
- Online play has one player per side, each controlling only their own robots, with state synced at 30 Hz. If one player leaves, the other wins.
- MIT license. The README is in Chinese and mentions no English interface. The listed creation and last change dates are one day apart (2026-01-16 and 2026-01-17).

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
