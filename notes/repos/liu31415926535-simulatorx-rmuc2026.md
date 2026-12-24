# SimulatorX RMUC 2026 update: unfinished fork of SCUT's Unity match simulator

<!-- source: https://github.com/liu31415926535/SimulatorX-RMUC2026 -->
<!-- section: autonomy/simulation -->
<!-- about: Fork of SCUT's Unity match simulator with partial RMUC 2026 rule classes and field conversion tools, not yet connected to the game. -->

Modified copy of SimulatorX, the multiplayer RoboMaster match simulator from South China University of Technology's South China Tiger team (2023 season). An unknown author is adapting it to RMUC 2026. As of 2026-09-07 the new rule code and field map were not wired into the game.

[Repository](https://github.com/liu31415926535/SimulatorX-RMUC2026) · C# · 2026 · license: GPL-3.0 · last change 2026-09-07

## What you need

- Unity 2020.3.22f1
- Blender 2.93
- JetBrains Rider (listed as a dependency)
- Windows or Linux for server and client
- Android (client only)
- Mirror networking and Smooth Sync (named in the README's architecture section)
- Python for the field conversion tools (version not stated)

## Build and run

1. Open the repository folder as a project in the Unity 2020.3.22f1 editor.
2. Server: open the `Build` menu in the top menu bar, expand it and choose the platform the server will run on.
3. Client: open the same `Build` menu and choose `Build Windows Client`. The README gives no steps for Linux or Android clients.

## Where things are

| Path | What is there |
|---|---|
| [`PROGRESS-RMUC2026.md`](https://github.com/liu31415926535/SimulatorX-RMUC2026/blob/main/PROGRESS-RMUC2026.md) | Progress notes for the 2026 update; read first to see what is done |
| [`PROGRESS-RMUC2026-2026-09-07.md`](https://github.com/liu31415926535/SimulatorX-RMUC2026/blob/main/PROGRESS-RMUC2026-2026-09-07.md) | Latest dated progress note |
| [`PROGRESS-RMUC2026-2026-09-06.md`](https://github.com/liu31415926535/SimulatorX-RMUC2026/blob/main/PROGRESS-RMUC2026-2026-09-06.md) | Progress note from the day before |
| [`README.md`](https://github.com/liu31415926535/SimulatorX-RMUC2026/blob/main/README.md) | Original 2023 SimulatorX README: build steps and architecture, nothing on 2026 |
| `Assets/Scripts` | Unity C# scripts |
| `Assets/Scenes` | Unity scenes |
| `Assets/Models` | 3D models |
| `Assets/Resources/Language` | Language packs for the interface text |
| [`Tests/`](https://github.com/liu31415926535/SimulatorX-RMUC2026/tree/main/Tests) | Tests; the index entry says the 2026 rule classes have tests |
| [`Tools/`](https://github.com/liu31415926535/SimulatorX-RMUC2026/tree/main/Tools) | Tools folder; probably holds the Python STEP to OBJ field converters |
| [`Validation/`](https://github.com/liu31415926535/SimulatorX-RMUC2026/tree/main/Validation) | Purpose not described in the README |
| [`Packages/`](https://github.com/liu31415926535/SimulatorX-RMUC2026/tree/main/Packages) | Unity package folder |

## Good to know

- Do not expect a playable 2026 match: the index entry says some 2026 rules exist as C# classes and the official STEP field can be converted to OBJ meshes, but neither was connected to the game on 2026-09-07.
- The README is the 2023 SimulatorX text. It does not mention the 2026 changes, how to run the tests or how to use the Python tools. The progress files were not read for this note.
- The README's download link points to releases of the original scutrobotlab/SimulatorX, not to builds of this copy. It sends readers to simulatorx.org for detailed documentation and suggests reading the scutrobotlab/RM2022_SimulatorX GitHub page first.
- Architecture: a Flux-style event system (Dispatcher, Store, Action, with Store and View merged) combined with Mirror. Actions run on the server and results are synced to clients for display.
- Clients have no prediction, so synchronization can stutter. Projectiles are simulated separately on each machine; the authors say the results agree.
- Performance limits named by the authors: the Dispatcher runs on the main thread, events are allocated without reuse so memory grows, and too many Actions can clog the server for all players (partly fixed in 2023).
- Unfixed 2023 bugs listed by the authors: robots flying into the air, "earthquakes" and unexplained jitter. They are hard to reproduce.
- Changing game logic means keeping Action, InputActions and Receive in step by hand. Events are indexed by strings and have no monitoring, which makes debugging difficult.
- License is GPL-3.0. The repository has 0 stars, and its creation and last change are both dated 2026-09-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
