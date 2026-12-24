# Radar2027: radar station communication and decision node, XDU IRobot, season 2027

<!-- source: https://github.com/XDU-IRobot/Radar2027 -->
<!-- section: vision/radar -->
<!-- about: C++ radar station node from Xidian IRobot for the 2027 V1.0.0 protocol that reads referee serial and TCP data and sends minimap positions and radar commands, without camera detection. -->

C++ program for the radar station by IRobot (Xidian University). It receives referee system data over serial and TCP, tracks match state, and sends minimap positions and radar commands. It does no camera detection. The README does not say if it has been used in a match.

[Repository](https://github.com/XDU-IRobot/Radar2027) · C++ · IRobot (Xidian University) · 2027 · license: not stated · last change 2026-12-10

## What you need

- Referee system serial connection
- TCP links on ports 8001, 8002 and 8003 (information wave and enemy key data)
- RoboMaster communication protocol 2027 V1.0.0
- CMake and a C++ compiler (versions not stated)

## Build and run

1. Clone the repository with its submodules; a `.gitmodules` file is present, but the README does not list the submodules.
2. Set protocol version, input mode and link parameters in `include/config/config.hpp`.
3. Configure: `cmake -S . -B build`
4. Build: `cmake --build build --target radar -j2`
5. Choose real device input or binary file replay. The README gives no start command or replay instructions.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/Radar2027/blob/main/README.md) | Role of the node, tasks by match phase, features, build commands (Chinese) |
| `include/config/config.hpp` | Protocol version, input mode and link parameters |
| [`AGENTS.md`](https://github.com/XDU-IRobot/Radar2027/blob/main/AGENTS.md) | Project structure, conventions and limits on what to modify |
| `.agent/handoff.md` | Current progress and open work for the next developer |
| [`src/`](https://github.com/XDU-IRobot/Radar2027/tree/main/src) | Source folder |
| [`include/`](https://github.com/XDU-IRobot/Radar2027/tree/main/include) | Header folder, includes the configuration |
| [`test/`](https://github.com/XDU-IRobot/Radar2027/tree/main/test) | Test folder; contents not described in the README |
| [`rules/`](https://github.com/XDU-IRobot/Radar2027/tree/main/rules) | Rules folder; contents not described in the README |
| [`CMakeLists.txt`](https://github.com/XDU-IRobot/Radar2027/blob/main/CMakeLists.txt) | Build definition with the `radar` target |

## Good to know

- It is a communication and decision node only: no camera target detection and no direct robot control.
- Inputs: `0x0001`, `0x020E` (radar decision state), `0x0A01` (information wave) and `0x0A06` (enemy key, from ports 8002/8003). Frames are checked by CRC.
- Outputs: `0x0305` sends valid positions of the team's own robots to its operators' minimap. `0x0121`, carried in `0x0301`, requests double vulnerability or updates the team's own encryption key.
- `0x0121` decisions use `0x020E` data: remaining double vulnerability chances, enemy state and key change permission. The 2027 protocol adds an armor reinforcement field, which the node deliberately does not trigger automatically.
- All sends are described as passing through one scheduler with throttling, cooldown and queueing, to avoid repeated or invalid commands. No timing values are given.
- The README describes automatic reconnect, idle timeouts and no new decisions from stale state. Some of this text is worded as required capability, so check the code before relying on it.
- It logs raw bytes, protocol data and run status. Binary file replay allows debugging without field hardware.
- Missing from the README: operating system, library dependencies, serial settings, hardware list and test results. It links `changes.md` for 2027 protocol notes, but that file is not in the top-level list.
- No license is stated, so reuse terms are unclear; ask the team before reusing code. The repository was created 2026-10-31 and last changed 2026-12-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
