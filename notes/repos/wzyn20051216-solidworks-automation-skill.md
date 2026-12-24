# SolidWorks Automation Skill: AI agent skill, MCP server and desktop app for CAD (v2.2.0)

<!-- source: https://github.com/wzyn20051216/solidworks-automation-skill -->
<!-- section: tools/other -->
<!-- about: Python skill, MCP server and Windows desktop app that let AI agents model, draw and export in SolidWorks and AutoCAD, with checks on the output files. -->

Python toolkit that lets AI agents such as Codex, Claude and Cursor drive a real SolidWorks or AutoCAD install, then check the output files. It is a general CAD tool, not a robot design. Release v2.2.0 is usable, but many features are still marked pilot and need human review.

[Repository](https://github.com/wzyn20051216/solidworks-automation-skill) · Python · license: MIT · last change 2026-12-20

## What you need

- Windows 10/11 x64 for native SolidWorks files
- Python 3.10+ (maintainer tests with 3.12)
- Node.js 20+ for the installer, MCP registration and workbench
- Git, any recent version
- Licensed local SolidWorks; recent tests use 2026 SP1.1, some features also 2024
- AutoCAD, optional, only for the DWG/DXF subskill
- `requirements-occt.txt` packages, only for open-format work through OCCT

## Build and run

1. Pick one entry point: skill, MCP server or CAD Studio desktop app. They share the same scripts and you do not need all three.
2. Skill: run `npx github:wzyn20051216/solidworks-automation-skill --target claude`. Add `--dry-run` to see the actions without writing to disk.
3. MCP: clone the repository, then in its folder run `python -m venv .venv` and `.\.venv\Scripts\Activate.ps1`.
4. MCP: install packages with `python -m pip install -r requirements.txt -r mcp-server/requirements.txt`.
5. MCP: register clients with `node mcp-server/register_all_ai_mcp.js --clients codex,claude-code,cursor --python (Get-Command python).Source`. It writes `.bak` backups first.
6. CAD Studio: download the Windows installer from the GitHub Releases page.
7. From a repository checkout, run `python scripts/cad_doctor.py` to check install paths, versions and COM registration. It does not open or close CAD.
8. Run `python scripts/sw_capability_probe.py` to list the type libraries and available capabilities.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/README.md) | Setup, status tables and test limits; mostly Chinese with a short English section |
| [`capabilities.yaml`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/capabilities.yaml) | Status, verified versions and limits of each capability |
| [`SKILL.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/SKILL.md) | Root skill file |
| [`SUBSKILLS.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/SUBSKILLS.md) | Index of the specialized workflows in `subskills/` |
| [`mcp-server/README.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/mcp-server/README.md) | MCP setup, discovery mode, approval and rollback |
| [`examples/`](https://github.com/wzyn20051216/solidworks-automation-skill/tree/main/examples) | Scripts for parts, assembly, batch export, drawings and motion, plus FEA input files |
| [`docs/CAD_STUDIO_USER_MANUAL.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/docs/CAD_STUDIO_USER_MANUAL.md) | Desktop app manual, detailed install and command line use |
| [`references/troubleshooting.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/references/troubleshooting.md) | Troubleshooting notes |
| [`references/drawing.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/references/drawing.md) | Commands for face identity preview, change snapshots and drawing diffs |
| [`docs/architecture/execution-core.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/docs/architecture/execution-core.md) | How execution, verification and recovery decisions work |
| [`config/README.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/config/README.md) | Settings for non-standard SolidWorks install locations |
| [`docs/releases/v2.2.0.md`](https://github.com/wzyn20051216/solidworks-automation-skill/blob/main/docs/releases/v2.2.0.md) | Release notes, download and upgrade steps |

## Good to know

- Modeling and drawing mix verified and pilot features. Assembly and file export are verified. Motion studies, FEA, drilling panel analysis, springs and sprockets are pilot and need human review. AutoCAD features range from verified to blocked; live tests used AutoCAD 2024.
- The sprocket tool makes approximate demonstration geometry, not a production tooth profile. Do not machine a drive sprocket from it.
- Real CAD tests run only on the maintainer's PC (Windows 11, SolidWorks 2026 SP01.1). GitHub CI does not run SolidWorks, so repeat the checks on your own machine and version.
- The 43 reliability scenarios use fake handlers and injected faults. The 12/12 first-pass result and 0 missed false completions are not a real-world success rate.
- The full MCP mode exposes 72 named tools. The default discovery mode exposes 3: `sw_search_tools`, `sw_describe_tool` and `sw_call_tool`.
- Without SolidWorks, some work in STEP, IGES, BREP, STL, OBJ, GLB, DXF, SVG, PDF and PNG is still possible. Native part, assembly and drawing files need a licensed install.
- The interference check skips suppressed components and overlaps inside one multibody part. The live test on SolidWorks 2026 SP4.1 only covered a zero-interference case; non-zero results were tested offline.
- The skill installer also installs Python packages and registers MCP by default, and may install Python 3.12 through winget. Turn these off with `--no-install-deps` and `--no-register-mcp`.
- MIT license. Face identity preview, change impact analysis and structure/PDF diff are on the main branch but not in a release yet. The README does not mention RoboMaster.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
