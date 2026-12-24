# XRobot VS Code Extension: sidebar for XRobot modules and LibXR code generation

<!-- source: https://github.com/xrobot-org/xrobot-vscode-extension -->
<!-- section: embedded/tools -->
<!-- about: VS Code extension that manages XRobot firmware modules and runs the LibXR code generator for STM32, HPM and MSPM0 projects, with flash layout and chip pinout views. -->

VS Code extension by xrobot-org that puts a graphical front end on the `xrobot` and `libxr` command-line tools. It manages firmware modules and instances, edits LibXR settings, generates code and draws chip pinouts. It is a development tool, not robot code. The README describes version 2.0.0.

[Repository](https://github.com/xrobot-org/xrobot-vscode-extension) · TypeScript · license: Apache-2.0 · last change 2026-12-05

## What you need

- VS Code
- xrobot 1.0 command-line tool (XRobot view)
- git (XRobot view)
- libxr 6.0.0 command-line tool (LibXR view)
- For the XRobot view: a BSP folder containing `Modules/modules.yaml`
- For the LibXR view: an STM32CubeMX, HPM or MSPM0 project
- MSPM0 only: standalone SysConfig and the MSPM0 SDK, for Open in SysConfig
- HPM only: HPMicro's HPM Pinmux Tool extension, or its web tool
- npm, only to build the extension from source

## Build and run

1. Install the `xrobot` 1.0 and `libxr` 6.0.0 command-line tools as described in the XRobot and LibXR_CppCodeGenerator repositories.
2. Search for "XRobot" in the VS Code Marketplace and install it, or download the `.vsix` from the GitHub Releases page and use Install from VSIX.
3. If the tools are not found on `PATH` or in pip's per-user script folders, add their folder to `xrobot.cli.extraPath`, or set `xrobot.cli.pythonPath`.
4. Open an XRobot BSP folder. In the XRobot view, select a configuration, then add or edit modules and instances. After an instance edit, `User/xrobot_main.hpp` is regenerated if the configuration has no errors.
5. Or open an STM32CubeMX project with its `.ioc` at the root. If `libxr_config.yaml` does not exist, run the setup action in the LibXR view (`libxr stm32 setup`; `libxr mspm0 setup` or `libxr hpm setup` on those platforms).
6. After that, use Generate LibXR Code, which runs `libxr parse` and then `libxr gen`. Editing a value of `libxr_config.yaml` in the view also regenerates the code.
7. To build from source: `npm ci`, `npm run compile`, `npm test`, then `npm run package` to make the `.vsix`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/xrobot-vscode-extension/blob/master/README.md) | Bilingual Chinese and English guide: installation, both views, commands, settings and tests |
| [`CHANGELOG.md`](https://github.com/xrobot-org/xrobot-vscode-extension/blob/master/CHANGELOG.md) | Version history; check it before moving from 1.0.1 to 2.0.0 |
| [`package.json`](https://github.com/xrobot-org/xrobot-vscode-extension/blob/master/package.json) | npm manifest of the extension, with dependencies and scripts |
| [`src/`](https://github.com/xrobot-org/xrobot-vscode-extension/tree/master/src) | TypeScript source of the extension |
| [`media/`](https://github.com/xrobot-org/xrobot-vscode-extension/tree/master/media) | Media assets of the extension |
| [`.github/`](https://github.com/xrobot-org/xrobot-vscode-extension/tree/master/.github) | GitHub files; the README links a CI workflow, `workflows/ci.yml` |
| [`AGENTS.md`](https://github.com/xrobot-org/xrobot-vscode-extension/blob/master/AGENTS.md) | By its name, instructions for AI coding agents; content not shown in the material read |
| [`LICENSE`](https://github.com/xrobot-org/xrobot-vscode-extension/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is already in English as well as Chinese, so no translation is needed to use it.
- Only useful if your firmware uses XRobot or LibXR. It contains no robot control code, and the README names no RoboMaster team, robot type or season.
- Extension 2.0.0 works with xrobot 1.0 BSPs. For 0.x BSPs, install 1.0.1 through Install Specific Version and turn off Auto Update, or VS Code will replace it with 2.0.0.
- Instance and module changes run as `xrobot` commands. Parameter edits pass a hash of the configuration, so if the file changed since it was read, the edit is refused and you must reload.
- The LibXR view detects the platform from the workspace root: `.ioc` means STM32, `app.yaml` with `boards/*/*.hpmpc` means HPM, and `.syscfg` means MSPM0. The internal flash layout is described for STM32 only.
- Pin Layout draws the chip package with used pins and alternatives for each peripheral. It is read-only and needs a `libxr` release that has the `libxr pins` command; the README does not say which release that is.
- Some listed peripherals, such as ETH, FMC and OctoSPI, have no LibXR abstraction, so seeing one in the pin view does not mean LibXR supports it.
- The README's sample test output shows 48 passing and 1 pending unit tests. CI compiles, lints, tests and packages on Linux and Windows; macOS is not mentioned.
- The README does not explain how to install the command-line tools or migrate a 0.x BSP, and gives no minimum VS Code or Node.js version. It sends you to the tools' own READMEs for installation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
