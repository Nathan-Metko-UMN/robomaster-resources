# Robomaster-DSH-Fire: Windows AI assistant kit for mechanical design (Huoxian, Taiyuan)

<!-- source: https://github.com/zhuxi99/Robomaster-DSH-Fire -->
<!-- section: tools/other -->
<!-- about: Windows installer for DeepSeek Harness Desktop with 17 bundled plugins, including a DXF drawing checker and a parametric CAD modeler, set up for a RoboMaster mechanical group. -->

One-click Windows installer that sets up DeepSeek Harness (DSH) Desktop with 17 bundled plugins, prompts and presets for a RoboMaster mechanical group. It covers DXF drawing review and parametric CAD modeling. Made by the Huoxian team of Taiyuan Institute of Technology. It contains no robot code or robot CAD.

[Repository](https://github.com/zhuxi99/Robomaster-DSH-Fire) · JavaScript · Huoxian (Taiyuan Institute of Technology) · license: not stated · last change 2026-09-02

## What you need

- Windows 10 or 11, x64
- Node.js 22.0.0 or newer
- pnpm 10.0.0 or newer (`npm i -g pnpm`)
- DSH Desktop v2.0.0 (the installer fetches it if missing)
- Access to the npm registry during install
- Git, to clone and update the repository

## Build and run

1. Install Node.js 22+ and pnpm 10+.
2. Run `git clone https://github.com/zhuxi99/Robomaster-DSH-Fire.git`.
3. Double-click `install.bat`, or run `powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1` from the repository root.
4. Quit DSH Desktop completely, including from the tray, and reopen it. Refreshing the page does not load new plugins.
5. Open Settings, then Plugins, and check that no plugin shows an error.
6. Test drawing review with `dsh-cad-review review <drawing>.dxf`, and open the "3D" tab in a session to test the modeler.
7. If startup fails, run `diagnose.bat` (read-only). It saves a report to `%USERPROFILE%\.dsh\pack-diagnose.txt`. If it reports a missing plugin entry file, run `install.bat` again.
8. To update, run `git pull origin main`, double-click `install.bat` again, then fully restart DSH Desktop.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zhuxi99/Robomaster-DSH-Fire/blob/main/README.md) | Chinese guide: plugin list, install steps, checks after install, FAQ |
| [`install.bat`](https://github.com/zhuxi99/Robomaster-DSH-Fire/blob/main/install.bat) | Double-click installer entry; `install.ps1` holds the main script |
| `third-party/dsh-cad-review/` | DXF drawing rule checker, v0.2.0 |
| `third-party/dsh-cad/` | OpenCascade (OCCT) parametric modeler, v0.1.0, with built `lib/` output |
| [`custom-plugins/`](https://github.com/zhuxi99/Robomaster-DSH-Fire/tree/main/custom-plugins) | Source of the team's 4 plugins: robomaster-studio, dsh-robomaster-core, model-tuner, dsh-restart-desktop |
| [`prompts/`](https://github.com/zhuxi99/Robomaster-DSH-Fire/tree/main/prompts) | `active.yml` and the mechanical design rules prompt |
| `presets/liangshen/` | Agent role and workflow presets |
| [`memories/`](https://github.com/zhuxi99/Robomaster-DSH-Fire/tree/main/memories) | Sanitized user profile `USER.md` and global memory files `MEMORY.md` and `memory.md` |
| `profiles/desktop/` | Plugin manifest, pnpm workspace settings and `cordis.patch.yml` loader patch |
| [`settings.yaml.template`](https://github.com/zhuxi99/Robomaster-DSH-Fire/blob/main/settings.yaml.template) | Settings template without keys, used to initialize a new install |
| [`diagnose.bat`](https://github.com/zhuxi99/Robomaster-DSH-Fire/blob/main/diagnose.bat) | Read-only check of versions, plugin files, settings syntax and recent startup errors |
| [`repair.bat`](https://github.com/zhuxi99/Robomaster-DSH-Fire/blob/main/repair.bat) | Repairs a damaged `settings.yaml` in place and keeps keys already entered |

## Good to know

- The mechanical prompt makes the AI label each claim as rule, fact, measurement, inference or assumption. This may be reusable with other assistants.
- The 17 plugins are 4 by the team, 2 for CAD and 11 community plugins stored as `.tgz` files, so GitHub is not needed to install them. Standard dependencies still come from npm. The `diagnose.bat` section says 12 `.tgz` files, but the list has 11.
- The README contradicts itself on the client: one part says the installer downloads DSH Desktop from a Chinese mirror if missing, another says no client installer is downloaded.
- The repository ships no API keys, and the README does not explain how to get a model key. Its note that `repair.bat` keeps entered keys suggests they go in `settings.yaml`.
- To set a fixed drawing folder or change review rules, edit the `dsh-cad-review` entry in `profiles/desktop/cordis.patch.yml` and restart. The default workspace is the folder DSH starts in.
- The README does not list the DXF rules that are checked or give any accuracy results or sample output.
- No license is stated for the repository. The README says the CAD and community plugins belong to their original authors under separate licenses.
- The original repository of `dsh-web-default-session` was deleted. The README calls the bundled 1.0.0 archive the only available source.
- The documentation is in Chinese and the installer targets Windows only. The README does not say whether the plugins or prompts have an English version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
