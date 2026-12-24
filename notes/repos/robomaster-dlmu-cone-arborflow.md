# ArborFlow: BehaviorTree.CPP editor and live monitor, C.ONE (Dalian Minzu University), 2026

<!-- source: https://github.com/RoboMaster-DLMU-CONE/Arborflow -->
<!-- section: autonomy/decision -->
<!-- about: Desktop editor for BehaviorTree.CPP v4 trees with XML import and export and live node status over WebSocket or rosbridge, by C.ONE (Dalian Minzu University). -->

Desktop app from team C.ONE for drawing behavior trees, importing and exporting them as BehaviorTree.CPP v4 XML, and watching node status live from a running robot. One project can hold several trees that reference each other through `SubTree` nodes. Installers are published for Windows, Linux and macOS.

[Repository](https://github.com/RoboMaster-DLMU-CONE/Arborflow) · TypeScript · C ONE (Dalian Minzu University) · 2026 · license: MIT · last change 2026-08-04

## What you need

- Windows 10/11 x64, a mainstream x64 Linux distribution, or macOS (Intel x64 or Apple Silicon arm64)
- To build from source: Node.js 20 or later and npm 10 or later
- Robot code that uses BehaviorTree.CPP v4 XML
- For live status: a WebSocket server that sends JSON, or ROS 2 with `rosbridge_server`

## Build and run

1. Install a release: NSIS installer or portable build on Windows, AppImage or deb on Linux, dmg or zip on macOS. On Linux: `chmod +x ArborFlow-*.AppImage`, then run it, or `sudo apt install ./arborflow_*.deb`.
2. Or run from source: `npm install`, then `npm run dev` in the repository folder.
3. Build a tree: drag nodes from the left library, connect a parent's bottom port to a child's top port, and edit names, ports and blackboard values in the right panel.
4. Save the project as `.arborflow`, or export BehaviorTree.CPP XML for the robot.
5. Test the monitor without a robot: run `npm run mock:monitor`, then connect Monitor to `ws://127.0.0.1:1667`. Set `ARBORFLOW_MOCK_PORT` to change the port.
6. For ROS 2: run `ros2 launch rosbridge_server rosbridge_websocket_launch.xml`, then enter `ws://ROBOT_IP:9090` and topic `/arborflow/status` in Monitor.
7. Publish status as `std_msgs/msg/String` with JSON in `data`, for example `{"node":"NavigateToPose","status":"RUNNING"}`.
8. Package installers with `npm run dist:win`, `npm run dist:linux` or `npm run dist:mac`, preferably on the matching system. Output goes to `release/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster-DLMU-CONE/Arborflow/blob/main/README.md) | Chinese manual: usage, WebSocket message format, rosbridge setup, npm commands |
| `src/App.tsx` | Main editor window and state management |
| `src/lib/` | XML handling, layout, tree validation and the monitor protocol |
| `src/components/` | Node, property panel and monitor components |
| [`electron/`](https://github.com/RoboMaster-DLMU-CONE/Arborflow/tree/main/electron) | Electron main process and preload code |
| [`scripts/`](https://github.com/RoboMaster-DLMU-CONE/Arborflow/tree/main/scripts) | Mock status server and icon generator |
| [`test_rmul_2025.xml`](https://github.com/RoboMaster-DLMU-CONE/Arborflow/blob/main/test_rmul_2025.xml) | XML file at the top level; the name suggests a University League 2025 test tree, but the README does not describe it |
| [`package.json`](https://github.com/RoboMaster-DLMU-CONE/Arborflow/blob/main/package.json) | npm scripts and Electron Builder settings |
| `.github/workflows/build-release.yml` | Builds on Windows, Ubuntu and macOS; a `v*` tag creates a release |

## Good to know

- The robot must send its own status messages. The README defines the JSON format but mentions no ready-made C++ or ROS 2 publisher node, so expect to write one.
- Status values are IDLE 0, RUNNING 1, SUCCESS 2, FAILURE 3 and SKIPPED 4. A `status` message updates one node; a `snapshot` message updates several.
- Nodes are matched by ArborFlow ID, then by display or registered name, then by the last part of a path. Nodes that share a name all update together, so send the ID when names repeat.
- Children execute in left-to-right order on the canvas, so moving a node sideways can change the exported behavior. Export needs exactly one root and a single connected tree without cycles.
- XML export drops editor coordinates and live status. Keep the `.arborflow` file as the editable source.
- Custom nodes declared in `TreeNodesModel` load into the node library, and their port names, directions, types, defaults and descriptions survive re-export.
- Installers are not commercially signed. Windows may show a SmartScreen prompt, and macOS may need right-click, then Open, on first launch. Releases include SHA-256 checksum files.
- The README advises a trusted local network, `wss://` or another secure tunnel for monitoring a real robot.
- MIT license. The project is new: created 2026-07-26, last changed 2026-08-04, 1 star. The README reports no use on a competition robot.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
