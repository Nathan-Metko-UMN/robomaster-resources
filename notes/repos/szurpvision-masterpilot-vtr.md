# MasterPilot VTR: video link receiver for a Godot custom client, RobotPilots (SZU), 2026

<!-- source: https://github.com/SZURPVision/MasterPilot.VTR -->
<!-- section: embedded/referee-ui -->
<!-- about: Linux-only Godot extension in C++ that receives the RoboMaster video link over UDP, decodes HEVC and displays it in a VTRControl node, built with Nix. -->

A Godot extension in C++ that receives the video link's UDP stream, rebuilds and decodes the HEVC video, and shows it in a scene node. It is the video module of MasterPilot, a custom operator client by RobotPilots (Shenzhen University). It runs on Linux only.

[Repository](https://github.com/SZURPVision/MasterPilot.VTR) · C++ · RobotPilots (Shenzhen University) · 2026 · license: not stated · last change 2026-07-21

## What you need

- Linux (the only supported system)
- Nix with flakes; it supplies FFmpeg, Godot and godot-cpp
- Godot (version not stated in the README)
- SCons, for manual builds inside the Nix shell
- RMMock (github:vixhentx/RMMock), to send test packets
- Access to Google servers while building RMMock

## Build and run

1. Enter the development shell with `nix develop`. It also runs `scons` to refresh `compile_commands.json` for clangd.
2. Build with `nix build .#vtr-release` or `nix build .#vtr-debug`. Manual alternative in the shell: `scons platform=linux target=template_debug dev_build=yes`.
3. Run `nix run .#install` to copy the built files into the addons directory so Godot can find them. For your own project, put the build output in its `addons` folder.
4. In your Godot scene, add a `VTRControl` node, set `port` (default 5000) and set `active` to `true`.
5. To test without a robot, start the packet sender with `nix run github:vixhentx/RMMock`.
6. To debug in VS Code, select `Attach GDExtension (Linux)`, start the scene in Godot, press F5, type `godot`, and pick the process whose command line contains `.tscn`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SZURPVision/MasterPilot.VTR/blob/dev/README.md) | Usage, architecture diagram, build and debug steps (in Chinese) |
| [`src/`](https://github.com/SZURPVision/MasterPilot.VTR/tree/dev/src) | Source folder of the extension |
| [`example/`](https://github.com/SZURPVision/MasterPilot.VTR/tree/dev/example) | Example project; the README names it as an install target for the build |
| [`addons/`](https://github.com/SZURPVision/MasterPilot.VTR/tree/dev/addons) | Addon folder from which Godot loads the built extension |
| [`flake.nix`](https://github.com/SZURPVision/MasterPilot.VTR/blob/dev/flake.nix) | Nix entry point for the development shell, builds and install command |
| [`nix/`](https://github.com/SZURPVision/MasterPilot.VTR/tree/dev/nix) | Further Nix files |
| [`SConstruct`](https://github.com/SZURPVision/MasterPilot.VTR/blob/dev/SConstruct) | SCons build script |
| [`.vscode/`](https://github.com/SZURPVision/MasterPilot.VTR/tree/dev/.vscode) | VS Code settings; the README refers to a launch entry for attaching to Godot |

## Good to know

- Data path: a UDP part parses packets and joins the HEVC stream, a decoder decodes it, and a callback hands frames to `VTRControl`, which also starts and stops reception and sets the port.
- `VTRControl` inherits from Godot's `TextureRect` and handles YUV conversion and drawing itself, so you do not write a shader or GDScript for display.
- This is only the video receiver. The README does not describe operator controls, referee system data or the rest of the MasterPilot client.
- The README gives no latency, frame rate, resolution or packet loss figures, and does not say whether decoding uses the GPU.
- The UDP packet layout is not documented in the README. Check the parser in `src/` against the current video link protocol before using it.
- The README is inconsistent about where `nix run .#install` puts the files: one section says the example project, another says the local `./addons` folder.
- Nix supplies godot-cpp through `GODOT_CPP_PATH`, so no submodule clone is needed. No build steps are given for a system without Nix.
- No license is stated. Ask the team before reusing or redistributing the code.
- Created 2026-05-11 and last changed 2026-07-21. The README lists no releases or known problems.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
