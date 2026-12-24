# S1 Line Guard: line-following sentry program for the DJI RoboMaster S1

<!-- source: https://github.com/dead-lee/s1-line-guard -->
<!-- section: s1-ep/projects -->
<!-- about: Single-file Python program for the DJI RoboMaster S1 that patrols a blue line, scans for people, then warns and fires gel beads in 3 s bursts. -->

A single Python file for the consumer RoboMaster S1, run onboard through the Lab in the official app. The robot patrols a blue floor line, stops to scan for people, then warns and fires gel beads. By GitHub user dead-lee; no university team or season is named.

[Repository](https://github.com/dead-lee/s1-line-guard) · Python · license: MIT · last change 2026-08-07

## What you need

- DJI RoboMaster S1 robot
- Official RoboMaster app with its Lab (Python mode)
- Blue line tape, about 15 to 25 mm wide, on a light-colored floor
- Closed course: a single loop or racetrack shape is recommended
- Gel beads, only if firing is enabled

## Build and run

1. Lay a single closed loop of blue tape on a light floor and clear a safe area around it.
2. Optional checks before the full program, in this order: `led_color_test.py`, `line_pitch_test.py`, `person_detect_test.py` (all in `onboard/`). Paste each into the app Lab to run it.
3. Open `onboard/line_guard.py` and check the version stamp `LINE_GUARD_VERSION` on the first line.
4. For first tests set `ENABLE_FIRE = False` in the CONFIG section; the listed default is True.
5. Copy the whole file, open the app, go to Lab, then Python, paste it and run.
6. Watch the state sequence: PATROL, then SCAN, then FIRE if a person is found. Be ready to use the emergency stop.

## Where things are

| Path | What is there |
|---|---|
| `onboard/line_guard.py` | The main program to paste into the app; tuning values are in its CONFIG section |
| `docs/behavior-spec.md` | Authoritative behavior specification; read before changing code |
| `docs/design-notes.md` | Light color meanings, API pitfalls, implementation notes |
| `docs/dev-plan.md` | Delivery and test plan |
| `onboard/README.md` | Notes on the onboard scripts |
| `onboard/line_pitch_test.py` | Test of blue line detection, gimbal pitch and line data fields |
| `onboard/person_detect_test.py` | Test of person detection with light feedback |
| `onboard/led_color_test.py` | Cycles armor and gimbal light colors and effects |
| `onboard/wheel_clean.py` | Spins the mecanum wheels slowly for cleaning |
| [`AGENTS.md`](https://github.com/dead-lee/s1-line-guard/blob/main/AGENTS.md) | Rules for coding assistants: no behavior outside the spec, docs must match code |

## Good to know

- It targets people, not armor plates, and uses the S1 official onboard API. The README describes no referee system link or custom competition hardware, so it is not a competition sentry codebase.
- States: PATROL follows the line for 6.0 s without looking for people; SCAN stops and steps the gimbal yaw by 45 degrees with 5 checks per angle; FIRE alternates 3.0 s of shooting with 3.0 s of aiming only.
- FIRE starts after 3 consecutive detections. After the first 3 s burst, exceeding the threshold of 3 consecutive misses returns it to SCAN. If the line is not visible it stays stopped and keeps scanning.
- One camera does both jobs in turn: pitch is -20 for line following and 20 for scanning. People are therefore not detected while the robot is driving.
- There is no range measurement. Detections are filtered only by box size: width 0.09 to 0.20 and height 0.50 to 0.85. Expect to retune these for a different space.
- Line following uses speed 0.20 and `PIDCtrl` gains KP 330, KI 0, KD 28. The API can detect red, green or blue lines; this project is fixed to blue.
- Onboard Python limits: one pasted file, no pip packages, and threading is not relied on. No live connection to a computer is needed.
- The README warns that the S1 may block firing at high pitch angles and leaves the safety area to the user. It gives no accuracy, detection range or run time results.
- MIT license. The `resources/` and `scripts/` folders are reserved placeholders, and `logs/` is for local debug screenshots. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
