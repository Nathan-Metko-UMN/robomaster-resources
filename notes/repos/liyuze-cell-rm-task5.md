# RM-task5-: single-player RoboMaster 2026 match simulator in Godot 4

<!-- source: https://github.com/liyuze-cell/RM-task5- -->
<!-- section: autonomy/simulation -->
<!-- about: Godot 4 single-player simulator of the RoboMaster 2026 match with heat, ammo, economy and power rune, plus a local first-person video stream for vision tests; buff zones and rune scoring unfinished. -->

A Godot 4 game in which one player drives and shoots a robot on the 2026 field, with barrel heat, ammo, economy, outpost, base and power rune. It also streams the first-person view to a local web address for vision tests. By GitHub user liyuze-cell; team not stated. Buff zones and rune scoring are unfinished.

[Repository](https://github.com/liyuze-cell/RM-task5-) · GDScript · 2026 · license: not stated · last change 2026-10-25

## What you need

- Godot 4 (minor version not given in the README)
- Keyboard and mouse
- Web browser such as Chrome, Edge or Firefox to view the stream
- Optional: OpenCV or another external program to read the stream
- Git, only if cloning instead of downloading the ZIP

## Build and run

1. Clone with `git clone https://github.com/liyuze-cell/RM-task5-`, or use Code > Download ZIP on GitHub. The clone URL in the README is an unfilled placeholder.
2. Put the files in a path without Chinese characters; the README warns that Godot may fail to read such paths.
3. Import `project.godot` in the Godot 4 editor and run the project. The README gives no detailed steps for this part.
4. Drive with W/A/S/D, jump with Space, aim the gimbal with the mouse. Esc releases or locks the mouse pointer.
5. Left click fires; right click switches between 17 mm and 42 mm projectiles. In the blue shop zone, E buys 17 mm and Q buys 42 mm ammo.
6. Press 1 or 2 to start the power rune with one or two groups lit per round. R resets position, health, heat and view; H toggles the help panel.
7. For vision tests, open `http://127.0.0.1:8080` while the game runs. The stream server starts automatically and shows the view without UI overlays.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/liyuze-cell/RM-task5-/blob/main/README.md) | Controls, game mechanics, stream address, known problems and model sources (in Chinese) |
| [`project.godot`](https://github.com/liyuze-cell/RM-task5-/blob/main/project.godot) | Godot project file; import this in the editor |
| [`scenes/`](https://github.com/liyuze-cell/RM-task5-/tree/main/scenes) | By its name, the Godot scenes (.tscn) |
| [`scripts/`](https://github.com/liyuze-cell/RM-task5-/tree/main/scripts) | By its name, the GDScript code (.gd) |
| [`field/`](https://github.com/liyuze-cell/RM-task5-/tree/main/field) | By its name, field assets; contents not listed |
| [`equipment/`](https://github.com/liyuze-cell/RM-task5-/tree/main/equipment) | By its name, equipment assets; contents not listed |
| [`addons/`](https://github.com/liyuze-cell/RM-task5-/tree/main/addons) | Godot add-ons; which ones is not stated |
| [`textures/`](https://github.com/liyuze-cell/RM-task5-/tree/main/textures) | By its name, image textures |
| [`Screencast from 10-25-2026 11:41:24 PM.webm`](https://github.com/liyuze-cell/RM-task5-/blob/main/Screencast%20from%2010-25-2026%2011%3A41%3A24%20PM.webm) | Screen recording, apparently of the simulator; useful to check before installing |

## Good to know

- Buffs work only near the base, on the high ground and in the shop zone. Zones are not told apart and rune results are not scored, so every case gives the same fixed buff.
- Built for one player. The player's robot does not detect which projectile type hits it; health is removed only by pressing K. The health bar also leaves its slot when scaled.
- Heat rises with each shot, and a full barrel locks until it cools. 42 mm projectiles do more damage and add more heat. Each type has its own ammo pool. No numeric heat or damage values are given.
- The outpost spins for the first 180 s, then stops. Destroying it activates the moving target on the base.
- Money grows every second. Destroying the outpost or base and hitting the rune give experience; each level raises all attributes by 5%. The shop zone also restores health.
- The README does not state the stream's format, resolution, frame rate or latency, or any camera calibration. Check these before using it to test auto-aim.
- No interface for external gimbal or fire commands is described, so closed-loop auto-aim would probably need added code. No ROS link is mentioned either.
- The 2026 field model comes from https://github.com/hxyulin/rm-map-tools, which converts official CAD to GLB. The README says DJI / RoboMaster holds the copyright and its terms apply.
- No license is stated for this repository. It was created and last changed on 2026-10-25 and had 0 stars when indexed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
