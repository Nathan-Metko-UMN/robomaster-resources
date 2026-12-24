# GMASTER AirLab: offline drone design and pre-inspection workbench (GMASTER, 2027)

<!-- source: https://github.com/MSTW666/Air-Lab -->
<!-- section: mechanical/drone -->
<!-- about: Offline Windows and HTML workbench from GMASTER for viewing drone CAD, tracking BOM, weight and size, and preparing for 2027 season inspection. -->

Windows app and single HTML page from team GMASTER for viewing drone CAD, tracking BOM, weight and size, budgeting batteries and hangar, and running inspection checklists. Version 1.3.0 (2026-12-12) ships with one demo drone model. It is a design aid, not flight code.

[Repository](https://github.com/MSTW666/Air-Lab) · JavaScript · GMaster (Xi'an Jiaotong-Liverpool University) · 2027 · license: not stated · last change 2026-12-12

## What you need

- Desktop app: Windows x64 with WebView2
- Reading SLDASM assemblies: licensed local SOLIDWORKS with matching eDrawings (tested with SOLIDWORKS 2025)
- HTML version: recent Edge or Chrome; imports OBJ/STL only
- Web build: Python 3; the carbon fiber texture is read from the local SOLIDWORKS material library, otherwise supply one or accept the default surface
- Desktop build: .NET Framework C# compiler plus local SOLIDWORKS/eDrawings interface libraries
- Tests: Node.js; older browser regression scripts also need Playwright and Edge

## Build and run

1. Download the repository ZIP and extract it.
2. Keep `dist/GMASTER AirLab.exe` and `dist/RM2027_AirLab.html` in the same folder, then double-click the exe.
3. Without the desktop app, open `dist/RM2027_AirLab.html` in Edge or Chrome and import OBJ or STL files.
4. To share all model versions, open model management in the desktop app and generate the share version, which is one offline HTML file.
5. To rebuild the web page, run `python airlab-src/build.py` from the repository root.
6. To rebuild the exe, run `powershell -ExecutionPolicy Bypass -File airlab-src/desktop-build.ps1 -OutputName "GMASTER AirLab.exe"`.
7. Run the tests with `node`: `airlab-src/feature-edges-test.cjs`, `airlab-src/cad-edges-test.cjs`, `airlab-src/transition-test.cjs`, `airlab-src/orbit-test.cjs`.

## Where things are

| Path | What is there |
|---|---|
| [`dist/`](https://github.com/MSTW666/Air-Lab/tree/main/dist) | Ready-to-run exe and HTML; keep the two files together |
| [`airlab-src/`](https://github.com/MSTW666/Air-Lab/tree/main/airlab-src) | Source code, build scripts and tests |
| `airlab-src/build.py` | Web page build |
| `airlab-src/desktop-build.ps1` | Windows desktop build |
| [`docs/`](https://github.com/MSTW666/Air-Lab/tree/main/docs) | Holds `preview.png`, an early demo picture; the program in `dist/` shows the current interface |
| [`CHANGELOG.md`](https://github.com/MSTW666/Air-Lab/blob/main/CHANGELOG.md) | Change log |
| [`README.md`](https://github.com/MSTW666/Air-Lab/blob/main/README.md) | Usage and build instructions, in Chinese |

## Good to know

- Rule limits follow the V1.0.0 manual dated 2026-10-15 and do not update themselves. Check them against the current manual; a pass here is not an official inspection result.
- The self-test requirement for navigation lights was still waiting for an official update when the README was written.
- Measured weight takes priority over a complete BOM total, and blank entries never count as a pass. The three axis dimensions are checked separately.
- Normal JSON export saves only the current version's form data, not the models. Back up the original CAD separately.
- A share file is a snapshot and does not sync later edits. It omits original SOLIDWORKS files and paths but includes display models, notes, evidence and names of responsible people, so review it before sending.
- The exploded view is estimated from part positions. It does not solve mates or find a collision-free disassembly path.
- True CAD edges come only from SOLIDWORKS imports (0.02 mm chord tolerance). OBJ/STL models use mesh feature edges instead.
- The public copy has only the demo: 65 visible instances and 45 display meshes. The author's two other models, original CAD and rule PDF are excluded. Phones and recipients' computers were not tested.
- No open-source license is specified. Third-party software and assets keep their own terms.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
