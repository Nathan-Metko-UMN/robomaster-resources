# RoboMaster Studio: AI-assisted SolidWorks design workbench for Windows (v0.3.0)

<!-- source: https://github.com/haku-nomisugiru/autorobomaster -->
<!-- section: tools/other -->
<!-- about: Windows app that uses a language model to drive a local SolidWorks through five design stages, from requirements to mates, with optional Android remote control. -->

Windows desktop app that lets a language model drive a local SolidWorks for RoboMaster part design, from requirements to mates. It is a design tool, not robot code or a finished robot model. Version 0.3.0 has prebuilt downloads; the team behind it is not named.

[Repository](https://github.com/haku-nomisugiru/autorobomaster) · Python · license: MIT · last change 2026-12-03

## What you need

- Windows 10/11 x64 with WebView2 Runtime
- A working SolidWorks installation (version not stated)
- SolidWorks Automation MCP server (`wzyn20051216/solidworks-automation-skill`), installed separately, with Python
- One model source: Codex login, a Chat Completions compatible or Responses API key, or DeepSeek Harness (DSH)
- Optional phone control: Android 8 or later, Tailscale on phone and PC
- Source build: Node.js 22+, Rust stable MSVC, Visual Studio C++ Build Tools, Windows SDK
- Interface tests: Playwright Chromium

## Build and run

1. Install SolidWorks and the upstream MCP server `wzyn20051216/solidworks-automation-skill` first; CAD operations do not work without both.
2. Download the API or Codex Windows x64 ZIP from release `studio-v0.3.0` and extract it fully.
3. Run `Start-API-Studio.cmd` and enter API address, model ID and key, or log in to Codex and run `Start-Codex-Studio.cmd`.
4. In Settings, open the connection and model page, then save and test the model. If Codex is not found, enter the full path to `codex.exe`.
5. Set the MCP Python interpreter and the path to `mcp-server/server.py`, then connect the MCP.
6. Choose the model workspace folder for reading and saving CAD files, then start in the requirements stage.
7. Optional phone: install the APK, join PC and phone to one Tailscale account, run `tailscale serve --bg http://127.0.0.1:49731`, enter the HTTPS address in Studio, scan the pairing code and approve on the PC.
8. From source: clone, enter `studio`, run `npm.cmd ci`, then `.\build.ps1` for a release EXE, `.\build.ps1 -Dev` for development or `.\build.ps1 -Test` for tests.

## Where things are

| Path | What is there |
|---|---|
| `studio/docs/USAGE.md` | Full usage guide, including data locations |
| `studio/docs/API.md` | Setup for your own model API |
| `studio/docs/INTEGRATIONS.md` | Codex and DSH connection, protocol compatibility, timeouts |
| `studio/docs/MOBILE.md` | Android console: USB debugging, revoking devices, recovery after a PC crash |
| `studio/docs/ARCHITECTURE.md` | Software architecture |
| `studio/src/` | React interface, five-stage workflow and themes |
| `studio/src-tauri/src/` | Rust model adapters, tool loop, SQLite, workspace and MCP code |
| `studio/plugins/dsh/` | Native DeepSeek Harness plugin and its README |
| `studio/android/` | Android console with QR scanning and reconnection |
| `studio/scripts/` | Build, packaging and integration checks |
| `studio/tests/` | Interface and DSH regression tests |

## Good to know

- The five stages are component requirements, reusable part search, throwaway shape prototype, modeling with acceptance checks, and mechanical mates. They share one project conversation and specification; SolidWorks calls run one at a time.
- Part search uses a local CAD retrieval index and step.parts, and asks you to check source and reuse terms. The README does not say which parts the local index contains.
- The API and Codex packages contain the same 0.3.0 program and differ only in the default connection for a new data folder. The DSH plugin ZIP is 0.2.0; DSH can also install the plugin from the repository URL. Restart DSH after plugin updates.
- The README text describes no finished RoboMaster part, modeling success rate or tested SolidWorks version. Try it on a simple part before relying on it.
- Tested versions named: Codex CLI `0.167.0-alpha.4.1` and DSH `0.2.1-rc.3` and `0.2.2-rc.3`. These are prerelease versions, so other versions may behave differently.
- Related conversations, specifications, memory, enabled skills and tool results are sent to the configured model service. API keys are kept in Windows Credential Manager.
- The PC must stay awake with Studio running for phone control. Pairing codes work once and expire after two minutes; access can be view-only or allow operation of the current project.
- The top level also has `backend/`, `native/`, `skills/` and install scripts that the README does not explain. Its build steps use `studio/`.
- MIT license. Third-party dependencies, model assets and fonts keep their own licenses. The project states it is not affiliated with DJI, RoboMaster, Nous Research or Dassault Systemes.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
