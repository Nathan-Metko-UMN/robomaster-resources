# 2022-rm-reborn: sentry and drone firmware, USTB Reborn, season 2022

<!-- source: https://github.com/byx020119/2022-rm-reborn -->
<!-- section: embedded/robot-code -->
<!-- about: Keil 5 C firmware for USTB Reborn's 2022 two-gun sentry and drone, with branches for DJI Type A, Type C and custom boards. -->

Embedded control code by the Reborn team (University of Science and Technology Beijing) for its 2022 two-gun sentry and its drone. The sentry's lower and upper guns have separate code. The README names five code sets, kept as Git branches, but does not describe features or tuning.

[Repository](https://github.com/byx020119/2022-rm-reborn) · C · Reborn (University of Science and Technology Beijing) · 2022 · license: MIT · last change 2024-01-12

## What you need

- Windows with Keil 5
- DJI RoboMaster Type A board (branches with `a`)
- DJI RoboMaster Type C board (branches with `c`)
- Reborn's own custom board (branches with `self`)

## Build and run

1. Clone: `git clone https://github.com/byx020119/2022-rm-reborn.git`
2. Pick a branch by its name pattern `2022-rm-DEV-SERVICE(TYPE)`: DEV is the board (`a`, `c`, `self`), SERVICE is the robot part (`down`, `up`, `plane`), TYPE is the code variant (`server`).
3. Check it out, for example `git checkout 2022-rm-a-down` for the lower sentry gun on a Type A board. Run `git branch -r` first to see the exact names.
4. Open `Sentry.uvprojx` in Keil 5. This is the project file in the listed `2022-rm-a-down` code; other branches may use another name.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/byx020119/2022-rm-reborn/blob/2022-rm-a-down/README.md) | Branch naming rules, code sets and a short folder guide, in Chinese |
| [`Sentry.uvprojx`](https://github.com/byx020119/2022-rm-reborn/blob/2022-rm-a-down/Sentry.uvprojx) | Keil 5 project file, the entry point |
| [`TASK/`](https://github.com/byx020119/2022-rm-reborn/tree/2022-rm-a-down/TASK) | Control tasks, including `CanBusTask.c` and `CanBusTask.h` |
| [`BSP/`](https://github.com/byx020119/2022-rm-reborn/tree/2022-rm-a-down/BSP) | Basic board configuration, including `adc.c` and `adc.h` |
| [`COMMON/`](https://github.com/byx020119/2022-rm-reborn/tree/2022-rm-a-down/COMMON) | Some of the algorithms, including `common.c` and `common.h` |
| [`STLibraries/`](https://github.com/byx020119/2022-rm-reborn/tree/2022-rm-a-down/STLibraries) | By its name, ST libraries; version not stated |
| [`rm-2022-down-old.zip`](https://github.com/byx020119/2022-rm-reborn/blob/2022-rm-a-down/rm-2022-down-old.zip) | Archive of an older version of the code |
| [`LICENSE`](https://github.com/byx020119/2022-rm-reborn/blob/2022-rm-a-down/LICENSE) | MIT license text |

## Good to know

- The code sets named are `2022-rm-a-down`, `2022-rm-a-up`, `2022-rm-a-plane`, `2022-rm-c-test` and `2022-rm-self-plane`. The files listed here match `2022-rm-a-down`, so check out another branch for the upper gun or the drone.
- The only Type C code set named is `2022-rm-c-test`. The README does not say what it tests or which robot it is for.
- In the `server` variant, the sentry starts patrolling by itself once the match server starts the battle, with no operator action. The team made it for convenient training. The README does not give the full name of a `server` branch.
- The README gives no wiring, motor or ESC models, CAN IDs, pin map, control gains or flashing steps. Look for these in the source code.
- The `self` code targets a board designed by the team. No schematic or board files appear in the file list or README.
- No measured results such as spread, tracking error or patrol speed are given.
- The team reports a second prize in the Eastern regional and a national third prize at the 2022 University Championship (RMUC).
- The code is for the 2022 season. Check it against current sentry and drone rules and the current referee system protocol before reuse.
- License is MIT: reuse and changes are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
