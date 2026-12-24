# Simulator: RMUC 2021 operator training simulator, South China Tiger (SCUT), 2021

<!-- source: https://github.com/wintbiit/Simulator -->
<!-- section: strategy/operator-training -->
<!-- about: Unity simulator from South China Tiger for training RMUC 2021 operators, with solo field driving and networked multiplayer matches. -->

A Unity match simulator by the South China Tiger team for training operators and rehearsing tactics for the RoboMaster 2021 University Championship. It runs solo field driving locally or multiplayer matches through a separate server. The goal was to cover the full rulebook; the README lists the roles and rules implemented so far.

[Repository](https://github.com/wintbiit/Simulator) · C# · SouthChinaTiger (South China University of Technology) · 2021 · license: not stated · last change 2021-06-16

## What you need

- Unity (editor version not stated in the README)
- Server for multiplayer: 1 CPU core and 2 GB RAM is stated to be enough
- Server bandwidth: 1 to 5 Mbps depending on the number of clients
- Port 7777 open for both TCP and UDP on the server

## Build and run

1. Get the packaged builds, named `Client_{Version}.zip` and `Server_{Version}.zip`. The README does not say where to download them; check `Releases.md` first.
2. For solo field driving, run the client on its own. No server is needed.
3. For multiplayer, deploy the server package on a LAN machine or a public server. It runs headless.
4. Open port 7777 for TCP and UDP on the server, by adding a firewall rule or temporarily turning the firewall off.
5. Connect the clients to the server to play a networked match.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wintbiit/Simulator/blob/main/README.md) | Feature list, server requirements and links to the two older simulators (Chinese) |
| [`Releases.md`](https://github.com/wintbiit/Simulator/blob/main/Releases.md) | Release log |
| [`History.md`](https://github.com/wintbiit/Simulator/blob/main/History.md) | History of RoboMaster match simulators, including other projects |
| [`Assets/`](https://github.com/wintbiit/Simulator/tree/main/Assets) | Unity project assets; the usual place for scenes, models and C# scripts |
| [`Packages/`](https://github.com/wintbiit/Simulator/tree/main/Packages) | Unity package list; check here for library dependencies |
| [`ProjectSettings/`](https://github.com/wintbiit/Simulator/tree/main/ProjectSettings) | Unity project settings; normally records the editor version |
| [`Server/`](https://github.com/wintbiit/Simulator/tree/main/Server) | Server folder; contents are not described in the README |
| [`Images/`](https://github.com/wintbiit/Simulator/tree/main/Images) | Image folder |

## Good to know

- Playable roles: referee, hero, engineer, infantry, drone pilot and gimbal operator. The referee gets a free camera, an AR view and first-person views.
- Ground combat robots have projectile purchase, shooting, experience from kills, leveling, aim assist, barrel heat limits, spinning and laser aiming.
- The engineer can mine and exchange ore, revive robots by card or by towing, revive and heal itself automatically, and move obstacle blocks.
- The gimbal operator can call air support, use aim assist, fire projectiles, launch darts and use a second screen. The drone pilot only controls the drone's movement.
- Match systems include economy and experience growth, structures with virtual shields, chassis and shooter type selection, an automatic sentry, buff zones, power runes, ore drops, ore indicator lights and bumpy roads.
- Rules and field are from the 2021 season. Using it for a later season would mean updating both.
- The README has no instructions for building from source and does not name the Unity version.
- No license is stated, so ask the authors before reusing or redistributing the code.
- This is a re-upload: the repository was created in 2024 but the last change dates from June 2021. The team's earlier simulators are `scutbot/RoboSim` and `scutbot/Realive`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
