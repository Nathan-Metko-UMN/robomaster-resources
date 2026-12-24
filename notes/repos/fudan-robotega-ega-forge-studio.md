# EGA-Forge Studio: CLI and desktop tool for robot firmware projects, RobotEGA (Fudan)

<!-- source: https://github.com/Fudan-RobotEGA/ega-forge-studio -->
<!-- section: embedded/tools -->
<!-- about: CLI for Windows, Linux and macOS plus a Windows desktop app to create, configure, build, flash and debug robot firmware projects based on RobotEGA's EGA-Forge framework. -->

PC tools by RobotEGA (Fudan University) for firmware projects built on the team's EGA-Forge framework. The `ega` CLI creates, checks, builds, flashes and debugs projects; the Windows app `ega-studio` adds live plots and visual config and state machine editing.

[Repository](https://github.com/Fudan-RobotEGA/ega-forge-studio) · Go · EGA (Fudan University) · license: Apache-2.0 · last change 2026-12-24

## What you need

- CLI: Windows, Linux x64, or macOS on Apple Silicon
- Desktop app: Windows with Microsoft Edge WebView2 Runtime
- A firmware project based on the EGA-Forge framework (separate repository)
- Serial port connection to the robot for debugging and variable access
- To build the CLI from source: Go, version compatible with `go.mod`
- To build the frontend: Node.js with npm
- To build the desktop app: Windows and the Wails v2 CLI matching `go.mod`

## Build and run

1. Install on Windows (PowerShell): `irm https://github.com/Fudan-RobotEGA/ega-forge-studio/releases/latest/download/install.ps1 | iex`
2. Install on Linux: `curl -fsSL https://github.com/Fudan-RobotEGA/ega-forge-studio/releases/latest/download/install.sh | bash`. On macOS, pipe to `zsh` instead.
3. Reopen the terminal, then run `ega version` and `ega doctor --env-only` to check the install and the local toolchain. Update later with `ega update`.
4. Create a project with `ega init my-robot`, enter its folder and run `ega doctor`. For an older EGA-Forge project without `egaproject.toml`, use `ega migrate --dry-run`, then `ega migrate`.
5. Check the YAML config with `ega config check`, then generate headers and missing scaffolding with `ega config generate`.
6. Build and flash the default target with `ega firmware build` and `ega firmware flash`.
7. Debug over serial: `ega device ports`, `ega debug monitor`, `ega var list`, `ega var read <id>`, `ega var write <id> <type> <value>`. On Windows, `ega studio` opens the GUI; `ega studio --demo` uses demo data.
8. Build the CLI from source: `go build -trimpath -o build/bin/ega ./cmd/ega`. For a full build, run `pwsh -NoProfile -File scripts/preflight.ps1` on Windows or `bash scripts/preflight.sh` on Linux and macOS.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Fudan-RobotEGA/ega-forge-studio/blob/main/README.md) | Install, update, daily commands and source build instructions (Chinese) |
| [`CHANGELOG.md`](https://github.com/Fudan-RobotEGA/ega-forge-studio/blob/main/CHANGELOG.md) | Change log |
| [`VERSION`](https://github.com/Fudan-RobotEGA/ega-forge-studio/blob/main/VERSION) | Version file |
| [`cmd/`](https://github.com/Fudan-RobotEGA/ega-forge-studio/tree/main/cmd) | Go command entry points; the CLI is built from `cmd/ega` |
| [`internal/`](https://github.com/Fudan-RobotEGA/ega-forge-studio/tree/main/internal) | Internal Go packages |
| [`studio/`](https://github.com/Fudan-RobotEGA/ega-forge-studio/tree/main/studio) | Desktop app; the web interface is in `studio/frontend` |
| [`scripts/`](https://github.com/Fudan-RobotEGA/ega-forge-studio/tree/main/scripts) | Scripts, including the full build and self-check scripts `preflight.ps1` and `preflight.sh` |
| [`testdata/`](https://github.com/Fudan-RobotEGA/ega-forge-studio/tree/main/testdata) | Test data |
| [`go.mod`](https://github.com/Fudan-RobotEGA/ega-forge-studio/blob/main/go.mod) | Go module file; sets the Go and Wails versions to match |
| [`AGENTS.md`](https://github.com/Fudan-RobotEGA/ega-forge-studio/blob/main/AGENTS.md) | Instructions for AI coding agents |

## Good to know

- This repository holds PC tools only. The firmware framework is in `Fudan-RobotEGA/EGA-Forge`, which `ega init` and `ega sync` download automatically. The README describes no use with other firmware.
- The README does not name supported main controllers, debug probes, motors or the firmware compiler. Check the EGA-Forge repository, and see what `ega doctor` reports.
- The desktop app is packaged only on Windows. Linux and macOS get the CLI only. Prebuilt targets are Windows amd64, Linux amd64 and macOS arm64.
- `ega sync` updates framework files by the rules in `egaproject.toml` and is stated to leave robot code alone. `ega sync --force` overwrites uncommitted local changes in the synced paths.
- For offline work or your own template, use `ega init my-robot --upstream <path or URL> --version <version>`.
- The installer adds `ega` to the user path. Optional variables to set first: `EGA_NO_MODIFY_PATH=1`, `EGA_VERSION`, `EGA_HOME` (install folder) and, on Windows, `EGA_CLI_ONLY=1` (no desktop app). In PowerShell, write them as `$env:EGA_CLI_ONLY = "1"`.
- `ega init --publish` can push a project to a private GitHub repository. It needs an interactive terminal and asks for two confirmations.
- Optional AI agent skills come from a separate repository, `Fudan-RobotEGA/ega-forge-skills`, and are installed per project into `.agents/skills/` with `ega skill install`.
- License is Apache-2.0. The project is new: created 2026-11-01, last changed 2026-12-24, 2 stars. The README gives no test results or list of robots that use it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
