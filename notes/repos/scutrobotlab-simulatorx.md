# SimulatorX: multiplayer RMUC 2023 match simulator, South China Tiger (SCUT)

<!-- source: https://github.com/scutrobotlab/SimulatorX -->
<!-- section: autonomy/simulation -->
<!-- about: Unity 2020.3 multiplayer simulator of RMUC 2023 matches by South China Tiger, with full source and Windows, Linux and Android listed as platforms. -->

A networked Unity game that simulates RoboMaster University Championship 2023 matches, by the South China Tiger team of South China University of Technology. The repository holds the full Unity project: scripts, models, scenes and language files. Server and client can be built from it; some physics and sync bugs remain.

[Repository](https://github.com/scutrobotlab/SimulatorX) · C# · SouthChinaTiger (South China University of Technology) · 2023 · license: GPL-3.0 · last change 2026-11-30 · **[Code tour](../code-tours/scutrobotlab-simulatorx.md)**

## What you need

- Unity 2020.3.22f1
- Blender 2.93
- JetBrains Rider (listed as a dependency)
- Server: Windows or Linux
- Client: Windows, Linux or Android
- Mirror networking library with Smooth Sync (used by the project)

## Build and run

1. To play without building, get a packaged version from the repository's latest release: https://github.com/scutrobotlab/SimulatorX/releases/latest
2. To build, open the repository folder as a project in Unity 2020.3.22f1.
3. Server: open the `Build` menu in the top menu bar of the Unity editor and choose the entry for the platform the server will run on.
4. Client: open the same `Build` menu and choose `Build Windows Client`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/SimulatorX/blob/master/README.md) | Overview, build steps, architecture and known problems (Chinese) |
| `Assets/Scripts` | C# project scripts |
| `Assets/Scenes` | Unity scenes |
| `Assets/Models` | 3D models |
| `Assets/Textures` | Textures |
| `Assets/Plugins` | Plugins used by the project |
| `Assets/Resources/Language` | Language files; check here first for interface translation |
| `Assets/Fonts` | Fonts |
| [`Packages/`](https://github.com/scutrobotlab/SimulatorX/tree/master/Packages) | Unity package folder |
| [`ProjectSettings/`](https://github.com/scutrobotlab/SimulatorX/tree/master/ProjectSettings) | Unity project settings |

## Good to know

- Architecture is Flux-style: a Dispatcher passes Actions to Stores, with Store and View merged. The authors say this keeps coupling low, makes recording and statistics easy, and speeds up rule changes.
- Known Flux costs: string event names, new event objects allocated each time so memory grows, no event monitoring, hard debugging, and a possible bottleneck because the Dispatcher runs on the main thread.
- Mirror handles networking over LAN or the internet. Logic runs on the server and clients have no prediction, so synchronization can stutter. Projectiles are simulated separately on each side, with matching results according to the authors.
- Too many Actions at once can clog the server and affect every player. The 2023 version only partly corrects this.
- Unfixed bugs: robots flying into the air, "earthquakes" and unexplained jitter. The authors say the conditions that trigger them are hard to reproduce.
- The README does not cover connecting a client to a server, controls, hardware requirements, or how to add a robot. It names a build menu entry only for the Windows client, not for Linux or Android clients.
- More detailed documentation is on the `docs` branch at `docs/README.md`. The authors suggest reading their earlier RM2022_SimulatorX repository first. Neither was read for this note.
- Rules and field are from the 2023 season. The README mentions no support for later seasons, so check differences before using it for tactics practice. License is GPL-3.0. Open an issue before a pull request.
- Avoid simulatorx.org, which is linked in the team's forum post. The library index records that it is now a gambling site. Use the GitHub releases page for downloads.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
