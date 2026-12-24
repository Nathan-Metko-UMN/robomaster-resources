# RM_task5_project: Godot RoboMaster 2026 match simulator with TCP camera feed

<!-- source: https://github.com/For1220/RM_task5_project -->
<!-- section: autonomy/simulation -->
<!-- about: Godot simulator of a RoboMaster 2026 match with playable infantry that streams 640x360 camera frames and JSON match state over TCP to Python. -->

Playable simulator of a RoboMaster 2026 match in which you drive red or blue infantry on a 1:1 scale field. It streams the robot camera view and match state over TCP to a Python program. It appears to be a training task submission; the team is not named, and several rules are not implemented.

[Repository](https://github.com/For1220/RM_task5_project) · GDScript · 2026 · license: not stated · last change 2026-10-25

## What you need

- Godot (version not stated in the README)
- Git with Git LFS
- Python 3
- numpy>=1.26
- opencv-python>=4.9
- Free local TCP ports 9000 (images) and 9001 (state)

## Build and run

1. Run `git lfs install`, then `git clone git@github.com:For1220/RM_task5_project.git`.
2. Run `cd RM_task5_project`, then `git lfs pull` to fetch the large files.
3. Install `numpy>=1.26` and `opencv-python>=4.9` for Python 3.
4. Start the receiver first: `python3 receiver.py`.
5. Open the project in Godot and press F5 to run `main.tscn`. The connection status is shown under the match timer.
6. Alternative: inside the packaged release, run `./run.sh`. The README says to open one new window if you want to see the Python view.
7. Keys: WASD move, Space jump, left mouse aim and fire, C then 1 (blue) or 2 (red) to switch infantry.
8. Other keys: F opens the dart menu, P opens power rune activation when attempts are available, R opens the pause and restart page.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/For1220/RM_task5_project/blob/main/README.md) | Controls, implemented rules, TCP format, troubleshooting and known gaps (Chinese) |
| [`main.tscn`](https://github.com/For1220/RM_task5_project/blob/main/main.tscn) | Main scene to run in Godot |
| [`receiver.py`](https://github.com/For1220/RM_task5_project/blob/main/receiver.py) | Python receiver for the image and state channels |
| `scripts/FrameSender.gd` | Image sender; `SEND_HZ` sets the target frame rate (30.0) |
| `scenes/infantry.tscn` | Infantry scene; the `VisionViewport` node sets the camera image size (640x360) |
| [`scripts/`](https://github.com/For1220/RM_task5_project/tree/main/scripts) | GDScript code |
| [`scenes/`](https://github.com/For1220/RM_task5_project/tree/main/scenes) | Godot scenes |
| [`config/`](https://github.com/For1220/RM_task5_project/tree/main/config) | Configuration folder; contents not described |
| [`project.godot`](https://github.com/For1220/RM_task5_project/blob/main/project.godot) | Godot project file; check here for the engine version |
| [`R&D Journal.md`](https://github.com/For1220/RM_task5_project/blob/main/R%26D%20Journal.md) | Development journal, by its name; contents not reviewed |
| [`Learning note.md`](https://github.com/For1220/RM_task5_project/blob/main/Learning%20note.md) | Learning notes, by their name; contents not reviewed |

## Good to know

- Image packets are big-endian: magic `RMV1` (4 bytes), frame number uint32, Unix time in microseconds uint64, JPEG size uint32, then the JPEG data. Any vision program that reads this format can replace the receiver.
- State goes out as JSON on port 9001: team, type, map position, yaw, HP, alive, spinning, shield, armor-open and invincible flags. The README example is partial; read the code for the full set.
- Implemented: outpost with rotating target and rebuild in the first 5 minutes, base invincible until the outpost falls, guide lights, power rune activation with buffs per rules V2.2.0, experience and leveling.
- Not implemented: engineer ore exchange, all exchange functions, HP recovery, fortress buff point, realistic lighting, and changes to chassis power or HP after leveling.
- Darts are not simulated: selecting a dart mode counts as a hit at once. It only serves to show the base armor opening.
- Not a faithful shooting model: projectiles and their collision volumes are enlarged for the demo, firing compensates for gravity automatically, and the infantry is built from basic boxes.
- Known bugs: standing on the edge of the outpost rebuild zone may not start progress, light bars do not flow, and notifications are not separated by team.
- If the feed is slow, the README advises lowering `send_hz` or `jpeg_quality`. For a black image, check that the vision camera is current, the SubViewport update mode, and that FrameSender finds the player.
- No license is stated. Field models are credited to github.com/Blackjack200/bevy_robomaster_simulator, so check that project's terms too. The README lists an AI model (DeepSeek) as a coding aid.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
