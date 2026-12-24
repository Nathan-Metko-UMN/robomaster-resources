# robomaster-fifth-homework: playable RMUC 2025 infantry simulator in Godot 4.7.2

<!-- source: https://github.com/southe96/robomaster-fifth-homework -->
<!-- section: autonomy/simulation -->
<!-- about: Playable RMUC 2025 infantry simulator in Godot 4.7.2 that streams 1440x1080 camera frames over TCP for auto-aim testing, with a simplified engineer ore exchange. -->

A playable infantry simulator built on the RMUC 2025 rules (V2.1.0) as a software group training assignment; the team is not named. It covers a full match flow, a simplified engineer ore exchange, and a robot camera feed sent over TCP to an auto-aim program.

[Repository](https://github.com/southe96/robomaster-fifth-homework) · GDScript · 2025 · license: not stated · last change 2026-10-24

## What you need

- 64-bit Windows for the prebuilt release
- Godot 4.7.2 to run from source
- Python with `numpy` and `opencv-python` for the sample image receiver
- Optional: your own auto-aim program that reads the TCP camera stream
- Reference computer: laptop with RTX 4060, about 140 fps camera output

## Build and run

1. Prebuilt: download `robomaster_win64.zip` from the GitHub Releases page, unzip it and start `robomaster.exe`.
2. From source: open the repository folder in Godot 4.7.2 and press F5.
3. It starts in practice mode with 200 projectiles. Press M to cycle to power rune practice, then to match mode (15 s self-check, 5 s countdown, 7 min match, 0 projectiles at start).
4. Drive with WASD, aim with the mouse, fire with left click, hold Shift for spinning. R resets, V changes enemy motion, Y switches between infantry and engineer.
5. In a match, buy 50 projectiles with B in the supply zone, or press N to buy remotely. E starts the large power rune. Demo keys: L skips to minute 3, K takes 500 HP from the enemy outpost or base.
6. To view the camera feed, run `pip install numpy opencv-python`, then `python tools/vision_receiver.py`, and start the game afterwards.
7. For auto-aim, connect your program to 127.0.0.1: port 9000 carries images, port 9001 carries state and camera parameters. Hold right click in the game to let it aim.
8. Check the rules code (108 checks): `godot --headless --fixed-fps 120 --path . --script res://tools/rules_check.gd`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/southe96/robomaster-fifth-homework/blob/master/README.md) | Controls, implemented rules, simplifications and known problems (Chinese) |
| `config/rules_2025.json` | All rule values in one file |
| `config/SOURCES.md` | Rulebook and building specification page numbers for each value and dimension |
| [`docs/`](https://github.com/southe96/robomaster-fifth-homework/tree/master/docs) | Detailed document with a Chinese file name: full rule tables, vision protocol (frame header, JSON fields, command return), test commands and results |
| `tools/vision_receiver.py` | Sample receiver that shows the camera feed |
| `tools/state_receiver.py` | Sample receiver, by its name for the state stream |
| `tools/rules_check.gd` | Automated rules test, 108 checks |
| [`scripts/`](https://github.com/southe96/robomaster-fifth-homework/tree/master/scripts) | Project scripts |
| [`scenes/`](https://github.com/southe96/robomaster-fifth-homework/tree/master/scenes) | Godot scenes |
| [`project.godot`](https://github.com/southe96/robomaster-fifth-homework/blob/master/project.godot) | Godot project file to open |
| [`NOTICE.md`](https://github.com/southe96/robomaster-fifth-homework/blob/master/NOTICE.md) | Third-party assets and their licenses |

## Good to know

- Camera output is 1440x1080 at about 140 fps with 0 dropped frames on an RTX 4060 laptop, by the author's measurement. Frame rate depends on the computer.
- The author reports that the team's rm_auto_aim detected 17 of 17 armor plates without changes, with PnP distance error of 4.5% or less. At 8 m, detection of a spinning target drops to about 62%.
- The camera is an ideal pinhole model without lens distortion, so results will not carry over directly to a real camera.
- Motion is kinematic and chassis power is an estimate. Fire rate (15 rounds/s), muzzle speed (24 m/s) and spread are teaching values, not measurements from a robot.
- Only infantry and engineer exist. Hero, sentry, dart, radar station and the semi-automatic control mode are missing. The infantry can jump, which is a testing aid.
- Ore exchange is simplified: 5 gold ores lie flat on the large resource island, silver ore is removed, and the exchange slot has a fixed pose at level 1. Difficulty levels and random poses are coded and tested but off by default.
- Implemented rules include barrel heat, outpost, base, power rune, economy, revival, levels and buff zones. Values follow the 2025 season, so check them against the current rulebook before using it for strategy.
- No license is stated for the repository. `NOTICE.md` lists the licenses of third-party assets; ask the author before reusing the code.
- The repository was created and last changed on 2026-10-24. The README and the detailed document are in Chinese, and the protocol details are only in the latter.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
